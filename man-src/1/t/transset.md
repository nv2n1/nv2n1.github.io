---

title: "transset(1)"
name: "transset"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transset/"
description: "transset – Set transparency on a window"
---

<p>transset – Set transparency on a window</p> <h2>SYNOPSIS</h2>
<pre><code>transset [-options ...] [opacity]</code></pre><h2>DESCRIPTION</h2>
<p><b>transset</b> is a simple program for X servers supporting the XFIXES, DAMAGE, and COMPOSITE extensions. It lets the user set the transparency on a window.</p>
<p>The <i>opacity</i> value is a number from 0 to 1, with zero being fully transparent and 1 being fully opaque. If no <i>opacity</i> argument is given, a default value of 0.75 is used for the opacity value. If neither <b>--inc</b> nor <b>--dec</b> are given, the opacity is treated as an absolute value and set to the given opacity value. If <b>--inc</b> or <b>--dec</b> is specified, then the opacity is treated as a relative value to increase or decrease the current opacity by.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display <i>display</i></b></dt> 
<dd>This option specifies the server to use; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This option displays a help message and exits.</dd> 
<dt><b>-t</b>, <b>--toggle</b></dt> 
<dd>This option forces a toggle of opacity. If the current opacity is not set to fully opaque (opacity 1.0), it will be reset to fully opaque. If the window is already fully opaque, the opacity will be set normally.</dd> 
<dt><b>-c</b>, <b>--click</b></dt> 
<dd>This option selects the target window by waiting for the user to click the mouse - the topmost window under the mouse cursor when the mouse click occurs will be used as the target.</dd> 
<dt><b>-p</b>, <b>--point</b></dt> 
<dd>This option selects the window currently under the cursor to be the target.</dd> 
<dt><b>-a</b>, <b>--actual</b></dt> 
<dd>This option selects the window that currently has input focus to be the target.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>name</i></dt> 
<dd>This option selects the target window by name, where <i>name</i> is matched as a regular expression, unless <b>--no-regex</b> is also specified.</dd> 
<dt><b>--no-regex</b></dt> 
<dd>This option disables treating the <i>name</i> argument to <b>--name</b> as a regular expression.</dd> 
<dt><b>-i</b>, <b>--id</b></dt> 
<dd>This option selects the target window by window id.</dd> 
<dt><b>--inc</b></dt> 
<dd>This option increases the window opacity by the given <i>opacity</i> argument.</dd> 
<dt><b>--dec</b></dt> 
<dd>This option decreases the window opacity by the given <i>opacity</i> argument.</dd> 
<dt><b>-m</b>, <b>--min</b> <i>opacity</i></dt> 
<dd>This option sets the minimum possible opacity value. It defaults to 0 if this option is not given.</dd> 
<dt><b>-x</b>, <b>--max</b> <i>opacity</i></dt> 
<dd>This option sets the maximum possible opacity value. It defaults to 1 if this option is not given.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>This option prints some additional debug info as the program operates.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>This option prints the program version number and exits.</dd>
</dl> <h2>BUGS</h2>
<p>Probably. Please report any you find to https://gitlab.freedesktop.org/xorg/app/transset/.</p> <h2>AUTHORS</h2>
<p>Matthew Hawn</p>
