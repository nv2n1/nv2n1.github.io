---
title: "umockdev-record(1)"
name: "umockdev-record"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umockdev-record/"
description: "umockdev-record – Record devices and ioctls"
---

<p>umockdev-record – Record devices and ioctls</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>umockdev-record [OPTION???] DEVICE [...]</dd>
</dl>
<p>Record Linux devices and their ancestors from sysfs/udev, or record ioctls for a device.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Record all devices</dd> 
<dt><b>-i</b>, <b>--ioctl</b>=<i>devname=FILE</i></dt> 
<dd>Trace ioctls on the device, record into given file. In this case, all positional arguments are a command (and its arguments) to run that gets traced.</dd> 
<dt><b>-s</b>, <b>--script</b>=<i>devname=FILE</i></dt> 
<dd>Trace reads and writes on the device, record into given file. In this case, all positional arguments are a command (and its arguments) to run that gets traced. Can be specified multiple times.</dd> 
<dt><b>-e</b>, <b>--evemu-events</b>=<i>devname=FILE</i></dt> 
<dd>Trace evdev event reads on the device, record into given file in EVEMU event format. In this case, all positional arguments are a command (and its arguments) to run that gets traced. Can be specified multiple times.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit</dd>
</dl>
