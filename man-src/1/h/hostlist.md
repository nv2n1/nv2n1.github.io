---
title: "hostlist(1)"
name: "hostlist"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hostlist/"
description: "hostlist – handle hostlist expressions"
---

<p>hostlist – handle hostlist expressions</p> <h2>SYNOPSIS</h2>
<pre><code>hostlist [OPTION]... [HOSTLIST]...</code></pre><h2>DESCRIPTION</h2>
<p>Perform a set operation (union, intersection, difference or symmetric difference) on the given hostlists. Output the result as a hostlist, a count of hostnames or an expanded list of hostnames.</p>
<p>If &quot;-&quot; is used instead of a hostlist argument, an arbitrary number of hostlists are read from stdin. The union of them is used as if it had been present on the command line as a single hostlist argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --union</b></dt> 
<dd>Compute the union of the hostlists. A hostname is present in the output if it is included in at least one of the hostlists. This is the default operation.</dd> 
<dt><b>-i, --intersection</b></dt> 
<dd>Compute the intersection of the hostlists. A hostname is present in the output if it is included in all the hostlists.</dd> 
<dt><b>-d, --difference</b></dt> 
<dd>Compute the difference of the hostlists. A hostname is present in the output if it is included in the first hostlist but not any of the following.</dd> 
<dt><b>-x, --symmetric-difference</b></dt> 
<dd>Compute the symmetric difference of the hostlists. A hostname is present in the output if it is included in an odd number of the hostlists.</dd> 
<dt><b>-o </b><i>OFFSET</i><b>, --offset=</b><i>OFFSET</i></dt> 
<dd>Filter the result to skip <i>OFFSET</i> hosts from the beginning. If <i>OFFSET</i> is not less than the number of hosts in the result, the result will become empty. If <i>OFFSET</i> is negative, keep <i>-OFFSET</i> hosts from the end of the result. The default is to skip nothing.</dd> 
<dt><b>-l </b><i>LIMIT</i><b>, --limit=</b><i>LIMIT</i></dt> 
<dd>Filter the result to limit it to the first <i>LIMIT</i> hosts. If <i>LIMIT</i> is not less than the number of hosts in the result, this option does nothing. This filter is applied after the <b>--offset</b> filter (see above). The default is to have no limit.</dd> 
<dt><b>-c, --collapse</b></dt> 
<dd>Output the result as a hostlist expression. This is the default. See the <b>--chop</b> option for splitting into multiple hostlists of a certain size.</dd> 
<dt><b>-n, --count</b></dt> 
<dd>Output the number of hostnames in the result.</dd> 
<dt><b>-e, --expand</b></dt> 
<dd>Output the result as an expanded list of hostnames.</dd> 
<dt><b>-w</b></dt> 
<dd>Output the result as an expanded list of hostnames. This option is deprecated. Use -e or --expand instead.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Output nothing. This option is useful together with <b>--non-empty</b>.</dd> 
<dt><b>-0, --non-empty</b></dt> 
<dd>Return success if the resulting hostlist is non-empty and failure if it is empty.</dd> 
<dt><b>-s </b><i>SEPARATOR</i><b>, --separator=</b><i>SEPARATOR</i></dt> 
<dd>Use <i>SEPARATOR</i> as the separator between the hostnames in the expanded list (and between (chopped) hostlists in collapsed mode). The default is a newline.</dd> 
<dt><b>-p </b><i>PREPEND</i><b>, --prepend=</b><i>PREPEND</i></dt> 
<dd>Output <i>PREPEND</i> before each hostname in the expanded list (and before each hostlist in collapsed mode). The default is to prepend nothing.</dd> 
<dt><b>-a </b><i>APPEND</i><b>, --append=</b><i>APPEND</i></dt> 
<dd>Output <i>APPEND</i> after each hostname in the expanded list (and after each hostlist in collapsed mode). The default is to append nothing.</dd> 
<dt><b>-S </b><i>FROM,TO</i><b>, --substitute=</b><i>FROM,TO</i></dt> 
<dd>Apply a regular expression substitution to each hostname, replacing all <i>FROM</i> with <i>TO</i>. The default is to do no substitution.</dd> 
<dt><b>--append-slurm-tasks=</b><i>SLURM_TASKS_PER_NODE</i></dt> 
<dd>Append the number of tasks parsed from the <i>SLURM_TASKS_PER_NODE</i> string. You need to use <b>-e/--expand</b> and you probably need to specify <b>-a/--append</b> and <b>-s/--separator</b> too. NOTE: The hostlist is always sorted internally by this program. The task counts from <i>SLURM_TASKS_PER_NODE</i> is then applied to each hostname in the sorted list.</dd> 
<dt><b>--repeat-slurm-tasks=</b><i>SLURM_TASKS_PER_NODE</i></dt> 
<dd>Repeat each hostname so it is listed multiple times as specified by the <i>SLURM_TASKS_PER_NODE</i> string. You need to use <b>-e/--expand.</b> NOTE: The hostlist is always sorted internally by this program. The task counts from <i>SLURM_TASKS_PER_NODE</i> is then applied to each hostname in the sorted list.</dd> 
<dt><b>--chop=</b><i>CHUNKSIZE</i></dt> 
<dd>When outputting as collapsed hostlist (the default mode <b>--collapse</b>) split into hostlists of size <i>CHUNKSIZE</i> and output each hostlist separately. The last hostlist may be smaller than the rest.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of the utility and the underlying Python library.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Output the union of n[10-19] and n[15-24] (which is n[10-24]):</dt> 
<dd><b>hostlist</b> n[10-19] n[15-24]</dd> 
<dt>Output the result of removing n15 and n[17-18] from n[1-20] (which is n[1-14,16,19-20]):</dt> 
<dd><b>hostlist</b> -d n[1-20] n15 n[17-18]</dd> 
<dt>Output the result as an expanded list of hostnames (one hostname per line):</dt> 
<dd><b>hostlist</b> -d -e n[1-20] n15 n[17-18]</dd> 
<dt>Output the result as an expanded list of hostnames separated by commas:</dt> 
<dd><b>hostlist</b> -d -e -s, n[1-20] n15 n[17-18]</dd> 
<dt>Output the result as an expanded list of hostnames (followed by space and the digit &quot;8&quot;) separated by spaces:</dt> 
<dd><b>hostlist</b> -d -e -s &quot; &quot; -a &quot; 8&quot; n[1-20] n15 n[17-18]</dd> 
<dt>Expand a hostlist, replacing &quot;n&quot; with &quot;ni&quot;:</dt> 
<dd><b>hostlist</b> -e -S n,ni n[1-20]</dd> 
<dt>Print INCLUDED as n11 is in n[10-20]:</dt> 
<dd>if <b>hostlist</b> -q0 -i n11 n[10-20]; then echo INCLUDED; else echo NOT INCLUDED; fi</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Kent Engström &lt;kent@nsc.liu.se&gt;.</p>
<p>The program is published at http://www.nsc.liu.se/~kent/python-hostlist/</p> <h2>NOTES</h2>
<p>The square brackets used in the hostlist expression syntax are also used in shell glob patterns. This may cause unwanted surprises if you have files in your current directory named after hosts present in the hostlist. Always quote the hostlist expression to avoid this problem:</p>
<p> <br/> % hostlist n[1-10] <br/> n[1-10] <br/> % touch n1 <br/> % hostlist n[1-10] <br/> n1 <br/> % echo n[1-10] <br/> n1 <br/> % hostlist &quot;n[1-10]&quot; <br/> n[1-10]</p>
 <h2>SEE ALSO</h2>
<p>The hostlist expression syntax is used by several programs developed at <b>LLNL</b> (https://computing.llnl.gov/linux/), for example <b>SLURM</b> (https://computing.llnl.gov/linux/slurm/) and <b>Pdsh</b> (https://computing.llnl.gov/linux/pdsh.html).</p>
<p>See the <b>HOSTLIST EXPRESSIONS</b> section of the <b><a href="/docs/linux/man/1-pdsh/">pdsh</a></b>(1) manual page for a short introduction to the hostlist syntax.</p>
