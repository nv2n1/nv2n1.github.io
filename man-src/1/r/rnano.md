---

title: "rnano(1)"
name: "rnano"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnano/"
description: "rnano – a restricted nano"
---

<p>rnano – a restricted nano</p>
 <h2>SYNOPSIS</h2>
<pre><code>rnano [options]
    [[+line[,column]]
    file]...</code></pre><h2>DESCRIPTION</h2>
<p><b>rnano</b> runs the <b>nano</b> editor in restricted mode. This allows editing only the <i>file</i> (or files) specified on the command line.</p>
<p>In restricted mode, <b>nano</b> will:</p> <dl> 
<dt>•</dt> 
<dd>not make backups;</dd> 
<dt>•</dt> 
<dd>not read nor write the history files;</dd> 
<dt>•</dt> 
<dd>not allow suspending;</dd> 
<dt>•</dt> 
<dd>not allow spell checking;</dd> 
<dt>•</dt> 
<dd>not allow running any command in the shell;</dd> 
<dt>•</dt> 
<dd>not allow saving the current buffer under a different name;</dd> 
<dt>•</dt> 
<dd>not allow inserting another file or opening a new buffer;</dd> 
<dt>•</dt> 
<dd>not allow appending or prepending to any file.</dd>
</dl> <p>As an exception, before the specified file or files, the <i>nanorc</i> files are read, to allow customization. If customization should not be allowed, use option <b>-I</b> (<b>--ignorercfiles</b>) as well.</p>
<p>When no <i>file</i> is specified on the command line, the user may save the contents that they type into the new buffer under any name, except that existing files may not be overwritten. If the places where this new file may be created should be limited, then additionally use the option <b>-o</b> (<b>--operatingdir</b>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the available command-line options and exit.</dd>
</dl>
<p>For all existing options, see the <b><a href="/docs/linux/man/1-nano/">nano</a></b>(1) man page.</p>
 <h2>BUGS</h2>
<p>Please report bugs via <i>https://savannah.gnu.org/bugs/?group=nano</i>.</p>
 <h2>HOMEPAGE</h2>
<p><i>https://nano-editor.org/</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nano/">nano</a></b>(1)</p>
