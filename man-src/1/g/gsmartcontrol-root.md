---
title: "gsmartcontrol-root(1)"
name: "gsmartcontrol-root"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsmartcontrol-root/"
description: "GSmartControl – Hard disk drive and SSD health inspection tool"
---

<p>GSmartControl – Hard disk drive and SSD health inspection tool</p> <h2>SYNOPSIS</h2>
<p>gsmartcontrol [OPTIONS]</p><p>gsmartcontrol-root [--desktop=&lt;desktop&gt;] [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>GSmartControl</b> is a graphical user interface for smartctl (from smartmontools), which is a tool for querying and controlling SMART (Self-Monitoring, Analysis, and Reporting Technology) data on modern hard disk and solid-state drives. It allows you to inspect the drive's SMART data to determine its health, as well as run various tests on it.</p>
<p>This manual page documents briefly the <b>gsmartcontrol</b> and <b>gsmartcontrol-root</b> commands.</p>
<p><b>gsmartcontrol-root</b> command launches <b>gsmartcontrol</b> with administrative privileges. The <i>desktop</i> argument specifies which desktop is currently running, for automatic selection of native su mechanism. Valid values for <i>desktop</i> are <b>auto</b>, <b>kde</b>, <b>gnome</b>, <b>other</b>.</p>
 <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ options</dd> 
<dt><b>--help-debug</b></dt> 
<dd>Show logging options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-l</b>, <b>--no-locale</b></dt> 
<dd>Don't use system locale</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information</dd> 
<dt><b>--no-scan</b></dt> 
<dd>Don't scan devices on startup</dd> 
<dt><b>--add-virtual</b></dt> 
<dd>Load smartctl data from file, creating a virtual drive. You can specify this option multiple times.</dd> 
<dt><b>--add-device</b></dt> 
<dd>Add this device to device list. The format of the device is <i>&lt;device&gt;::&lt;type&gt;::&lt;extra_args&gt;</i>, where type and extra_args are optional. This option is useful with <b>--no-scan</b> to list certain drives only. You can specify this option multiple times. Example: <pre>--add-device /dev/sda --add-device /dev/twa0::3ware,2 --add-device '/dev/sdb::::-T permissive'</pre> </dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose logging; same as <b>--verbosity-level</b> 5</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disable logging; same as <b>--verbosity-level</b> 0</dd> 
<dt><b>-b</b>, <b>--verbosity-level</b></dt> 
<dd>Set verbosity level [0-5]</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 - 2021 Alexander Shaduri &lt;ashaduri@gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; for the Debian project.</p>
