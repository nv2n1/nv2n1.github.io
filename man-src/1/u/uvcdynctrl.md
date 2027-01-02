---
title: "uvcdynctrl(1)"
name: "uvcdynctrl"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uvcdynctrl/"
description: "uvcdynctrl-0.2.3 – libwebcam command line tool"
---

<p>uvcdynctrl-0.2.3 – libwebcam command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>uvcdynctrl [OPTIONS]... [VALUES]...</code></pre><h2>DESCRIPTION</h2>
<p>uvcdynctrl 0.2.3</p>
<p>Manage dynamic controls in uvcvideo</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print full help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List available cameras</dd> 
<dt><b>-i</b>, <b>--import</b>=<i>filename</i></dt> 
<dd>Import dynamic controls from an XML file</dd> 
<dt><b>-a</b>, <b>--addctrl</b>=<i>vid</i></dt> 
<dd>Import dynamic controls for vid from default location</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output (default=off)</dd> 
<dt><b>-d</b>, <b>--device</b>=<i>devicename</i></dt> 
<dd>Specify the device to use (default=`video0')</dd> 
<dt><b>-c</b>, <b>--clist</b></dt> 
<dd>List available controls</dd> 
<dt><b>-g</b>, <b>--get</b>=<i>control</i></dt> 
<dd>Retrieve the current control value <b>-G</b>, <b>--get_raw</b>=<i>unit_id:selector</i> Retrieve the current raw control value</dd> 
<dt><b>-s</b>, <b>--set</b>=<i>control</i></dt> 
<dd>Set a new control value (For negative values: <b>-s</b> 'My Control' <b>--</b> <b>-42</b>)</dd> 
<dt><b>-S</b>, <b>--set_raw</b>=<i>unit_id:selector</i></dt> 
<dd>Set a new raw control value (value is a hex string of control size, default is little endian use '(BE)' prefix to change: -S 13:1 0x01100c or -S 13:1 '(BE)0x0c1001' )</dd> 
<dt><b>-f</b>, <b>--formats</b></dt> 
<dd>List available frame formats</dd> 
<dt><b>-W</b>, <b>--save</b>=<i>filename</i></dt> 
<dd>Save device controls state to a file</dd> 
<dt><b>-L</b>, <b>--load</b>=<i>filename</i></dt> 
<dd>Load device controls state from a file</dd>
</dl>
