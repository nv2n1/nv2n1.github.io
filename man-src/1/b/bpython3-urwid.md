---
title: "bpython3-urwid(1)"
name: "bpython3-urwid"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpython3-urwid/"
description: "bpython – a fancy {curtsies, curses, urwid} interface to the Python interactive interpreter"
---

<p>bpython – a fancy {curtsies, curses, urwid} interface to the Python interactive interpreter</p> <h2>SYNOPSIS</h2>
<p>bpython [options] [file [args]]</p><p>bpython-curses [options] [file [args]]</p><p>bpython-urwid [options] [file [args]]</p><h2>DESCRIPTION</h2>
<p>The idea is to provide the user with all the features in-line, much like modern IDEs, but in a simple, lightweight package that can be run in a terminal window.</p> <dl> 
<dt><b>In-line syntax highlighting.</b></dt> 
<dd>Highlights commands as you type!</dd> 
<dt><b>Readline-like autocomplete with suggestions displayed as you type.</b></dt> 
<dd>Press tab to complete expressions when there's only one suggestion.</dd> 
<dt><b>Expected parameter list.</b></dt> 
<dd>This displays a list of parameters for any function you call. It uses the inspect module, then tries pydoc.</dd> 
<dt><b>Rewind.</b></dt> 
<dd>This is a bit misleading, but it code that has been entered is remembered, and when you Rewind, it pops the last line and re-evaluates the entire code. This is error-prone, and mostly useful for defining classes and functions.</dd> 
<dt><b>Pastebin code/write to file.</b></dt> 
<dd>This posts the current buffer to a pastebin (bpaste.net) or writes it to a file.</dd> 
<dt><b>Flush curses screen to stdout.</b></dt> 
<dd>Unlike other curses apps, bpython dumps the screen data to stdout when you quit, so you see what you've done in the buffer of your terminal.</dd>
</dl><h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. If <b>bpython</b> sees an argument it does not know, execution falls back to the regular Python interpreter.</p>
<p>The following options are supported by all frontends:</p> <dl> 
<dt><b>--config<b>=</b></b><i><b>&lt;config&gt;</b></i></dt> 
<dd>Use &lt;config&gt; instead of default config file.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show the help message and exit.</dd> 
<dt><b>-i<b>,</b><b> --interactive</b></b></dt> 
<dd>Drop to bpython shell after running file instead of exiting. The PYTHONSTARTUP file is not read.</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>Do not flush the output to stdout.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Print <b>bpython</b>'s version and exit.</dd> 
<dt><b>-l</b><i> &lt;level&gt;,<b></b></i><b><b> --log-level</b><b>=</b></b><i><b>&lt;level&gt;</b></i></dt> 
<dd>Set logging level</dd> 
<dt><b>-L</b><i> &lt;file&gt;,<b></b></i><b><b> --log-output</b><b>=</b></b><i><b>&lt;file&gt;</b></i></dt> 
<dd>Set log output file</dd>
</dl><p>In addition to the above options, <b>bpython</b> also supports the following options:</p> <dl> 
<dt><b>-p</b><i> file,<b></b></i><b><b> --paste</b><b>=</b></b><i><b>file</b></i></dt> 
<dd>Paste in the contents of a file at startup.</dd>
</dl><p>In addition to the common options, <b>bpython-urwid</b> also supports the following options if Twisted is available:</p> <dl> 
<dt><b>-r</b><i> &lt;reactor&gt;,<b></b></i><b><b> --reactor</b><b>=</b></b><i><b>&lt;reactor&gt;</b></i></dt> 
<dd>Use Twisted's &lt;reactor&gt; instead of urwid's event loop.</dd> 
<dt><b>--help-reactors</b></dt> 
<dd>Display a list of available Twisted reactors.</dd> 
<dt><b>-p</b><i> &lt;plugin&gt;,<b></b></i><b><b> --plugin</b><b>=</b></b><i><b>&lt;plugin&gt;</b></i></dt> 
<dd>Execute a <b>twistd</b> plugin. Use <b>twistd</b> to get a list of available plugins. Use -- to pass options to the plugin.</dd> 
<dt><b>-s</b><i> &lt;port&gt;,<b></b></i><b><b> --server</b><b>=</b></b><i><b>&lt;port&gt;</b></i></dt> 
<dd>Run an eval server on port &lt;port&gt;. This option forces the use of a Twisted reactor.</dd>
</dl><h2>KEYS</h2>
<p><b>bpython</b>'s keys are fully configurable. See &lt;http://docs.bpython-interpreter.org/configuration.html#keyboard&gt;</p> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/bpython/config</b></p>
<p>Your bpython config. See sample-config (in /usr/share/doc/bpython/examples on Debian) for various options you can use, or read <b><a href="/docs/linux/man/5-bpython-config/">bpython-config</a>(5)</b>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;http://github.com/bpython/bpython/issues/&gt; for a list of known issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-bpython-config/">bpython-config</a>(5)</b>, <b><a href="/docs/linux/man/1-python/">python</a>(1)</b></p> <h2>AUTHOR</h2>
<p><b>bpython</b> was written by Robert Anthony Farrell &lt;&lt;robertanthonyfarrel@gmail.com&gt;&gt; and his bunch of loyal followers.</p>
<p>This manual page was written by Jørgen Pedersen Tjernø &lt;&lt;jorgen@devsoft.no&gt;&gt;, for the Debian project (but may be used by others).</p> <h2>Copyright</h2>
<p>2008-2022 Bob Farrell, Andreas Stuehrk, Sebastian Ramacher, Thomas Ballinger, et al.</p>
