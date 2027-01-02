---
title: "osdctl(1)"
name: "osdctl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osdctl/"
description: "osdctl – Controls osdsh via the command line"
---

<p>osdctl – Controls osdsh via the command line</p> <h2>SYNOPSIS</h2>
<pre><code>osdctl &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>osdctl</b> is the command line tool to control a running osdsh(1)</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help</dd> 
<dt><b>-s string</b></dt> 
<dd>displays a string</dd> 
<dt><b>-b name,val</b></dt> 
<dd>displays a bar up to val, named &quot;name&quot;</dd> 
<dt><b>-l name,val</b></dt> 
<dd>displays a slider at val, named &quot;name&quot;</dd> 
<dt><b>-t int</b></dt> 
<dd>display the clock for int seconds</dd> 
<dt><b>-c &lt;0|1&gt;</b></dt> 
<dd>(de)activate the osd clock</dd> 
<dt><b>-m &lt;0|1&gt;</b></dt> 
<dd>(de)activate the mixer display</dd> 
<dt><b>-p &lt;0|1&gt;</b></dt> 
<dd>(de)activate the ppp watch feature</dd> 
<dt><b>-a &lt;0|1|2&gt;</b></dt> 
<dd>(de)activate the apm watch feature <br/> 1 for not to show percent bar, 2 to show it</dd> 
<dt><b>-d interface</b></dt> 
<dd>set the ppp interface <small>(Default: ppp0)</small></dd> 
<dt><b>-A int</b></dt> 
<dd>show battery status for int seconds</dd> 
<dt><b>-e &quot;comm args&quot;</b></dt> 
<dd>tell osdsh to do &quot;comm&quot; with &quot;args&quot;</dd> 
<dt><b>-S scriptfile</b></dt> 
<dd>execute commands form scriptfile</dd> 
<dt><b>-x</b></dt> 
<dd>tell osdsh to quit   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>osdsh</b>(1), <b>osdshconfig</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joachim Breitner &lt;nomeata@debian.org&gt;, for the Debian project (but may be used by others).</p>
