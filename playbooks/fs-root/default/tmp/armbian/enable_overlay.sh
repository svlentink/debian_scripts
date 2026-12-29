#!/bin/bash

for i in *.dts; do
    out="./`echo $i| sed 's/\..*//'`.dtbo"
    echo $out
    dtc \
        -@ \
        -I dts \
        -O dtb \
        -o $out \
        $i
done

add_overlay() {
    mkdir -p /boot/overlay-user
    cp --no-preserve=ownership $1 /boot/overlay-user/
    overlays_to_add="`echo $1| sed 's/\..*//'` $overlays_to_add"
}

overlays_to_add=''

for i in *.dtbo; do
	read -p "Install $i?[Y/n]" yn
	case $yn in
		[Yy]* ) add_overlay $i;;
		* ) echo 'skipped';;
	esac
done

echo "Update user_overlays= to include:"
echo $overlays_to_add
echo in /boot/armbianEnv.txt
