---
title: "pmie_dump_stats(1)"
name: "pmie_dump_stats"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmie_dump_stats/"
description: "pmie_dump_stats – dump the contents of pmie stats files"
---

<p><b>pmie_dump_stats</b> - dump the contents of pmie stats files</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmie_dump_stats file [...]</code></pre><h2>DESCRIPTION</h2>
<p>Each <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) process maintains a file of state and statistics in binary files in the <b>$PCP_TMP_DIR/pmie</b> directory, named with the process' PID.</p>
<p>These files are used by the <b>pmcd</b> PMDA to instantiate the <b>pmcd.pmie</b> performance metrics.</p>
<p><b>pmie_dump_stats</b> is a stand alone utility that dumps the contents of these files in a terse, but script-friendly format. It is designed for use in the <b>pmiectl</b>(1) script.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and <b>pmiectl</b>(1).</p>
