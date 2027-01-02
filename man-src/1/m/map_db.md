---
title: "map_db(1)"
name: "map_db"
section: "1"
letter: "m"
url: "/docs/linux/man/1-map_db/"
description: "map_db – read a FASTA (0), GENBANK flat file (1) PIR/VMS (5) or GCG binary (6) sequence database and produce the offsets necessary for efficient memory mapping."
---

<p><b>map_db</b> - read a FASTA (0), GENBANK flat file (1) PIR/VMS (5) or GCG binary (6) sequence database and produce the offsets necessary for efficient memory mapping.</p> <h2>SYNOPSIS</h2>
<pre><code>map_db [-n] filename | "filename libtype"</code></pre><h2>DESCRIPTION</h2>
<p><b>map_db</b> <i>filename</i> reads the sequence database in <i>filename</i> and produce a new file <i>filename.xin</i> with the offset information necessary for efficient memory mapping.</p>
<p>The programs in fasta version 32t08 can use memory mapped i/o to load sequence database files and read them efficiently. Memory mapping is used only if a &quot;<i>.xin</i>&quot; file is available. The &quot;<i>.xin</i>&quot; file is created by <b>map_db</b>.</p>
<p>In addition to <b>map_db</b>, <b>list_db</b> is available to display the database size, etc, and set of offsets calculated by <b>map_db</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Read file as DNA database.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Bill Pearson <br/> wrp@virginia.EDU</p>
