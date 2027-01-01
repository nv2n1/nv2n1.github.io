---
title: "astdb2bdb(8)"
name: "astdb2bdb"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astdb2bdb/"
description: "astdb2bdb – convert astdb back to Berkeley DB 1.86"
---

<p>astdb2bdb – convert astdb back to Berkeley DB 1.86</p> <h2>SYNOPSIS</h2>
<pre><code>cd astvarlibdir &amp;&amp; astdb2bdb path/to/astdb.sqlite3</code></pre><h2>DESCRIPTION</h2>
<p>Up until version version 11, Asterisk used an old version of the Berkeley DB 1.86 (bdb) to store its internal persistent database. In version 11 it switched to using a SQLIte 3 database. This program is used to convert the newly-formatted SQLite 3 astdb back to bdb.</p>
<p>You may need it in case of reverting an upgrade or other similar scenarios.</p>
 <h2>OPTIONS</h2>
<p>There is a single (and required) parameter: the path the the sqlite file. The output file will be a file called <b>astdb</b> in the current working directory.</p>
 <h2>EXAMPLES</h2>
<p>In case you want to revert an upgrade to Asterisk 11, you can do the following (while Asterisk is not running):</p>
<p> <br/> cd /var/lib/asterisk &amp;&amp; astdb2bdb astdb.sqlite3 &amp;&amp; rm astdb.sqlite3</p>
<p>This will convert the newly-formatted astdb back to the old format, and delete it (to avoid obsolete data copies).</p>
 <h2>NOTES</h2>
<p>Berkeley DB 1.86 is obsolete. It is incompatible with newer versions (4.x and newer) that you may see around. Chances are you don't have the tools to use it independently of Asterisk.</p>
 <h2>SEE ALSO</h2>
<p><b>astdb2sqlite3(8),</b> <b><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>astdb2bdb was written by Terry Wilson &lt;twilson@digium.com&gt;.</p>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt;.</p>
