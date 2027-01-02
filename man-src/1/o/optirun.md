---
title: "optirun(1)"
name: "optirun"
section: "1"
letter: "o"
url: "/docs/linux/man/1-optirun/"
description: "optirun – run programs on the discrete video card"
---

<p>optirun – run programs on the discrete video card</p> <h2>SYNOPSIS</h2>
<pre><code>optirun [OPTION]... command [command options...]</code></pre><h2>DESCRIPTION</h2>
<p>Run an application using the discrete video card.</p>
<dl> 
<dt><b>--failsafe</b></dt> 
<dd>run a program even if the nvidia card is unavailable</dd> 
<dt><b>--no-failsafe</b></dt> 
<dd>do not run a program if the nvidia card is unavailable</dd> 
<dt><b>--no-xorg</b></dt> 
<dd>do not start secondary X server (implies <b>-b</b> none)</dd> 
<dt><b>-b</b>, <b>--bridge</b> METHOD</dt> 
<dd>acceleration/displaying bridge to use. Valid values are auto, virtualgl and primus. The <b>--vgl-</b>* options only make sense when using the virtualgl bridge, while the <b>--primus-</b>* options apply only when using the primus bridge. Additionally, value none is recognized, and its effect is to add paths to driver libraries to LD_LIBRARY_PATH (useful for nvidia-settings and CUDA applications)</dd> 
<dt><b>-c</b>, <b>--vgl-compress</b> METHOD</dt> 
<dd>image compression or transport to use with VirtualGL. Valid values for METHOD are proxy, jpeg, rgb, xv and yuv. Changing this setting may affect performance, CPU usage and image quality</dd> 
<dt><b>--vgl-options</b> OPTS</dt> 
<dd>a space-separated list of command options to be passed to vglrun. Useful for debugging virtualgl by passing options to it like +tr. These OPTS override the settings from optirun so be careful with setting it</dd> 
<dt><b>--primus-ldpath</b> PATH</dt> 
<dd>a colon-separated list of paths which are searched for the primus libGL.so.1</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>suppresses all logging messages</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity level of log messages. It can be specified up to two times (or five if <b>--quiet</b> is used)</dd> 
<dt><b>--debug</b></dt> 
<dd>show all logging messages by setting the verbosity level to the maximum</dd> 
<dt><b>-C</b>, <b>--config</b> FILE</dt> 
<dd>retrieve settings for Bumblebee from FILE</dd> 
<dt><b>-d</b>, <b>--display</b> VDISPLAY</dt> 
<dd>find the Bumblebee X server on VDISPLAY. Do not confuse this option with the DISPLAY environment variable. By default, PATH is queried from the daemon</dd> 
<dt><b>-l</b>, <b>--ldpath</b> PATH</dt> 
<dd>libraries like libGL.so are searched in PATH (useful for the nvidia driver). By default, PATH is queried from the</dd> 
<dt><b>-s</b>, <b>--socket</b> FILENAME</dt> 
<dd>use FILENAME for communication with the daemon</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>optirun glxspheres</dt> 
<dd>Runs the graphics demo supplied with Virtual GL.</dd> 
<dt>optirun -c yuv glxspheres</dt> 
<dd>Runs a program with the yuv transport method for better performance.</dd> 
<dt>optirun firefox http://example.com</dt> 
<dd>Run a program with arguments.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs on &lt;http://Bumblebee-Project.org/issues&gt; <br/> Bumblebee homepage: &lt;http://Bumblebee-Project.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 The Bumblebee Project License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
