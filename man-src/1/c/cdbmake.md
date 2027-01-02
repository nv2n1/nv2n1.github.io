---
title: "cdbmake(1)"
name: "cdbmake"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbmake/"
description: "cdbmake – create a constant database"
---

<p>cdbmake – create a constant database</p> <h2>SYNOPSIS</h2>
<pre><code>cdbmake cdb cdb.tmp</code></pre><h2>DESCRIPTION</h2>
<p><b>cdbmake</b> reads a series of encoded records from its standard input and writes a constant database to <i>cdb</i>.</p>
<p><b>cdbmake</b> ensures that <i>cdb</i> is updated atomically, so programs reading <i>cdb</i> never have to wait for <b>cdbmake</b> to finish. It does this by first writing the database to <i>cdb.tmp</i> and then moving <i>cdb.tmp</i> on top of <i>cdb</i>. If <i>cdb.tmp</i> already exists, it is destroyed. The directories containing <i>cdb.tmp</i> and <i>cdb</i> must be writable to <b>cdbmake</b>; they must also be on the same filesystem.</p>
<p><b>cdbmake</b> always makes sure that <i>cdb.tmp</i> is safely written to disk before it replaces <i>cdb</i>. If the input is in a bad format or if <b>cdbmake</b> has any trouble writing <i>cdb.tmp</i> to disk, <b>cdbmake</b> complains and leaves <i>cdb</i> alone.</p> <h3>RECORD FORMAT</h3>
<p>Records are indexed by keys. A key is a string. <i>cdb</i> is structured so that another program, starting from a key, can quickly find the relevant record. <b>cdbmake</b> allows several records with the same key, although most readers take only the first record, and <b>cdbmake</b> slows down somewhat if there are many records with the same key.</p>
<p><b>cdbmake</b> and <b>cdbdump</b>(1) preserve the order of records.</p>
<p>A record is encoded for <b>cdbmake</b> as +<i>klen</i>,<i>dlen</i>:<i>key</i>-&gt;<i>data</i> followed by a newline. Here <i>klen</i> is the number of bytes in <i>key</i> and <i>dlen</i> is the number of bytes in <i>data</i>. The end of <i>data</i> is indicated by an extra newline. For example:</p>
<p> <br/> +3,5:one-&gt;Hello <br/> +3,7:two-&gt;Goodbye</p>
<p><i>key</i> and <i>data</i> may contain any characters, including colons, dashes, newlines, and nulls.</p>
<p>Keys and data do not have to fit into memory. A database cannot exceed 4 gigabytes.</p>
<p><i>cdb</i> is portable across machines.</p> <h2>SEE ALSO</h2>
<p>cdbdump(1), cdbget(1), cdbstats(1)</p>
