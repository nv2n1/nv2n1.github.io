---
title: "pg_walsummary(1)"
name: "pg_walsummary"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_walsummary/"
description: "pg_walsummary – print contents of WAL summary files"
---

<p>pg_walsummary – print contents of WAL summary files</p> <h2>SYNOPSIS</h2>
<pre><code>pg_walsummary [option...] [file...]</code></pre><h2>DESCRIPTION</h2>
<p>pg_walsummary is used to print the contents of WAL summary files. These binary files are found in the pg_wal/summaries subdirectory of the data directory, and can be converted to text using this tool. This is not ordinarily necessary, since WAL summary files primarily exist to support incremental backup, but it may be useful for debugging purposes.</p>
<p>A WAL summary file is indexed by tablespace OID, relation OID, and relation fork. For each relation fork, it stores the list of blocks that were modified by WAL within the range summarized in the file. It can also store a &quot;limit block,&quot; which is 0 if the relation fork was created or truncated within the relevant WAL range, and otherwise the shortest length to which the relation fork was truncated. If the relation fork was not created, deleted, or truncated within the relevant WAL range, the limit block is undefined or infinite and will not be printed by this tool.</p> <h2>OPTIONS</h2>
<p><b>-i</b> <br/> <b>--individual</b></p>
<p>By default, pg_walsummary prints one line of output for each range of one or more consecutive modified blocks. This can make the output a lot briefer, since a relation where all blocks from 0 through 999 were modified will produce only one line of output rather than 1000 separate lines. This option requests a separate line of output for every modified block.</p>
<p><b>-q</b> <br/> <b>--quiet</b></p>
<p>Do not print any output, except for errors. This can be useful when you want to know whether a WAL summary file can be successfully parsed but don't care about the contents.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Display version information, then exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Shows help about pg_walsummary command line arguments, and exits.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>PG_COLOR</b> specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pg_basebackup/">pg_basebackup</a></b>(1), <b><a href="/docs/linux/man/1-pg_combinebackup/">pg_combinebackup</a></b>(1)</p>
