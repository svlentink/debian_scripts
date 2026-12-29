#!/bin/bash
set -v

echo "see /tmp/serial_debugging"

mkdir -p /tmp/serial_debugging/tools
cd /tmp/serial_debugging/tools

ln -s `which dtc` dtc

ln -s `which mbpoll` mbpoll

ln -s `which i2cdetect` i2cdetect

ls -s `which armbian-add-overlay` armbian-add-overlay


mkdir -p /tmp/serial_debugging/details
cd /tmp/serial_debugging/details

dmesg \
    | grep pinctrl \
    > dmesg_pinctrl.log

ln -s /boot/armbianEnv.txt overlay_prefix.txt

dtc -I fs /sys/firmware/devicetree/base 2>/dev/null \
    | grep -E '(i2c|twi|uart)[0-9] =' \
    | sort \
    | uniq \
    > devicetree_addresses.list

dtc -I fs /sys/firmware/devicetree/base 2>/dev/null \
    | grep 'gpio_' =' \
    | sort \
    | uniq \
    > gpio.list

grep -E '(i2c|twi|uart)[0-9]' \
    /sys/kernel/debug/pinctrl/*/pinmux-functions \
    > pinmux-function.list

ls -l /sys/bus/{i2c,uart}/devices/{i2c,uart}*/of_node \
    1> dtc_buses.list

for i in {0..6};do i2cdetect -y $i;done \
    > i2cdetect.log

lsmod \
    | grep -Ei 'i2c|twi|uart' \
    > mods.list

ls -l /sys/bus/platform/drivers/ \
    | grep -Ei 'i2c|twi|uart' \
    > drivers.list

ls -l /sys/class/tty/ \
    | grep -Ei 'i2c|twi|uart' \
    > ttys.list

mbpoll \
    -m rtu \
    -b 9600 \
    -P even \
    -s 1 \
    -a 1 \
    -r 1 \
    -c 1 \
    /dev/ttyS0

dtc -I dtb -O dts \
    /boot/dtb/allwinner/sun55i-a527-cubie-a5e.dtb \
    > armbian-base.dts

ls -la /boot/overlay-user/

echo "see /tmp/serial_debugging"
