---
title: "rpi-eeprom-update(1)"
name: "rpi-eeprom-update"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpi-eeprom-update/"
description: "rpi-eeprom-update – Checks whether the Raspberry Pi bootloader EEPROM is up-to-date and updates the EEPROM"
---

<p>rpi-eeprom-update – Checks whether the Raspberry Pi bootloader EEPROM is up-to-date and updates the EEPROM</p> <h2>DESCRIPTION</h2>
<p>rpi-eeprom-update [options]... [FILE]</p>
<p>Bootloader EEPROM update tool for the Raspberry Pi 4 and Raspberry Pi 5.</p>
<p>This script also updates the SPI EEPROM image for the VL805 USB HC firmware on early Pi4B boards where the USB firmware is stored in a dedicated SPI EEPROM instead of embedding it in the bootloader EEPROM. Raspberry Pi 5 uses the RP1.</p>
<p>The default update mechanism writes recovery.bin and the EEPROM update image(s) (pieeprom.upd and vl805.bin (if required)) to the boot partition. The SHA256 hash of the corresponding images are written to pieeprom.sig and/or vl805.sig. This guards against file system corruption which could cause the EEPROM to be flashed with an invalid image. This is not a security check.</p>
<p>At the next reboot the ROM runs recovery.bin which updates EEPROM(s). If the update was successful recovery.bin renames itself to recovery.000 to prevent it from running a second time then resets the system. The system should then boot normally.</p>
<p>If <i>/boot</i> does not correspond to the boot partition and this is not a NOOBS system, then the mount point for BOOTFS should be defined in <i>/etc/default/rpi-eeprom-update</i> by defining the BOOTFS variable.</p>
<p>A backup of the current EEPROM config file is written to <i>/var/lib/raspberrypi/bootloader/backup</i> before applying the update.</p>
<p>Unless the <b>-d</b> flag is specified, the current bootloader configuration is retained.</p> <h2>OPTIONS</h2>
<p><b>-a</b> Automatically install bootloader and USB (VLI) EEPROM updates.</p>
<p><b>-A</b> Specify which type of EEPROM to automatically update (vl805 or bootloader)</p>
<p><b>-b</b> Outputs the path that pending EEPROM updates will be written to.</p>
<p><b>-d</b> Use the default bootloader config, or if a file is specified using the <b>-f</b></p>
<dl> 
 
<dd>flag use the config in that file. This option only applies when a bootloader EEPROM update is needed; if the bootloader EEPROM is up to date then its config will not be changed.</dd>
</dl>
<p><b>-f</b> Install the given file instead of the latest applicable update</p>
<dl> 
 
<dd>Ignores the FREEZE_VERSION flag in bootloader and is intended for manual firmware updates.</dd>
</dl>
<p><b>-h</b> Display help text and exit</p>
<p><b>-j</b> Write status information using JSON notation (requires <b>-m</b> option)</p>
<p><b>-l</b> Returns the full path to the latest available EEPROM image file according</p>
<dl> 
 
<dd>to the FIRMWARE_RELEASE_STATUS and FIRMWARE_IMAGE_DIR settings.</dd>
</dl>
<p><b>-m</b> Write status information to the given file when run without <b>-a</b> or <b>-f</b></p>
<p><b>-r</b> Removes temporary EEPROM update files from the boot partition. This also</p>
<dl> 
 
<dd>cancels a pending update.</dd>
</dl>
<p><b>-s</b> Skips silent, automatic upgrades for default releases if the current</p>
<dl> 
 
