---
title: "damapper(1)"
name: "damapper"
section: "1"
letter: "d"
url: "/docs/linux/man/1-damapper/"
description: "damapper – long read to reference genome mapping tool"
---

<p>damapper – long read to reference genome mapping tool</p> <h2>DESCRIPTION</h2>
<p>Recognised as the Damapper Library, this is a long read to reference genome mapping command line tool.	</p> <h2>SYNOPSIS</h2>
<p>damapper [-vpzCN] [-k&lt;int(20)&gt;] [-t&lt;int&gt;] [-M&lt;int&gt;] [-T&lt;int(4)&gt;] [-P&lt;dir(/tmp)&gt;] [-e&lt;double(.85)] [-s&lt;int(100)&gt;] [-n&lt;double(1.00)&gt;] [-m&lt;track&gt;]+ &lt;reference:dam&gt; &lt;reads:db&gt; ...</p><p>-k: k-mer size (must be &lt;= 32).</p><p>-t: Ignore k-mers that occur &gt;= -t times in a block.</p><p>-M: Use only -M GB of memory by ignoring most frequent k-mers.</p><p>-e: Look for alignments with -e percent similarity.</p><p>-s: Use -s as the trace point spacing for encoding alignments.</p><p>-n: Output all matches within this % of the best</p><p>-T: Use -T threads.</p><p>-P: Do sorts and merges in directory -P.</p><p>-m: Soft mask the blocks with the specified mask.</p><p>-v: Verbose mode, output statistics as proceed.</p><pre><code>-z: sort .las by A,B-read pairs (overlap piles)</code></pre><dl> 
 
<dd>off =&gt; sort .las by A-read,A-position pairs (default for mapping)</dd>
</dl><p>-p: Output repeat profile track</p><p>-C: Output reference vs reads .las.</p><p>-N: Do not output reads vs reference .las.</p>
