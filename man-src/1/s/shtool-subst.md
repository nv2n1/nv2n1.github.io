---

title: "shtool-subst(1)"
name: "shtool-subst"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-subst/"
description: "shtool-subst – GNU shtool sed(1) substitution operations"
---

<p>shtool-subst – GNU shtool <a href="/docs/linux/man/1-sed/">sed</a>(1) substitution operations</p> <h2>SYNOPSIS</h2>
<pre><code>shtool subst [-v|--verbose] [-t|--trace] [-n|--nop] [-w|--warning] [-q|--quiet] [-s|--stealth] [-i|--interactive] [-b|--backup ext] [-e|--exec cmd] [-f|--file cmd-file] [file] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command applies one or more <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) substitution operations to <i>stdin</i> or any number of files.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-n</b>, <b>--nop</b></dt> 
<dd>No operation mode. Actual execution of the essential shell commands which would be executed is suppressed.</dd> 
<dt><b>-w</b>, <b>--warning</b></dt> 
<dd>Show warning on substitution operation resulting in no content change on <i>every</i> file. The default is to show a warning on substitution operations resulted in no content change on <i>all</i> files.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warning on substitution operation resulting in no content change.</dd> 
<dt><b>-s</b>, <b>--stealth</b></dt> 
<dd>Stealth operation. Preserve timestamp on <i>file</i>.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Enter interactive mode where the user has to approve each operation.</dd> 
<dt><b>-b</b>, <b>--backup</b> <i>ext</i></dt> 
<dd>Preserve backup of original file using file name extension <i>ext</i>. Default is to overwrite the original file.</dd> 
<dt><b>-e</b>, <b>--exec</b> <i>cmd</i></dt> 
<dd>Specify <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) command directly.</dd> 
<dt><b>-f</b>, <b>--file</b> <i>cmd-file</i></dt> 
<dd>Read <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) command from <i>file</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool subst -i -e 's;(c) \([0-9]*\)-2000;(c) \1-2001;' *.[ch]
 #    RPM spec-file
 %install
     shtool subst -v -n \
         -e 's;^\(prefix=\).*;\1 $RPM_BUILD_ROOT%{_prefix};g' \
         -e 's;^\(sysconfdir=\).*;\1 $RPM_BUILD_ROOT%{_prefix}/etc;g' \
         `find . -name Makefile -print`
     make install
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>subst</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 2001 for <b>GNU shtool</b>. It was prompted by the need to have a uniform and convenient patching frontend to <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) operations in the <b>OpenPKG</b> package specifications.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1).</p>
