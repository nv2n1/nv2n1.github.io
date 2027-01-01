---
title: "astdb2sqlite3(8)"
name: "astdb2sqlite3"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astdb2sqlite3/"
description: "astdb2sqlite3 – convert astdb to SQLite 3"
---

<p>astdb2sqlite3 – convert astdb to SQLite 3</p> <h2>SYNOPSIS</h2>
<pre><code>astdb2sqlite3 path/to/astdb</code></pre><h2>DESCRIPTION</h2>
<p>Up until version version 11, Asterisk used an old version of the Berkeley DB 1.86 (bdb) to store its internal persistent database. In version 11 it switched to using a SQLite 3 database. This program is used to convert an existing bdb astdb file to astdb.sqlite3.</p>
<p>Normally the conversion is done by Asterisk itself which will run this program. But you may need to run it on your own.</p>
 <h2>OPTIONS</h2>
<p>There is a single (and required) parameter: the path the the bdb file. The output file name will be the same as the input, with <b>.sqlite3</b> appended.</p>
 <h2>EXAMPLES</h2>
<p>Asterisk will typically run the following to upgrade the database:</p>
<p> <br/> astdb2sqlite3 /var/lib/asterisk/astdb</p>
<p>which will create <b>/var/lib/asterisk/astdb.sqlite3</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>astdb2bdb(8),</b> <b><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>astdb2sqlite3 was written by Terry Wilson &lt;twilson@digium.com&gt;.</p>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt;.</p>
