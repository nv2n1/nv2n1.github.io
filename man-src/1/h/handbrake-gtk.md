---
title: "handbrake-gtk(1)"
name: "handbrake-gtk"
section: "1"
letter: "h"
url: "/docs/linux/man/1-handbrake-gtk/"
description: "handbrake – versatile DVD ripper and video transcoder"
---

<p>handbrake – versatile DVD ripper and video transcoder</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>handbrake [OPTION...] - Transcode media formats</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd> 
<dt><b>--help-gst</b></dt> 
<dd>Show GStreamer Options</dd>
</dl> <h3>GTK+ Options</h3>
<dl> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--screen</b>=<i>SCREEN</i></dt> 
<dd>X screen to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--gtk-module</b>=<i>MODULES</i></dt> 
<dd>Load additional GTK+ modules</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd>
</dl> <h3>GStreamer Options</h3>
<dl> 
<dt><b>--gst-version</b></dt> 
<dd>Print the GStreamer version</dd> 
<dt><b>--gst-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd> 
<dt><b>--gst-debug-help</b></dt> 
<dd>Print available debug categories and exit</dd> 
<dt><b>--gst-debug-level</b>=<i>LEVEL</i></dt> 
<dd>Default debug level from 1 (only error) to 5 (anything) or 0 for no output</dd> 
<dt><b>--gst-debug</b>=<i>LIST</i></dt> 
<dd>Comma-separated list of category_name:level pairs to set specific levels for the individual categories. Example: GST_AUTOPLUG:5,GST_ELEMENT_*:3</dd> 
<dt><b>--gst-debug-no-color</b></dt> 
<dd>Disable colored debugging output</dd> 
<dt><b>--gst-debug-disable</b></dt> 
<dd>Disable debugging</dd> 
<dt><b>--gst-plugin-spew</b></dt> 
<dd>Enable verbose plugin loading diagnostics</dd> 
<dt><b>--gst-plugin-path</b>=<i>PATHS</i></dt> 
<dd>Colon-separated paths containing plugins</dd> 
<dt><b>--gst-plugin-load</b>=<i>PLUGINS</i></dt> 
<dd>Comma-separated list of plugins to preload in addition to the list stored in environment variable GST_PLUGIN_PATH</dd> 
<dt><b>--gst-disable-segtrap</b></dt> 
<dd>Disable trapping of segmentation faults during plugin loading</dd> 
<dt><b>--gst-disable-registry-update</b></dt> 
<dd>Disable updating the registry</dd> 
<dt><b>--gst-disable-registry-fork</b></dt> 
<dd>Disable spawning a helper process while scanning the registry</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--device</b></dt> 
<dd>The device or file to encode</dd> 
<dt><b>-p</b>, <b>--preset</b></dt> 
<dd>The preset values to use for encoding</dd> 
<dt><b>-x</b>, <b>--debug</b></dt> 
<dd>Spam a lot</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd>
</dl>
