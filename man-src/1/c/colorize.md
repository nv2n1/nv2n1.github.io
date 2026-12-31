---

title: "colorize(1)"
name: "colorize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colorize/"
description: "colorize – colorize text on terminal with ANSI escape sequences"
---

<p>colorize – colorize text on terminal with ANSI escape sequences</p> <h2>SYNOPSIS</h2>
<p>colorize [option]... (foreground) [-|file]</p><p>colorize [option]... (foreground)/(background) [-|file]</p><p>colorize --clean[-all] [-|file]</p><p>colorize -hV</p><h2>DESCRIPTION</h2>
<p>Colorizes text read from standard input stream or file by using ANSI escape sequences (and also vice versa, i.e. cleaning text from sequences) and prints resulting output to the terminal.</p>
<p>When colorizing text, (foreground) and eventually (background) may be either one of following color values: none, black, red, green, yellow, blue, magenta, cyan, white, default or random. First character of color name in upper case denotes increased intensity, whereas for lower case colors will be of normal intensity. If &quot;none&quot; is chosen, no escape sequences will be emitted.</p>
<p>Color escape sequences are added per each line, hence colored lines can be safely extracted.</p>
<p>When de-colorizing text, --clean omits color escape sequences which were emitted by colorize (see NOTES for list), whereas --clean-all omits all valid ones. If in doubt, consider using --clean-all.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--attr=<i>ATTR1,ATTR2,...</i></b></dt> 
<dd>set attributes by name</dd>
</dl>
<p>Attributes: bold, underscore, blink, reverse and concealed.</p>
<dl> 
<dt><b>--clean</b></dt> 
<dd>clean text from color escape sequences emitted by colorize</dd> 
<dt><b>--clean-all</b></dt> 
<dd>clean text from all valid color escape sequences</dd> 
<dt><b>-c</b>, <b>--config=<i>PATH</i></b></dt> 
<dd>alternate configuration file location</dd> 
<dt><b>--exclude-random=<i>COLOR</i></b></dt> 
<dd>text color to be excluded when selecting a random foreground color</dd> 
<dt><b>--omit-color-empty</b></dt> 
<dd>omit printing color escape sequences for empty lines</dd> 
<dt><b>--rainbow-fg</b></dt> 
<dd>enable foreground color rainbow mode</dd> 
<dt><b>--rainbow-bg</b></dt> 
<dd>enable background color rainbow mode</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help screen and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version data and exit</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.colorize.conf</b></dt> 
<dd>user configuration file</dd>
</dl>

<p>If the aforementioned file exists, it is read, parsed and processed prior to handling the command-line options. Command-line options override configuration values, but are currently not capable of unsetting them. If unsetting is desired, comment them out or remove them.</p>

<p><b>Sample configuration file</b></p>
<pre># ~/.colorize.conf
attr = bold,underscore
color = magenta # favorite one
exclude-random = black
omit-color-empty = yes
rainbow-fg = no
rainbow-bg = no</pre> 
<p><b>Configurable options and values</b></p>
<pre>attr             (values same as command-line option)
color            (value  same as command-line colors)
exclude-random   (value  same as command-line option)
omit-color-empty (yes/no)
rainbow-fg       (yes/no)
rainbow-bg       (yes/no)</pre> 
<p><b>Syntax</b></p><p>Each line ought to start with a name of an option, followed by = and an optional value. Leaving the value blank, unsets the option.</p><p>Whitespace is allowed before the option name, after the option name, before the option value and after the option value.</p>
<p>Comments may be placed before or after the option is set. Everything following the '#' sign is treated as being commented out.</p> <h2>NOTES</h2>
<p>The list of color escape sequence codes being emitted and omitted is as follows:</p>
<ul> <li>30-37,39 (foreground colors)</li> <li>1-9;30-37,39 (foreground colors with attributes)</li> <li>40-47,49 (background colors)</li> <li>0 (reset)</li>
</ul> <h2>EXAMPLES</h2>
<dl> 
<dt>$ <b>colorize green /etc/motd</b></dt> 
<dd>Print file /etc/motd with green as foreground color</dd> 
<dt>$ <b>colorize green/black /etc/motd</b></dt> 
<dd>Print file /etc/motd with green as foreground and black as background color</dd> 
<dt>$ <b>colorize green /etc/motd | colorize --clean</b></dt> 
<dd>Print input from stdin with color escape sequences omitted</dd> 
<dt>$ <b>git log -1 -p --color | colorize --clean-all</b></dt> 
<dd>Print input from stdin with all color escape sequences omitted</dd> 
<dt>$ <b>colorize --attr=bold green /etc/motd</b></dt> 
<dd>Print file /etc/motd with bold green as foreground color</dd>
</dl> <h2>AUTHOR</h2>
<p>Steven Schubiger &lt;stsc@refcnt.org&gt;</p>
