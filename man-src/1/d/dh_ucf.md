---

title: "dh_ucf(1)"
name: "dh_ucf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_ucf/"
description: "dh_ucf – register configuration files with ucf"
---

<p>dh_ucf – register configuration files with ucf</p> <h2>SYNOPSIS</h2>
<pre><code>dh_ucf [debhelper options] [-A] [-n] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_ucf</b> is a debhelper program that is responsible for generating the <i>postinst</i> and <i>postrm</i> commands that register files with <b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1) and <b><a href="/docs/linux/man/1-ucfr/">ucfr</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.ucf</dt> 
<dd>List pairs of source and destination files to register with ucf. Each pair should be put on its own line, with the source and destination separated by whitespace. Both source and destination must be absolute paths. The source should be a file that is provided by your package, typically in /usr/share/, while the destination is typically a file in /etc/. <p>A dependency on ucf will be generated in <b>${misc:Depends}</b>.</p> <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Install all files specified by command line parameters in ALL packages acted on.</dd> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i> scripts. Turns this command into a no-op.</dd> 
<dt><i>file</i> ...</dt> 
<dd>Install these info files into the first package acted on. (Or in all packages if <b>-A</b> is specified).</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt; Jeroen Schot &lt;schot@a-eskwadraat.nl&gt;</p>
