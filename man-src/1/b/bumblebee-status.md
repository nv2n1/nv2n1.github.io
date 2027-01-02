---
title: "bumblebee-status(1)"
name: "bumblebee-status"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bumblebee-status/"
description: "bumblebee-status – status line generator for the i3 window manager"
---

<p>bumblebee-status – status line generator for the i3 window manager</p> <h2>SYNOPSIS</h2>
<pre><code>bumblebee-status [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>bumblebee-status</b> is a modular, themeable status line generator for the i3 window manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--config-file</b> &lt;config-file&gt;</dt> 
<dd>specify a configuration file to use</dd> 
<dt><b>-m</b>, <b>--modules</b> MODULES &lt;modules&gt;</dt> 
<dd>Specify a space-separated list of modules to load. The order of the list determines their order in the i3bar (from left to right). Use &lt;module&gt;:&lt;alias&gt; to provide an alias in case you want to load the same module multiple times, but specify different parameters.</dd> 
<dt><b>-p</b>, <b>--parameters</b> PARAMETERS &lt;parameters&gt;</dt> 
<dd>provide configuration parameters in the form of &lt;module&gt;.&lt;key&gt;=&lt;value&gt;</dd> 
<dt><b>-t</b>, <b>--theme</b> &lt;theme&gt;</dt> 
<dd>specify the theme to use for drawing modules</dd> 
<dt><b>-i</b>, <b>--iconset</b> &lt;iconset&gt;</dt> 
<dd>specify the name of an iconset to use (overrides theme default)</dd> 
<dt><b>-a</b>, <b>--autohide</b> AUTOHIDE &lt;modules&gt;</dt> 
<dd>specify a list of modules to hide when not in warning/error state</dd> 
<dt><b>-e</b>, <b>--errorhide</b> ERRORHIDE &lt;modules&gt;</dt> 
<dd>specify a list of modules that are hidden when in state error</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>add debug fields to i3 output</dd> 
<dt><b>-f</b>, <b>--logfile</b> &lt;logfile&gt;</dt> 
<dd>destination for the debug log file, if <b>-d</b> or <b>--debug</b> is specified; defaults to stderr</dd> 
<dt><b>-r</b>, <b>--right-to-left</b></dt> 
<dd>draw widgets from right to left, rather than left to right (which is the default)</dd> 
<dt><b>-l</b>, <b>--list</b> &lt;<i>modules</i>,<i>themes</i>,<i>modules-rst</i>&gt;</dt> 
<dd>display a list of available themes or available modules, along with their parameters</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2022 tobi-wan-kenobi.</p>
<p>This is free software; see the source for copying conditions. There is NO WARRANTY, to the extent permitted by law.</p>
