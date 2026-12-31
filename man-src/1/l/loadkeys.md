---

title: "loadkeys(1)"
name: "loadkeys"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loadkeys/"
description: "loadkeys – load keyboard translation tables"
---

<p>loadkeys – load keyboard translation tables</p> <h2>SYNOPSIS</h2>
<pre><code>loadkeys [OPTION]... FILENAME...
loadkeys --default
loadkeys --mktable
loadkeys --bkeymap
loadkeys --tkeymap[=shape]
loadkeys --parse</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>loadkeys</b> reads the file or files specified by <i>FILENAME...</i>. Its main purpose is to load the kernel keymap for the console. You can specify console device by the <i>-C</i> (or <i>--console</i> ) option.</p> <h2>RESET TO DEFAULT</h2>
<p>If the <i>-d</i> (or <i>--default</i> ) option is given, <b>loadkeys</b> loads a default keymap, probably the file <i>defkeymap.map</i> either in <i>/usr/share/keymaps</i> or in <i>/usr/src/linux/drivers/tty/vt</i>. (Probably the former was user-defined, while the latter is a qwerty keyboard map for PCs - maybe not what was desired.) Sometimes, with a strange keymap loaded (with the minus on some obscure unknown modifier combination) it is easier to type `loadkeys defkeymap.map'.</p> <h2>LOAD KERNEL KEYMAP</h2>
<p>The main function of <b>loadkeys</b> is to load or modify the keyboard driver's translation tables. When specifying the file names, standard input can be denoted by dash (-). If no file is specified, the data is read from the standard input.</p>
<p>For many countries and keyboard types appropriate keymaps are available already, and a command like `loadkeys uk' might do what you want. On the other hand, it is easy to construct one's own keymap. The user has to tell what symbols belong to each key. She can find the keycode for a key by use of <b><a href="/docs/linux/man/1-showkey/">showkey</a></b>(1), while the keymap format is given in <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5) and can also be seen from the output of <b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1).</p> <h2>LOAD KERNEL ACCENT TABLE</h2>
<p>If the input file does not contain any compose key definitions, the kernel accent table is left unchanged, unless the <i>-c</i> (or <i>--clearcompose</i> ) option is given, in which case the kernel accent table is emptied. If the input file does contain compose key definitions, then all old definitions are removed, and replaced by the specified new entries. The kernel accent table is a sequence of (by default 68) entries describing how dead diacritical signs and compose keys behave. For example, a line</p>

<p>compose ',' 'c' to ccedilla</p>
<p>means that &lt;ComposeKey&gt;&lt;,&gt;&lt;c&gt; must be combined to &lt;ccedilla&gt;. The current content of this table can be see using `dumpkeys --compose-only'.</p> <h2>LOAD KERNEL STRING TABLE</h2>
<p>The option <i>-s</i> (or <i>--clearstrings</i> ) clears the kernel string table. If this option is not given, <b>loadkeys</b> will only add or replace strings, not remove them. (Thus, the option -s is required to reach a well-defined state.) The kernel string table is a sequence of strings with names like F31. One can make function key F5 (on an ordinary PC keyboard) produce the text `Hello!', and Shift+F5 `Goodbye!' using lines</p>

<p>keycode 63 = F70 F71
<br/>
string F70 = &quot;Hello!&quot;
<br/>
string F71 = &quot;Goodbye!&quot;</p>
<p>in the keymap. The default bindings for the function keys are certain escape sequences mostly inspired by the VT100 terminal.</p> <h2>CREATE KERNEL SOURCE TABLE</h2>
<p>If the <i>-m</i> (or <i>--mktable</i> ) option is given <b>loadkeys</b> prints to the standard output a file that may be used as <i>/usr/src/linux/drivers/tty/vt/defkeymap.c,</i> specifying the default key bindings for a kernel (and does not modify the current keymap).</p> <h2>CREATE BINARY KEYMAP</h2>
<p>If the <i>-b</i> (or <i>--bkeymap</i> ) option is given <b>loadkeys</b> prints to the standard output a file that may be used as a binary keymap as expected by Busybox <b>loadkmap</b> command (and does not modify the current keymap).</p> <h2>CREATE TEXT KEYMAP</h2>
<p>If the <i>-t</i> (or <i>--tkeymap</i> ) option is given <b>loadkeys</b> prints to the standard output a file that may be used as a text keymap as expected by <b>loadkeys</b> command (and does not modify the current keymap). An optional argument can be used to select the shape of the output format: <i>-t</i><b>shape</b> (or <i>--tkeymap=</i><b>shape</b> ).</p>
<p>Available shapes:</p>

<p><b>2</b> default output.</p>

<p><b>4</b> one line for each keycode.</p>

<p><b>8</b> one line for each (modifier,keycode) pair.</p>

<p><b>16</b> one line for each keycode until 1st hole.</p> <h2>UNICODE MODE</h2>
<p><b>loadkeys</b> automatically detects whether the console is in Unicode or ASCII (XLATE) mode. When a keymap is loaded, literal keysyms (such as <b>section</b>) are resolved accordingly; numerical keysyms are converted to fit the current console mode, regardless of the way they are specified (decimal, octal, hexadecimal or Unicode).</p>
<p>The <i>-u</i> (or <i>--unicode</i>) switch forces <b>loadkeys</b> to convert all keymaps to Unicode. If the keyboard is in a non-Unicode mode, such as XLATE, <b>loadkeys</b> will change it to Unicode for the time of its execution. A warning message will be printed in this case.</p>
<p>It is recommended to run <b><a href="/docs/linux/man/1-kbd_mode/">kbd_mode</a></b>(1) before <b>loadkeys</b> instead of using the <i>-u</i> option.</p> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-a --ascii</b></dt> 
<dd>Force conversion to ASCII.</dd> 
<dt><b>-h --help</b></dt> 
<dd><b>loadkeys</b> prints its version number and a short usage message to the programs standard error output and exits.</dd> 
<dt><b>-p --parse</b></dt> 
<dd><b>loadkeys</b> searches and parses keymap without action.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd><b>loadkeys</b> suppresses all normal output.</dd> 
<dt><b>-V --version</b></dt> 
<dd><b>loadkeys</b> prints version number and exits.</dd>
</dl> <h2>WARNING</h2>
<p>Note that anyone having read access to <b>/dev/console</b> can run <b>loadkeys</b> and thus change the keyboard layout, possibly making it unusable. Note that the keyboard translation table is common for all the virtual consoles, so any changes to the keyboard bindings affect all the virtual consoles simultaneously.</p>
<p>Note that because the changes affect all the virtual consoles, they also outlive your session. This means that even at the login prompt the key bindings may not be what the user expects.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/keymaps</i></dt> 
<dd>default directory for keymaps.</dd> 
<dt><i>/usr/src/linux/drivers/tty/vt/defkeymap.map</i></dt> 
<dd>default kernel keymap.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5)</p>
