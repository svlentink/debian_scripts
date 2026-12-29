#!/usr/bin/env python3

import glob
import yaml
import configparser

overlays_conf_file = '/boot/armbianEnv.txt' #'/boot/uEnv.txt'

def load_armbian_env():
    config = configparser.ConfigParser()

    with open(overlays_conf_file) as f:
        config.read_string('[INI_header]\n' + f.read())

    boot_envs = dict(config['INI_header'])

    if 'overlay_prefix' not in boot_envs:
        raise Exception(f"overlay_prefix missing from {overlays_conf_file}")

    return boot_envs

def load_conf(conf_path='/etc/serial.yml'):
    with open(conf_path) as fp:
        conf = yaml.safe_load(fp)

    if 'description' in conf:
        print(f"Loaded config ({conf_path}):", description)

    return conf

def validate_armbian_env(conf=load_conf(), boot_envs=load_armbian_env()):
    #overlay_prefix = boot_envs['overlay_prefix']
    overlays_enabled = []
    if 'overlays' in boot_envs:
        overlays_enabled = boot_envs['overlays'].split(' ').sort()
    overlays_desired = conf['overlays']
    overlays_missing = []

    for overlay_type in overlays_desired:
        for overlayid_nr, props in overlays[overlay_type]['buses'].items():
            overlayid = f"{overlay_type}{overlayid_nr}"
            if overlayid not in overlays_enabled:
                overlays_missing.append(overlayid)

    if len(overlays_missing):
        print(f"in {overlays_conf_file}, overlays= is incomplete, we are missing {overlays_missing}")

    return overlays_missing


def generate_dts_i2c(nr=1, pins=["PB5", "PB4"], alternative_name=''):
    bustype = 'i2c'
    busid = f"{bustype}{nr}"
    busname = busid
    if alternative_name: // Radxa OS uses twi instead of i2c
        busname = f"{alternative_name}{nr}"
    return f"""
/dts-v1/;
/plugin/;
&pio {{
    {busid}_pins_default: {busid}_default {{
        pins = "{pins[0]}", "{pins[1]}";
        function = "{busname}";
        drive-strength = <10>;
        bias-pull-up;
    }};
    {busid}_pins_sleep: {busid}_sleep {{
        pins = "{pins[0]}", "{pins[1]}";
        function = "gpio_in";
    }};
}};
&{busname} {{
    pinctrl-names = "default", "sleep";
    pinctrl-0 = <&{busid}_pins_default>;
    pinctrl-1 = <&{busid}_pins_sleep>;
    clock-frequency = <20000>;
    status = "okay";
    /*twi_drv_used = <1>; */ /*useful for i2c display or other high throughput*/
}};
"""

def generate_dts_uart(nr=1, pins=["PB5", "PB4"]):
    bustype = 'uart'
    busid = f"{bustype}{nr}"
    return f"""
/dts-v1/;
/plugin/;
&pio {{
    {busid}_pins_default: {busid}_default {{
        pins = "{pins[0]}", "{pins[1]}";
        function = "{busid}";
        drive-strength = <10>; /* 10mA */
        bias-pull-up;
    }};
}};
&{busid} {{
    pinctrl-names = "default";
    pinctrl-0 = <&{busid}_pins_default>;
    current-speed = <9600>; /* baud rate */
    status = "okay";
}};
"""

def validate_pinctrl(pin, function):
    pinctrl_entries = []
    for f in glob.glob('/sys/kernel/debug/pinctrl/*/pinmux-functions'):
        for line in open(f):
            if pin in line:
                pinctrl_entries.append(line)
                print(line)
    print(pinctrl_entries)

if __name__ == "__main__":
    print('Validating prereq.s')
    conf = load_conf()
    validate_armbian_env(conf)

