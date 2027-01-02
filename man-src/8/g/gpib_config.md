---
title: "gpib_config(8)"
name: "gpib_config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gpib_config/"
description: "gpib_config – GPIB administration program"
---

<p>gpib_config – GPIB administration program</p> <h2>SYNOPSIS</h2>
<p>gpib_config [--minor number]</p><p>gpib_config [--board-type board_type] [--device-file file_path] [--dma number] [--file file_path] [--help] [--iobase number] [--ifc] [--no-ifc] [--init-data file_path] [--irq number] [--minor number] [--offline] [--pad number] [--pci-bus number] [--pci-slot number] [--sad number] [--serial-number serial_number] [--sre] [--no-sre] [--sysfs-device-path sysfs_device_path] [--system-controller] [--no-system-controller] [--version]</p><h2>DESCRIPTION</h2>
<p>gpib_config must be run after the kernel driver module for a GPIB interface board is loaded. It performs configuration of driver settings that cannot be performed by libgpib at runtime. This includes configuration which requires root privilege (for example, setting the base address or irq of a board), and configuration which should only be performed once and not automatically redone every time a program using libgpib is run (for example, setting the board's GPIB address).</p>
<p>The board to be configured by gpib_config is selected by the <b>--minor</b> option. By default, the board settings are read from the gpib.conf configuration file. However, individual settings can be overiden by use of command-line options (see below).</p> <h2>OPTIONS</h2>
<p><b>-t, --board-type </b><b></b><i>board_type</i></p>
<p>Set board type to <i>board_type</i>.</p>
<p><b>-c, --device-file </b><b></b><i>file_path</i></p>
<p>Specify character device file path for the board. This can be used as an alternative to the --minor option.</p>
<p><b>-d, --dma </b><b></b><i>number</i></p>
<p>Specify isa dma channel <i>number</i> for boards without plug-and-play cabability.</p>
<p><b>-f, --file </b><b></b><i>file_path</i></p>
<p>Specify file path for configuration file. The values in the configuration file will be used as defaults for unspecified options for the minor being configured. If this option is not specified, then the value of the IB_CONFIG environment variable will be used if it is set. Otherwise, the default configuration file is &quot;sysconfdir/gpib.conf&quot; where sysconfdir is specified when the library is configured before compilation (it is usually /etc or /usr/local/etc). Note: The configuration file read by the library is not affected by this option. It will either use the value of the IB_CONFIG environment variable, if it is set, or the default configuration file. The configuration file read by the library is used to resolve the 'name' in ibfind() calls.</p>
<p><b>-h, --help</b></p>
<p>Print help on options and exit.</p>
<p><b>-I, --init-data </b><b></b><i>file_path</i></p>
<p>Upload binary initialization data (firmware) from <i>file_path</i> to board.</p>
<p><b>--[no-]ifc</b></p>
<p>Perform (or not) interface clear after bringing board online. Default is <b>--ifc</b>.</p>
<p><b>-b, --iobase </b><b></b><i>number</i></p>
<p>Set io base address to <i>number</i> for boards without plug-and-play cabability.</p>
<p><b>-i, --irq </b><b></b><i>number</i></p>
<p>Specify irq line <i>number</i> for boards without plug-and-play cabability.</p>
<p><b>-m, --minor </b><b></b><i>number</i></p>
<p>Configure gpib device file with minor number <i>number</i> (default is 0).</p>
<p><b>-o, --offline</b></p>
<p>Unconfigure an already configured board, don't bring board online.</p>
<p><b>-p, --pad </b><b></b><i>number</i></p>
<p>Specify primary gpib address. <i>number</i> should be in the range 0 through 30.</p>
<p><b>-u, --pci-bus </b><b></b><i>number</i></p>
<p>Specify pci bus <i>number</i> to select a specific pci board. If used, you must also specify the pci slot with <b>--pci-slot</b>.</p>
<p><b>-l, --pci-slot </b><b></b><i>number</i></p>
<p>Specify pci slot <i>number</i> to select a specific pci board. If used, you must also specify the pci bus with <b>--pci-bus</b>.</p>
<p><b>-s, --sad </b><b></b><i>number</i></p>
<p>Specify secondary gpib address. <i>number</i> should be 0 (disabled) or in the range 96 through 127 (0x60 through 0x7f hexadecimal).</p>
<p><b>--[no-]sre</b></p>
<p>Assert (or not) remote enable line after bringing board online. Default is <b>--sre</b>.</p>
<p><b>-a, --sysfs-device-path </b><b></b><i>dev_path</i></p>
<p>Select a specific board to attach by its sysfs device path. The sysfs device path is the absolute path to the device's directory under /sys/devices, with the leading &quot;/sys&quot; stripped off. The device path is available in udev scripts as the DEVPATH variable.</p>
<p><b>--[no-]system-controller</b></p>
<p>Configure board as system controller (or not).</p>
<p><b>-v, --version </b></p>
<p>Prints the current linux-gpib version and exits.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