<dd>bootloader release is newer than the version specified by BOOTLOADER_AUTO_UPDATE_MIN_VERSION</dd>
</dl>
<p><b>-u</b> Install the specified VL805 (USB EEPROM) image file.</p> <h2>ENVIRONMENT</h2>
<p>Environment variables should be defined in <i>/etc/default/rpi-eeprom-update</i></p>
<p>EEPROM_CONFIG_HOOK</p>
<p>Specifies the path of an optional script which post-processes the configuration file before it is applied to the new image. The modified output must contain at least 3 lines and should contain WAKE_ON_GPIO and POWER_OFF_ON_HALT settings.</p>
<p>FIRMWARE_RELEASE_STATUS</p>
<p>Specifies the release status of the firmware to apply.</p>
<p>Before selecting a firmware release directory this script checks whether there is a board revision specific variant e.g. default-c03111. If present then the board-revision specific version is used in preference.</p>
<p>Release status: Bootloader releases follow a pipeline where images are released to the 'latest' directory first. The binaries are then promoted to 'default' once this becomes the recommended minimum version and has been proven over time to be stable.</p>
<p>default: The default bootloader image which supports all current models and hardware revisions. If there is an important bug fix or hardware change that could affect most users then the BOOTLOADER_AUTO_UPDATE_MIN_VERSION is updated causing the update to be applied the next time the rpi-eeprom APT package is updated.</p>
<p>latest: Contains new features, bug fixes and performance improvements.</p>
<p>As far as rpi-eeprom-update is concerned FIRMWARE_RELEASE_STATUS is just the subdirectory mapping under <i>/build/rpi-eeprom-6vfpm7/rpi-eeprom-28.28/firmware</i>. Therefore, custom release directories are supported by creating the relevant directory and changing the FIRMWARE_RELEASE_STATUS environment variable.</p>
<p>The 'default' and 'latest' release names are symlinks to the old directory names of 'critical' / 'stable'.</p> <h2>EXAMPLES</h2> <h3>To extract the configuration file from an EEPROM image:</h3>
<dl> 
 
<dd>rpi-eeprom-config pieeprom.bin --out bootconf.txt</dd>
</dl> <h3>To update the configuration file in an EEPROM image:</h3>
<dl> 
 
<dd>rpi-eeprom-config pieeprom.bin --config bootconf.txt --out pieeprom-new.bin</dd>
</dl> <h3>To flash the new image:</h3>
<dl> 
 
<dd>sudo rpi-eeprom-update -d -f ./pieeprom-new.bin</dd>
</dl>
<p>The syntax is the same as config.txt See online documentation for the list of parameters.</p>
<p>The official documentation for the Raspberry Pi bootloader EEPROM is available at</p>
<dl> 
 
<dd>https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-4-boot-eeprom</dd>
</dl>
<p>Compute Module 4 (CM4):</p>
<p>CM4 is designed to support embedded applications where physical access to the CM4 may be limited. An invalid bootloader configuration or software bug could cause the system to fail to boot so automatic updates are disabled. We also recommend write-protecting the SPI EPPROM after flashing it using usbboot.</p> <h3>CM4 bootloader and EEPROM update instructions:</h3>
<dl> 
 
<dd>https://www.raspberrypi.com/documentation/computers/compute-module.html#cm4bootloader</dd>
</dl>
<p>The CM4 ROM does not support running recovery.bin from the EMMC on CM4 so this service is disabled by default. SELF_UPDATE from USB or Network boot is supported but this must first be enabled by removing ENABLE_SELF_UPDATE=0 from the EEPROM config via usbboot.</p>
<p>After enabling self-update set the CM4_ENABLE_RPI_EEPROM_UPDATE=1 environment variable or define it in /etc/default/rpi-eeprom-update.</p>
<p>N.B. If there is a power failure during SELF_UPDATE the EEPROM write may fail and usbboot must be used to flash the bootloader EEPROM. SELF_UPDATE is not recommended for updating the bootloader on remote systems.</p>
<p>IMMEDIATE UPDATE:</p>
<p>If the RPI_EEPROM_IMMEDIATE_UPDATE variable is set to 1 then either flashrom or rpi-eeprom-ab is used to perform an immediate update to the SPI flash rather than installing the recovery.bin plus pieeprom.upd files. rpi-eeprom-ab is used on BCM2712 boards with AB EEPROM already enabled. When using flashrom, the power must not be disconnected during this update otherwise the EEPROM will need to be re-flashed using the Rasberry Pi Imager bootloader restore feature.</p>
<p>On Raspberry Pi 4, CM4, CM4-S and Pi400 flashrom updates are not enabled by default because the SPI GPIOs are shared with analog audio. To enable this add the following entries to config.txt. This moves analog audio to GPIO pins 12,13 and may not be compatible with some HATS / CM4 IO boards.</p>
<p>dtparam=spi=on dtoverlay=audremap dtoverlay=spi-gpio40-45</p>
