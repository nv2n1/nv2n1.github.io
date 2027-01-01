---
title: "classad_eval(1)"
name: "classad_eval"
section: "1"
letter: "c"
url: "/docs/linux/man/1-classad_eval/"
description: "classad_eval – HTCondor Manual"
---

<p>classad_eval – HTCondor Manual</p>
<p>Evaluate ClassAd expression(s) in the context of the provided ClassAd attributes.</p>

 <h2>SYNOPSIS</h2>
<p>classad_eval [-help]</p><p>classad_eval [options] &lt;ad|expr|assignment&gt; [&lt;ad|expr|assignment&gt; ...]</p><h2>DESCRIPTION</h2>
<p><b>classad_eval</b> tests and/or debugs ClassAd expressions provided via the command line when evaluated in a specific contexts of source and target ClassAds.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display tool usage.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Disable printing of context ClassAds before evaluation results.</dd> 
<dt><b>-debug</b></dt> 
<dd>Enable tool debugging.</dd> 
<dt><b>-[my-]file</b> <i>path</i></dt> 
<dd>A file containing the source ClassAd context. <p><b>Warning:</b></p> </dd>
</dl> <p>This option overrides any previous ClassAd context.</p><dl> 
<dt><b>-target-file</b> <i>path</i></dt> 
<dd>A file containing the target ClassAd context.</dd> 
<dt><b><i>&lt;ad|expr|assignment&gt;</i></b></dt> 
<dd>A ClassAd context modification (inline ad <b>'[ foo = 5; bar = False ]'</b> or assignment <b>'foo = 10'</b>) or expression to be evaluated (<b>'foo * 100'</b>).</dd>
</dl><h2>GENERAL REMARKS</h2>
<p>Options, flags, and arguments may be freely intermixed, and take effect in left to right order.</p>
<p>Attributes specified on the command line, including those specified as part of a complete ad, replace attributes in the context ad, which starts empty. You can't remove attributes from the context ad, but you can set them to <b>undefined</b>.</p>
<p>Use single quotes to denote chunks of ClassAd assignments and expressions to prevent issues between shell quoting and ClassAd quoting.</p>
<p>By default, the full ClassAd context will be printed out before evaluating an expression. This behavior can be disabled by specifying <b>-quiet</b>.</p>
<p>This tool will only digests the first ClassAd in a list of ClassAds provided via a file.</p>
<p><b>Note:</b></p> <p>This tool uses the new ClassAd syntax denoted by semicolon delimited attribute-value pairs contained in square brackets: <b>[ foo = 1; bar = False ]</b>.</p><h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - ClassAd context update failure</p>
<p>255 - Invalid command line option provided</p> <h2>EXAMPLES</h2>
<p>Specifying a single attribute assignment for evaluation:</p> 
<pre>$ classad_eval 'a = 2' 'a * 2'
</pre>
<p>Specifying a single attribute assignment for evaluation without whitespace quoting:</p> 
<pre>$ classad_eval a=2 a*2
</pre>
<p>Specifying multiple attributes for evaluation:</p> 
<pre>$ classad_eval 'a = 2' 'b = 2' 'a + b'
</pre>
<p>Specifying inline ClassAd from evaluation:</p> 
<pre>$ classad_eval '[ a = 2; b = 2 ]' 'a + b'
</pre>
<p>Evaluating a ClassAd expression that requires no context ClassAds:</p> 
<pre>$ classad_eval 'strcat(&quot;foo&quot;, &quot;bar&quot;)'
</pre>
<p>Evaluating an expression multiple times while changing the context:</p> 
<pre>$ classad_eval 'x = y' 'x' 'y = 7' 'x' '[ x = 6; z = &quot;foo&quot;; ]' 'x'
[ x = y ]
undefined
[ y = 7; x = y ]
7
[ z = &quot;foo&quot;; x = 6; y = 7 ]
6
</pre>
<p>Disabling the evaluation context ad echoing part way through evaluations:</p> 
<pre>$ classad_eval 'x = y' 'x' -quiet 'y = 7' 'x' '[ x = 6; z = &quot;foo&quot;; ]' 'x'
[ x = y ]
undefined
7
6
</pre>
<p>Evaluating an expression from a saved job ad:</p> 
<pre>$ condor_q -l:new 1234.5 &gt; job.ad
$ classad_eval -quiet -file job.ad 'JobUniverse'
</pre>
<p>Evaluating an expression from a saved slot ad:</p> 
<pre>$ condor_status slot1@ep.host.name -l:new &gt; slot.ad
$ classad_eval -quiet -file slot.ad 'Rank'
</pre>
<p>Evaluating an expression from a saved job ad and saved slot ad:</p> 
<pre>$ condor_q -l:new 1234.5 &gt; job.ad
$ condor_status slot1@ep.host.name -l:new &gt; slot.ad
$ classad_eval -quiet -my-file job.ad -target-file slot.ad 'MY.requirements' 'TARGET.requirements'
</pre>
<h2>SEE ALSO</h2>
<p>classads</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
