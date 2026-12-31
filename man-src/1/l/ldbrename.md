---

title: "ldbrename(1)"
name: "ldbrename"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbrename/"
description: "ldbrename – Edit LDB databases using your favorite editor"
---

<p>ldbrename – Edit LDB databases using your favorite editor</p> <h2>SYNOPSIS</h2>
<pre><code>ldbrename [-h] [-o options] {olddn} {newdn}</code></pre><h2>DESCRIPTION</h2>
<p>ldbrename is a utility that allows you to rename trees in an LDB database based by DN. This utility takes two arguments: the original DN name of the top element and the DN to change it to.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Show list of available options.</p>
<p>-H &lt;ldb-url&gt;</p>
<p>LDB URL to connect to. See <a href="/docs/linux/man/3-ldb/">ldb</a>(3) for details.</p>
<p>-o options</p>
<p>Extra ldb options, such as modules.</p> <h2>ENVIRONMENT</h2>
<p>LDB_URL</p>
<p>LDB URL to connect to (can be overridden by using the -H command-line option.)</p> <h2>VERSION</h2>
<p>This man page is correct for version 1.1 of LDB.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ldb/">ldb</a>(3), ldbmodify, ldbdel, <a href="/docs/linux/man/5-ldif/">ldif</a>(5)</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
