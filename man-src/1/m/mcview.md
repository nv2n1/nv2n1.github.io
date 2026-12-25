---

title: "mcview(1)"
name: "mcview"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcview/"
description: "mcview – Internal file viewer of GNU Midnight Commander."
---

<p>mcview – Internal file viewer of GNU Midnight Commander.</p> <h2>SYNOPSIS</h2>
<pre><code>mcview [-bcCdfhstVx?] file</code></pre><h2>DESCRIPTION</h2>
<p>mcview is a link to <b>mc</b>, the main GNU Midnight Commander executable. Executing GNU Midnight Commander under this name requests staring the internal viewer and opening the <i>file</i> specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-b</i></dt> 
<dd>Force black and white display.</dd> 
<dt><i>-c</i></dt> 
<dd>Force color mode on terminals where <b>mcview</b> defaults to black and white.</dd> 
<dt><i>-C &lt;keyword&gt;=&lt;fgcolor&gt;,&lt;bgcolor&gt;,&lt;attributes&gt;:&lt;keyword&gt;= ...</i></dt> 
<dd>Specify a different color set. See the <b>Colors</b> section in <a href="/docs/linux/man/1-mc/">mc</a>(1) for more information.</dd> 
<dt><i>-d</i></dt> 
<dd>Disable mouse support.</dd> 
<dt><i>-f</i></dt> 
<dd>Display the compiled-in search paths for Midnight Commander files.</dd> 
<dt><i>-t</i></dt> 
<dd>Used only if the code was compiled with S-Lang and terminfo: it makes Midnight Commander use the value of the <b>TERMCAP</b> variable for the terminal information instead of the information on the system wide terminal database</dd> 
<dt><i>-V</i></dt> 
<dd>Displays the version of the program.</dd> 
<dt><i>-x</i></dt> 
<dd>Forces xterm mode. Used when running on xterm-capable terminals (two screen modes, and able to send mouse escape sequences).</dd>
</dl> <h2>COLORS</h2>
<p>The default colors may be changed by appending to the <b>MC_COLOR_TABLE</b> environment variable. Foreground and background colors pairs may be specified for example with:</p>

<pre>MC_COLOR_TABLE=&quot;$MC_COLOR_TABLE:\
normal=lightgray,black:\
selected=black,green&quot;</pre> <h2>FILES</h2>
<p><i>/usr/share/mc/help/mc.hlp</i></p>
<dl> 
 
<dd>The help file for the program.</dd>
</dl>
<p><i>/usr/share/mc/mc.ini</i></p>
<dl> 
 
<dd>The default system-wide setup for GNU Midnight Commander, used only if the user's own ~/.config/mc/ini file is missing.</dd>
</dl>
<p><i>/usr/share/mc/mc.lib</i></p>
<dl> 
 
<dd>Global settings for Midnight Commander. Settings in this file affect all users, whether they have ~/.config/mc/ini or not.</dd>
</dl>
<p><i>~/.config/mc/ini</i></p>
<dl> 
 
<dd>User's own setup. If this file is present, the setup is loaded from here instead of the system-wide startup file.</dd>
</dl> <h2>LICENSE</h2>
<p>This program is distributed under the terms of the GNU General Public License as published by the Free Software Foundation. See the built-in help of Midnight Commander for details on the License and the lack of warranty.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this program can be found at http://ftp.midnight-commander.org/.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mc/">mc</a>(1), <a href="/docs/linux/man/1-mcedit/">mcedit</a>(1)</p> <h2>BUGS</h2>
<p>Bugs should be reported to https://www.midnight-commander.org/.</p>
