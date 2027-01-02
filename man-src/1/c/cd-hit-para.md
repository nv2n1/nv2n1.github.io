---
title: "cd-hit-para(1)"
name: "cd-hit-para"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-hit-para/"
description: "cd-hit-para.pl – divide a big clustering job into pieces to run cd-hit or cd-hit-est jobs"
---

<p>cd-hit-para.pl – divide a big clustering job into pieces to run cd-hit or cd-hit-est jobs</p> <h2>SYNOPSIS</h2>
<pre><code>cd-hit-para.pl options</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>This script divide a big clustering job into pieces and submit jobs to remote computers over a network to make it parallel. After all the jobs finished, the script merge the clustering results as if you just run a single cd-hit or cd-hit-est.</dd> 
 
<dd>You can also use it to divide big jobs on a single computer if your computer does not have enough RAM (with <b>-L</b> option).</dd>
</dl> <h3>Requirements:</h3>
<dl> 
 
<dd>1 When run this script over a network, the directory where you</dd> 
 
<dd>run the scripts and the input files must be available on all the remote hosts with identical path.</dd> 
 
<dd>2 If you choose &quot;ssh&quot; to submit jobs, you have to have</dd> 
 
<dd>passwordless ssh to any remote host, see ssh manual to know how to set up passwordless ssh.</dd> 
 
<dd>3 I suggest to use queuing system instead of ssh,</dd> 
 
<dd>I currently support PBS and SGE</dd> 
 
<dd>4 cd-hit cd-hit-2d cd-hit-est cd-hit-est-2d</dd> 
 
<dd>cd-hit-div cd-hit-div.pl must be in same directory where this script is in.</dd>
</dl>
<p>Options</p>
<p><b>-i</b> input filename in fasta format, required</p>
<p><b>-o</b> output filename, required</p>
<p><b>--P</b> program, &quot;cd-hit&quot; or &quot;cd-hit-est&quot;, default &quot;cd-hit&quot;</p>
<p><b>--B</b> filename of list of hosts,</p>
<dl> 
 
<dd>requred unless <b>-Q</b> or <b>-L</b> option is supplied</dd>
</dl>
<p><b>--L</b> number of cpus on local computer, default 0</p>
<dl> 
 
<dd>when you are not running it over a cluster, you can use this option to divide a big clustering jobs into small pieces, I suggest you just use &quot;--L 1&quot; unless you have enough RAM for each cpu</dd>
</dl>
<p><b>--S</b> Number of segments to split input DB into, default 64</p>
<p><b>--Q</b> number of jobs to submit to queue queuing system, default 0</p>
<dl> 
 
<dd>by default, the program use ssh mode to submit remote jobs</dd>
</dl>
<p><b>--T</b> type of queuing system, &quot;PBS&quot;, &quot;SGE&quot; are supported, default PBS</p>
<p><b>--R</b> restart file, used after a crash of run</p>
<p><b>-h</b> print this help</p>
<p>More cd-hit/cd-hit-est options can be speicified in command line</p>
<dl> 
 
<dd>Questions, bugs, contact Weizhong Li at liwz@sdsc.edu</dd>
</dl>
