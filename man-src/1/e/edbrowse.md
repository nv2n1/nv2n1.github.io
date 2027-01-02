---
title: "edbrowse(1)"
name: "edbrowse"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edbrowse/"
description: "edbrowse – text editor and web browser"
---

<p>edbrowse – text editor and web browser</p> <h2>SYNOPSIS</h2>
<p>edbrowse [ file1 ] [ file2 ] ...</p><p>edbrowse [ url1 ] [ url2 ] ...</p><h2>DESCRIPTION</h2>
<p>Complete documentation can be found in the user's guide; see below.</p>
<p><b>edbrowse</b> is a line-oriented text editor very similar to <b><a href="/docs/linux/man/1-ed/">ed</a></b>(1), It is used to create, display, modify and otherwise manipulate text files.</p>
<p>In addition <b>edbrowse</b> can be used to display web pages and edit the contents of these pages. It supports the use of forms and Javascript in web pages.</p>
<p>If <b>edbrowse</b> is invoked with a <i>file</i> argument, then a copy of <i>file</i> is read into the editor's buffer. If it is invoked with a <i>url</i> argument, then the <i>url</i> is read into the editor's buffer and the HTML is rendered as text. Changes are made to this copy and not directly to <i>file</i> or <i>url</i> itself.</p>
<p>Please refer to <b><a href="/docs/linux/man/1-ed/">ed</a></b>(1) for further details regarding the editing commands. Explanation of the browsing functions can be found in the HTML documentation.</p> <h2>EXAMPLES</h2>
<p>To read the HTML documentation you can do</p>
<dl> 
 
<dd><b>edbrowse /usr/share/doc/edbrowse/usersguide.html</b></dd>
</dl>
<p>To read (say) 20 lines of the buffer at a time starting from the top use the command <i>`0z20'</i> followed by repeating <i>`z'</i> to scroll another 20 lines at a time.</p>
<p>To quit the editor completely type <i>`qt'</i> . Upon quitting <b>edbrowse</b>, any changes not explicitly saved with a <i>`w'</i> command are lost. The <i>`w'</i> command does not apply to URLs but one can save the corresponding buffer to a file by the command <i>w file</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display the usage message.</dd> 
<dt><b>-e</b></dt> 
<dd>Batch mode. This option causes <b>edbrowse</b> to exit when it encounters an error.</dd> 
<dt><b>-d?</b></dt> 
<dd>Debug level. Can be set to a value between 0 and 9. The default is 1 which prints the sizes of buffers. Some people like 2 which prints out URLs as they are retrieved. This value can be changed within the editor with the <i>dbx</i> command with x a value between 0 and 9.</dd> 
<dt><b>-c</b></dt> 
<dd>Edit config file. This command suppresses the processing of the configuration file and starts editing it instead. This option is useful if the file is syntactically incorrect or otherwise corrupted.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$XDG_CONFIG_HOME/edbrowse/ebrc</i></dt> 
<dd>Configuration file. The file which <b>edbrowse</b> reads when it starts up. If the file exists then it must be syntactically correct. When <b>XDG_CONFIG_HOME</b> is unset, <i>$HOME/.config/edbrowse/ebrc</i> is used instead.</dd> 
<dt><i>$HOME/.ebrc</i></dt> 
<dd>Fallback configuration file, consulted when no file exists in the location above. This is also where <b>edbrowse</b> writes the initial configuration on first start.</dd> 
<dt><i>/usr/share/edbrowse/plugins</i></dt> 
<dd>Configuration fragments for the standard plugins, pulled in by the <i>optinclude</i> lines of the generated configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>When an error occurs, if <b>edbrowse</b> it prints a `?' and returns to command mode. An explanation of the last error can be printed with the <i>`h'</i> (help) command.</p>
<p>Attempting to quit <b>edbrowse</b> with the <i>`q'</i> command or trying to edit another file before writing a modified buffer results in an error. If the command is entered a second time, it succeeds, but any changes to the buffer are lost.</p> <h2>BUGS</h2>
<p>This manual page is not complete. Users should refer to the HTML documentation for fuller details of the configuration options and for details of the use of edbrowse.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ed/">ed</a></i>(1), <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1), <i><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></i>(3).</p>
<p>The provides greater detail about the program.</p> <h2>AUTHORS</h2>
<p>This manual page was originally written by Kapil Hari Paranjape &lt;kapil@imsc.res.in&gt;, for the Debian GNU/Linux system (but it may be used by others).</p>
<p>The <b>edbrowse</b> program is written by Karl Dahlke &lt;eklhad@gmail.com&gt;. The author maintains for the program.</p>
