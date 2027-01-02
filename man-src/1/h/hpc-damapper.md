---
title: "HPC.damapper(1)"
name: "hpc-damapper"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpc-damapper/"
description: "HPC.damapper: – long read to reference genome mapping tool"
---

<p>HPC.damapper: – long read to reference genome mapping tool</p> <h2>DESCRIPTION</h2>
<p>Recognised as the Damapper Library, this is a long read to reference genome mapping tool.</p>
<p>Compared to damapper, this writes a UNIX shell script to the standard output that maps <br/> every read in blocks &lt;first&gt; to &lt;last&gt; of database &lt;reads&gt; to a reference sequence &lt;ref&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>HPC.damapper [-vpzCN] [-k&lt;int(20)&gt;] [-t&lt;int&gt;] [-M&lt;int&gt;] [-e&lt;double(.85)] [-s&lt;int(100)]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>[-n&lt;double(1.)] [-m&lt;track&gt;]+ [-B&lt;int( 4)&gt;] [-T&lt;int(4)&gt;] [-f&lt;name&gt;]</dt> 
<dd>&lt;ref:db|dam&gt; &lt;reads:db|dam&gt; [&lt;first:int&gt;[-&lt;last:int&gt;]]</dd>
<dd>Passed through to damapper.</dd></dl>
<p><b>-k</b>: k-mer size (must be &lt;= 32).</p>
<p><b>-t</b>: Ignore k-mers that occur &gt;= <b>-t</b> times in a block.</p>
<p><b>-M</b>: Use only <b>-M</b> GB of memory by ignoring most frequent k-mers.</p>
<p><b>-e</b>: Look for alignments with <b>-e</b> percent similarity.</p>
<p><b>-s</b>: Use <b>-s</b> as the trace point spacing for encoding alignments.</p>
<p><b>-n</b>: Output all matches within this % of the best</p>
<p><b>-T</b>: Use <b>-T</b> threads.</p>
<p><b>-P</b>: Do sorts and merges in directory <b>-P</b>.</p>
<p><b>-m</b>: Soft mask the blocks with the specified mask.</p>
<p><b>-b</b>: For AT/GC biased data, compensate k-mer counts (deprecated).</p>
<p><b>-z</b>: sort .las by A,B-read pairs (overlap piles)</p>
<dl> 
 
<dd>off =&gt; sort .las by A-read,A-position pairs (default for mapping)</dd>
</dl>
<p><b>-p</b>: Output repeat profile track</p>
<p><b>-C</b>: Output reference vs reads .las.</p>
<p><b>-N</b>: Do not output reads vs reference .las.</p>
<dl> 
 
<dd>Script control.</dd>
</dl>
<p><b>-v</b>: Verbose mode, output statistics as proceed.</p>
<p><b>-B</b>: # of block compares per daligner job</p>
<p><b>-f</b>: Place script bundles in separate files with prefix &lt;name&gt;</p>
