---
title: "impwagent(1)"
name: "impwagent"
section: "1"
letter: "i"
url: "/docs/linux/man/1-impwagent/"
description: "impwagent – hold passwords for IM"
---

<p>impwagent – hold passwords for IM</p> <h2>SYNOPSIS</h2>
<pre><code>impwagent [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>impwagent</i> command holds passwords to reuse on later sessions for IM.</p>
<p>If you wish to use the feature supplied by impwagent, put</p>

<pre>    UsePwAgent=yes
</pre>
<p>in your Config file, and start impwagent manually before using im* commands which require passwords.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>start</i></dt> 
<dd>Start impwagent. This is the default behavior.</dd> 
<dt><i>stop</i>, <i>quit</i></dt> 
<dd>Terminate impwagent.</dd> 
<dt><i>clear</i></dt> 
<dd>Clear passwords held by impwagent.</dd> 
<dt><i>help, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
