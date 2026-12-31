---

title: "dumpkeys(1)"
name: "dumpkeys"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpkeys/"
description: "dumpkeys – dump keyboard translation tables"
---

<p>dumpkeys – dump keyboard translation tables</p> <h2>SYNOPSIS</h2>
<pre><code>dumpkeys [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>dumpkeys</b> writes, to the standard output, the current contents of the keyboard driver's translation tables, in the format specified by <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5).</p>
<p>Using the various options, the format of the output can be controlled and also other information from the kernel and the programs <b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1) and <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) can be obtained.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Prints the program's version number and a short usage message to the program's standard error output and exits.</dd> 
<dt><b>-i --short-info</b></dt> 
<dd>Prints some characteristics of the kernel's keyboard driver. The items shown are:</dd>
</dl>

<p>Keycode range supported by the kernel</p>
<p>This tells what values can be used after the <b>keycode</b> keyword in keytable files. See <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5) for more information and the syntax of these files.</p>
<p>Number of actions bindable to a key</p>

<p>This tells how many different actions a single key can output using various modifier keys. If the value is 16 for example, you can define up to 16 different actions to a key combined with modifiers. When the value is 16, the kernel probably knows about four modifier keys, which you can press in different combinations with the key to access all the bound actions.</p>
<p>Ranges of action codes supported by the kernel</p>

<p>This item contains a list of action code ranges in hexadecimal notation. These are the values that can be used in the right hand side of a key definition, ie. the <i>vv</i>'s in a line</p>
<p><b>keycode</b> <i>xx</i> = <i>vv vv vv vv</i></p>
<p>(see <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5) for more information about the format of key definition lines). <b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1) and <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) support a symbolic notation, which is preferable to the numeric one, as the action codes may vary from kernel to kernel while the symbolic names usually remain the same. However, the list of action code ranges can be used to determine, if the kernel actually supports all the symbols <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) knows, or are there maybe some actions supported by the kernel that have no symbolic name in your <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) program. To see this, you compare the range list with the action symbol list, see option <b>--long-info</b> below.</p> <p>Number of function keys supported by kernel</p>

<p>This tells the number of action codes that can be used to output strings of characters. These action codes are traditionally bound to the various function and editing keys of the keyboard and are defined to send standard escape sequences. However, you can redefine these to send common command lines, email addresses or whatever you like. Especially if the number of this item is greater than the number of function and editing keys in your keyboard, you may have some &quot;spare&quot; action codes that you can bind to AltGr-letter combinations, for example, to send some useful strings. See <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) for more details.</p>
<p>Function strings</p>

<p>You can see you current function key definitions with the command</p>
<p><b>dumpkeys --funcs-only</b></p> <dl> 
<dt><b>-l -s --long-info</b></dt> 
<dd>This option instructs <b>dumpkeys</b> to print a long information listing. The output is the same as with the <b>--short-info</b> appended with the list of action symbols supported by <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) and <b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), along with the symbols' numeric values.</dd> 
<dt><b>-n --numeric</b></dt> 
<dd>This option causes <b>dumpkeys</b> to by-pass the conversion of action code values to symbolic notation and to print the in hexadecimal format instead.</dd> 
<dt><b>-f --full-table</b></dt> 
<dd>This makes <b>dumpkeys</b> skip all the short-hand heuristics (see <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5)) and output the key bindings in the canonical form. First a keymaps line describing the currently defined modifier combinations is printed. Then for each key a row with a column for each modifier combination is printed. For example, if the current keymap in use uses seven modifiers, every row will have seven action code columns. This format can be useful for example to programs that post-process the output of <b>dumpkeys</b>.</dd> 
<dt><b>-S</b><i>shape</i><b> </b><i> </i><b>--shape=</b><i>shape</i></dt> 
<dd>Available shapes:</dd>
</dl>

<p><b>2</b> default output.</p>

<p><b>4</b> one line for each keycode.</p>

<p><b>8</b> one line for each (modifier,keycode) pair.</p>

<p><b>16</b> one line for each keycode until 1st hole.</p>
<dl> 
<dt><b>-1 --separate-lines</b></dt> 
<dd>This forces <b>dumpkeys</b> to write one line per (modifier,keycode) pair. It prefixes the word <i>plain</i> for plain keycodes.</dd> 
<dt><b>-t --funcs-only</b></dt> 
<dd>When this option is given, <b>dumpkeys</b> prints only the function key string definitions. Normally <b>dumpkeys</b> prints both the key bindings and the string definitions.</dd> 
<dt><b>-k --keys-only</b></dt> 
<dd>When this option is given, <b>dumpkeys</b> prints only the key bindings. Normally <b>dumpkeys</b> prints both the key bindings and the string definitions.</dd> 
<dt><b>-d --compose-only</b></dt> 
<dd>When this option is given, <b>dumpkeys</b> prints only the compose key combinations. This option is available only if your kernel has compose key support.</dd> 
<dt><b>-c</b><i>charset</i><b> </b><i> </i><b>--charset=</b><i>charset</i></dt> 
<dd>This instructs <b>dumpkeys</b> to interpret character code values according to the specified character set. This affects only the translation of character code values to symbolic names. Valid values for <i>charset</i> currently are <b>iso-8859-X</b>, Where X is a digit in 1-9. If no <i>charset</i> is specified, <b>iso-8859-1</b> is used as a default. This option produces an output line `charset &quot;iso-8859-X&quot;', telling loadkeys how to interpret the keymap. (For example, &quot;division&quot; is 0xf7 in iso-8859-1 but 0xba in iso-8859-8.)</dd> 
<dt><b>-C</b><i>dev</i><b> </b><i> </i><b>--console=</b><i>dev</i></dt> 
<dd>The affected console device can be specified using the <i>-C</i> (or <i>--console</i> ) option. This option supports exactly one device name.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Turn on verbose output.</dd> 
<dt><b>-V --version</b></dt> 
<dd>Prints version number and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/keymaps</i></dt> 
<dd>The recommended directory for keytable files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5)</p>
