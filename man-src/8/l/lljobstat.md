---
title: "lljobstat(8)"
name: "lljobstat"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lljobstat/"
description: "lljobstat – display top jobs and statistics"
---

<p>lljobstat – display top jobs and statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llobdstat</code></td> <td>[<b>-c|--count</b> <i>COUNT</i>] [<b>-i|--interval</b> <i>INTERVAL</i>] [<b>-n|--repeats</b> <i>REPEATS</i>] [<b>-m|--mdt</b>] [<b>-o|--ost</b>] [<b>--param</b> <i>PARAM</i>] [<b>--fullname</b>] [<b>--no-fullname</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lljobstat</b> reads and parses the job_stats files on local node, sums up the operations of each job, and displays the top jobs. Repeat for some times or forever with given interval.</p>
<p>Type Ctrl-C to stop printing.</p> <h3>Abbreviations</h3>
<p><b>lljobstat</b> displays abbreviations of operation names as listed below:</p>

<pre>ops: total number of operations
cl: close,      cr: create,     dt: destroy,    fa: fallocate, ga: getattr
gi: get_info,   gx: getxattr,   ln: link,       mi: migrate,   mk: mkdir
mn: mknod,      mv: rename,     op: open,       pa: prealloc,  pu: punch
qc: quotactl,   rd: read,       rm: rmdir,      sa: setattr,   si: set_info
st: statfs,     sx: setxattr,   sy: sync,       ul: unlink,    wr: write</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--count</b> <i>COUNT</i></dt> 
<dd>how many top jobs are listed. Default 5.</dd> 
<dt><b>-i</b>, <b>--interval</b> <i>INTERVAL</i></dt> 
<dd>interval in seconds before list top jobs again. Default 10.</dd> 
<dt><b>-n</b>, <b>--repeats</b> <i>REPEATS</i></dt> 
<dd>how many times to repeat. Default unlimited.</dd> 
<dt><b>-m</b>, <b>--mdt</b></dt> 
<dd>get data from only job_stats of MDTs.</dd> 
<dt><b>-o</b>, <b>--ost</b></dt> 
<dd>get data from only job_stats of OSTs.</dd> 
<dt><b>--param</b><i> PARAM</i></dt> 
<dd>get data from only PARAM path. For example, &quot;*.lustre-*.job_stat&quot;.</dd> 
<dt><b>--fullname</b></dt> 
<dd>show full name of operations. Default no.</dd> 
<dt><b>--no-fullname</b></dt> 
<dd>show abbreviated name of operations.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lljobstat -n 1 -c 3</b>
---
timestamp: 1665623345
top_jobs:
- rm.0:            {ops: 99, cl: 32, ul: 16, rm: 16, ga: 19, st: 16}
- touch.500:       {ops: 48, op: 8, cl: 8, mn: 8, ga: 8, sa: 16}
- dd.0:            {ops: 38, op: 4, cl: 4, mn: 1, ga: 1, sa: 3, gx: 3, wr: 19, pu: 3}
...
</pre> <h2>AVAILABILITY</h2>
<p><b>lljobstat</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>llobdstat</b>(8)</p>
