---

title: "autoupdate(1)"
name: "autoupdate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoupdate/"
description: "autoupdate – Update a configure.ac to a newer Autoconf"
---

<p>autoupdate – Update a configure.ac to a newer Autoconf</p> <h2>SYNOPSIS</h2>
<pre><code>autoupdate [OPTION]... [TEMPLATE-FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Update each TEMPLATE-FILE if given, or 'configure.ac' if present, or else 'configure.in', to the syntax of the current version of Autoconf. The original files are backed up.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>consider all files obsolete</dd>
</dl> <h3>Library directories:</h3>
<dl> 
<dt><b>-B</b>, <b>--prepend-include</b>=<i>DIR</i></dt> 
<dd>prepend directory DIR to search path</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>append directory DIR to search path</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie and Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:bug-autoconf@gnu.org">bug-autoconf@gnu.org</a>, or via Savannah: <a href="https://savannah.gnu.org/support/?group=autoconf">https://savannah.gnu.org/support/?group=autoconf</a>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+/Autoconf: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;, &lt;https://gnu.org/licenses/exceptions.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-automake/">automake</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b>config.guess</b>(1), <b>config.sub</b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for Autoconf is maintained as a Texinfo manual. To read the manual locally, use the command</p>
<dl> 
 
<dd><b>info autoconf</b></dd>
</dl>
<p>You can also consult the Web version of the manual at <a href="https://gnu.org/software/autoconf/manual/">https://gnu.org/software/autoconf/manual/</a>.</p>
