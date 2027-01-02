---
title: "pshbak(1)"
name: "pshbak"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pshbak/"
description: "pshbak – format output from pdsh command"
---

<p>pshbak – format output from pdsh command</p>
 <h2>SYNOPSIS</h2>
<pre><code>pshbak [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pshbak</b> formats output from parallel shells such as <b>pdsh</b> and <b>dsh</b>, into a more readable output. It can be used as a drop-in replacement for <b>dshbak</b>.</p>
<p>Output from <b>pdsh</b>, where each line is prefixed by a hostname followed by a colon, is read via stdin, collected per hostname, and printed in a per hostname fashion. With the often used <b>-c</b> option, hosts having identical output are collected and the output is printed only once.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --collect</b></dt> 
<dd>Collect hosts having identical output and make the identical output appear to only once. The collected hostlist representing the nodes is shown in the header before the output.</dd> 
<dt><b>-d, --unified-diff</b></dt> 
<dd>Print only the most frequent output in full. Then print any diverging output as a unified diff relative the most frequent output. This mode of operation implies the <b>--collect</b> option</dd> 
<dt><b>-C, --collect-similar</b></dt> 
<dd>Collect hosts having relatively similar output, and print the identical part of the output only once. The parts of the output which differs among the hosts are replaced with enumerated tags ([DIFF1], [DIFF2], ...). For two outputs to be considered relatively similar, they must contain the same number of lines, and in total, the lines must not be too different. The differences can be printed using either the <b>--format-diff</b> or the <b>--spliced-diff</b> option.</dd> 
<dt><b>--spliced-diff</b></dt> 
<dd>When using <b>--collect-similar</b>, lines containing differences are prefixed by its hostname and printed together with the collected part of the output.</dd> 
<dt><b>--no-collected</b></dt> 
<dd>When using <b>--collect-similar</b>, don't print the collected part. This is intended to be useful together with the <b>--format-diff</b> option.</dd> 
<dt><b>--format-diff</b> <i>FORMAT</i></dt> 
<dd>When using <b>--collect-similar</b>, after to collected part, format and print the differences for each host as specified by <i>FORMAT</i>. <i>FORMAT</i> is expected to be a text string containing zero or more occurrences of $h, $1, $2, $3..., which in the output will be replaced by hostname, DIFF1, DIFF2, DIFF3, etc.</dd> 
<dt><b>-n, --count</b></dt> 
<dd>Show the number of hosts in the header (before the hostlist).</dd> 
<dt><b>-g, --with-garbage</b></dt> 
<dd>Also print any output not conforming to the &quot;host:output&quot; format in a special <i>NON-FORMATTED OUTPUT</i> section before the correctly formatted data. The default mode of operation is to silently ignore non-conforming lines.</dd> 
<dt><b>--color</b> [yes|no]</dt> 
<dd>Control whether ANSI color codes should be used. The default behavior is to enable ANSI color codes when writing to a normal tty, and disable it otherwise.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a brief help message.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Collect information about the running kernel version in a compute cluster having node names n1, n2, ..., n400 using pdsh and pshbak:</dt> 
<dd><b>pdsh</b> -w n[1-400] uname -r | <b>pshbak</b> -c  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Mattias Slabanja &lt;slabanja@chalmers.se&gt;.</p>
<p>The program is published at http://www.nsc.liu.se/~kent/python-hostlist/</p>
 <h2>SEE ALSO</h2>
<p><i>hostlist</i>(1), <i><a href="/docs/linux/man/1-pdsh/">pdsh</a></i>(1), <i><a href="/docs/linux/man/1-dshbak/">dshbak</a></i>(1)</p>

<p>The hostlist expression syntax is used by several programs developed at <b>LLNL</b> (https://computing.llnl.gov/linux/), for example <b>SLURM</b> (https://computing.llnl.gov/linux/slurm/) and <b>Pdsh</b> (http://code.google.com/p/pdsh/).</p>
<p>See the <b>HOSTLIST EXPRESSIONS</b> section of the <b><a href="/docs/linux/man/1-pdsh/">pdsh</a></b>(1) manual page for a short introduction to the hostlist syntax.</p>
