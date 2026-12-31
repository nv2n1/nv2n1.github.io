---

title: "xconsole(1)"
name: "xconsole"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xconsole/"
description: "xconsole – monitor system console messages with X"
---

<p>xconsole – monitor system console messages with X</p> <h2>SYNOPSIS</h2>
<pre><code>xconsole [-toolkitoption ...] [-file file-name] [-notify] [-stripNonprint] [-daemon] [-verbose] [-exitOnFail]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xconsole</i> program displays messages which are usually sent to /dev/console.</p> <h2>OPTIONS</h2>
<p><i>Xconsole</i> accepts all of the standard X Toolkit command line options along with the additional options listed below:</p>
<dl> 
<dt><b>-file <i>file-name</i></b></dt> 
<dd>To monitor some other device, use this option to specify the device name. This does not work on regular files as they are always ready to be read from.</dd> 
<dt><b>-notify -nonotify</b></dt> 
<dd>When new data are received from the console and the notify option is set, the icon name of the application has &quot; *&quot; appended, so that it is evident even when the application is iconified. -notify is the default.</dd> 
<dt><b>-daemon</b></dt> 
<dd>This option causes <i>xconsole</i> to place itself in the background, using fork/exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>When set, this option directs <i>xconsole</i> to display an informative message in the first line of the text buffer.</dd> 
<dt><b>-exitOnFail</b></dt> 
<dd>When set, this option directs <i>xconsole</i> to exit when it is unable to redirect the console output.</dd> 
<dt><b>-saveLines <i>count</i></b></dt> 
<dd>When set, <i>xconsole</i> only preserves <i>count</i> lines of message history instead of growing the text buffer without bound (a <i>count</i> of zero - the default - is treated as placing no limit on the history).</dd>
</dl> <h2>X DEFAULTS</h2>
<p>This program uses the <i>Athena Text</i> widget, look in the <i>Athena Widget Set</i> documentation for controlling it.</p>
<p><i>Xconsole</i> otherwise accepts resources of the same names as the command-line options (without the leading dash). &quot;file&quot; is a string type, &quot;saveLines&quot; an integer, and the remaining options are booleans.</p> <h2>WIDGETS</h2>
<p>In order to specify resources, it is useful to know the hierarchy of the widgets which compose <i>xconsole</i>. In the notation below, indentation indicates hierarchical structure. The widget class name is given first, followed by the widget instance name.</p>

<pre>XConsole  xconsole
     XConsole  text</pre>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/X11/app-defaults/XConsole</i></dt> 
<dd>specifies required resources</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-xrdb/">xrdb</a>(1), Athena Text widget</p> <h2>AUTHOR</h2>
<p>Keith Packard (MIT X Consortium)</p>
