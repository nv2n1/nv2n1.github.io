---
title: "timblclient(1)"
name: "timblclient"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timblclient/"
description: "timblclient – a simple client to access the Tilburg Memory Based Learner Server"
---

<p>timblclient – a simple client to access the Tilburg Memory Based Learner Server</p> <h2>SYNOPSIS</h2>
<pre><code>timblclient -h host -p port [-i inputfile] [-i outputfile] [--batch] [-b basename]</code></pre><h2>DESCRIPTION</h2>
<p>timblclient connects to a TimblServer on 'host':'port' and sends it the normal instructions. (see <b>timblserver</b> )</p>
 <h2>OPTIONS</h2>
<p>The <b>timblclient</b> options are</p>
<dl> 
<dt><b>-i</b> inputfile</dt> 

</dl>
<p>a series of timblserver commands.</p><p>When BATCH is specified, inputfile is supposed to be a 'normal' <b>Timbl</b> testfile. Every line is send to the timblserver as a 'classify' command. Default is stdin.</p> <p><b>-o</b> outputfile</p>
<p>Where to put the results. Default is stdout.</p>
<p><b>--batch</b></p>
<p>When <b>--batch</b> is specified, the input from 'inputfile' is not interpreted as timblserver commands, but as instances that will be send 'as is' prepended by a classify instruction.</p>
<p><b>-h</b> host</p>
<p>connect to the server on 'host'</p>
<p><b>-p</b> port</p>
<p>connect to 'port' on 'host'</p>
<p><b>-b</b> basename</p>
<p>set the base in TimblServer to 'base'</p>
 <h2>BUGS</h2>
<p>This is just a simple testprogram, and rather clumsy.</p>
 <h2>AUTHORS</h2>
<p>Ko van der Sloot timbl@uvt.nl</p>
 <h2>SEE ALSO</h2>
<p><b>timbl</b>(1) <b>timblserver</b>(1)</p>
