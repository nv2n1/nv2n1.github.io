---
title: "cd-hit-2d-para(1)"
name: "cd-hit-2d-para"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-hit-2d-para/"
description: "cd-hit-2d-para.pl – divide a big clustering job into pieces to run cd-hit-2d or cd-hit-est-2d jobs"
---

<p>cd-hit-2d-para.pl – divide a big clustering job into pieces to run cd-hit-2d or cd-hit-est-2d jobs</p> <h2>SYNOPSIS</h2>
<pre><code>cd-hit-2d-para.pl options</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>This script divide a big clustering job into pieces and submit jobs to remote computers over a network to make it parallel. After all the jobs finished, the script merge the clustering results as if you just run a single cd-hit-2d or cd-hit-est-2d.</dd> 
 
<dd>You can also use it to divide big jobs on a single computer if your computer does not have enough RAM (with <b>-L</b> option).</dd>
</dl> <h3>Requirements:</h3>
<dl> 
 
<dd>1 When run this script over a network, the directory where you</dd> 
 
<dd>run the scripts and the input files must be available on all the remote hosts with identical path.</dd> 
 
<dd>2 If you choose &quot;ssh&quot; to submit jobs, you have to have</dd> 
 
<dd>passwordless ssh to any remote host, see ssh manual to know how to set up passwordless ssh.</dd> 
 
<dd>3 I suggest to use queuing system instead of ssh,</dd> 
 
<dd>I currently support PBS and SGE</dd> 
 
<dd>4 cd-hit-2d cd-hit-est-2d cd-hit-div cd-hit-div.pl must be</dd> 
 
<dd>in same directory where this script is in.</dd>
</dl>
<p>Options</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>input filename for 1st db in fasta format, required</dd>
</dl>
<p><b>-i2</b> input filename for 2nd db in fasta format, required</p>
<dl> 
<dt><b>-o</b></dt> 
<dd>output filename, required</dd> 
<dt><b>--P</b></dt> 
<dd>program, &quot;cd-hit-2d&quot; or &quot;cd-hit-est-2d&quot;, default &quot;cd-hit-2d&quot;</dd> 
<dt><b>--B</b></dt> 
<dd>filename of list of hosts, requred unless <b>-Q</b> or <b>-L</b> option is supplied</dd> 
<dt><b>--L</b></dt> 
<dd>number of cpus on local computer, default 0 when you are not running it over a cluster, you can use this option to divide a big clustering jobs into small pieces, I suggest you just use &quot;--L 1&quot; unless you have enough RAM for each cpu</dd> 
<dt><b>--S</b></dt> 
<dd>Number of segments to split 1st db into, default 2</dd>
</dl>
<p><b>--S2</b> Number of segments to split 2nd db into, default 8</p>
<dl> 
<dt><b>--Q</b></dt> 
<dd>number of jobs to submit to queue queuing system, default 0 by default, the program use ssh mode to submit remote jobs</dd> 
<dt><b>--T</b></dt> 
<dd>type of queuing system, &quot;PBS&quot;, &quot;SGE&quot; are supported, default PBS</dd> 
<dt><b>--R</b></dt> 
<dd>restart file, used after a crash of run</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd>
</dl>
<p>More cd-hit-2d/cd-hit-est-2d options can be speicified in command line</p>
<dl> 
 
<dd>Questions, bugs, contact Weizhong Li at liwz@sdsc.edu</dd>
</dl>
