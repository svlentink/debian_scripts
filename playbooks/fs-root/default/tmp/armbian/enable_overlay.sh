#!/bin/bash

for i in ./*.dts; do
    dtc \
        -@ \
        -I dts \
        -O dtb \
        -o $i.dtbo \
        $i
done

for i in ./*.dtbo; do
	read -p "Install $i?[Y/n]" yn
	case $yn in
		[Yy]* ) armbian-add-overlay $i;;
		* ) echo 'skipped';;
	esac
done
