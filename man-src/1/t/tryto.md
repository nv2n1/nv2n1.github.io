---
title: "tryto(1)"
name: "tryto"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tryto/"
description: "tryto – tries to run a command limited by a timeout or number of tries, can be used to run as svlogd(8) processor."
---

<p>tryto – tries to run a command limited by a timeout or number of tries, can be used to run as svlogd(8) processor.</p> <h2>SYNOPSIS</h2>
<pre><code>tryto [-pPv] [-t sec] [-k ksec] [-n tries] prog</code></pre><h2>DESCRIPTION</h2>
<p><i>prog</i> consist of one or more arguments.</p>
<p><b>tryto</b> runs and watches <i>prog</i>, feeding its standard input to <i>prog</i>'s standard input. If <i>prog</i> exits with a return code other then 0, <b>tryto</b> runs <i>prog</i> again after sleeping one second.</p>
<p>If the number of retries reaches the maximal number of <i>tries</i>, <b>tryto</b> prints an error message and gives up.</p>
<p>If the timeout <i>sec</i> seconds is reached and <i>prog</i> is still running, <b>tryto</b> sends a TERM signal to <i>prog</i>, waits <i>ksec</i> seconds for <i>prog</i> to terminate, then sends a KILL signal if <i>prog</i> still is there, and exits as soon as possible.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t <i>sec</i></b></dt> 
<dd>timeout. Set the timeout to send TERM to <i>prog</i> to <i>sec</i> seconds. Default is 180.</dd> 
<dt><b>-k <i>ksec</i></b></dt> 
<dd>kill timeout. Set the timeout to send KILL to <i>prog</i> to <i>ksec</i> seconds. Default is 5.</dd> 
<dt><b>-n <i>tries</i></b></dt> 
<dd>Set the maximal number of tries to <i>tries</i>. If <i>prog</i> exited with a return code other that 0, <b>tryto</b> tries to rewind standard input to the beginning using <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) before starting <i>prog</i> again. Default is 5.</dd> 
<dt><b>-p</b></dt> 
<dd>processor. Use this option if you run <b>tryto</b> as a <b>svlogd</b>(8) processor (see below).</dd> 
<dt><b>-P</b></dt> 
<dd>process group. Run <i>prog</i> in a new session and process group, and send signals on timeout to <i>prog</i>'s process group instead of its pid.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose messages to standard error.</dd>
</dl> <h2>PROCESSOR</h2>
<p>If <b>tryto</b> sees the <b>-p</b> option, <b>tryto</b> runs as a <b>svlogd</b>(8) or <b>multilog</b>(8) processor, making use of filedescriptors 4 and 5:</p>
<p>Before starting <i>prog</i>, <b>tryto</b> moves the filedescriptor 5 to 2, so all error messages from <b>tryto</b> and <i>prog</i> will be saved in <b>svlogd</b>(8)'s <i>state</i> to be processed on the next run of <b>tryto</b> <b>-p</b>.</p>
<p>After starting <i>prog</i>, <b>tryto</b> first feeds all data it reads from filedescriptor 4 into <i>prog</i>'s standard input, then all data from filedescriptor 0.</p>
<p>If <i>prog</i> fails by timeout <i>sec</i> seconds or maximal number of <i>tries</i>, <b>tryto</b> prints all data from standard input to standard output, an error message to standard error, and exits with 0.</p> <h2>EXIT CODES</h2>
<p>If <b>tryto</b> itself fails, it returns 111.</p>
<p>If <b>tryto</b> runs as a <b>svlogd</b>(8) processor, <b>tryto</b> returns 0 in all other cases.</p>
<p>If <i>prog</i> was run successfully, <b>tryto</b> returns 0.</p>
<p>If <i>prog</i> failed by timeout, <b>tryto</b> returns 100.</p>
<p>If <i>prog</i> failed by maximal number of <i>tries</i>, <b>tryto</b> returns the last return code from <i>prog</i>.</p> <h2>SEE ALSO</h2>
<p>socklog(8), uncat(1), svlogd(8), multilog(8), <a href="/docs/linux/man/2-lseek/">lseek</a>(2)</p>
<p> <br/> https://smarden.org/socklog/ <br/> https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
