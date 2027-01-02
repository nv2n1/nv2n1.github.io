---
title: "stenvironment(1)"
name: "stenvironment"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stenvironment/"
description: "stenvironment – create StepTalk environment process"
---

<p>stenvironment – create StepTalk environment process</p> <h2>SYNOPSIS</h2>
<pre><code>stenvironment [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>stenvironment</b> creates a new StepTalk environment process. The Distributed Objects server is created with name ‘STEnvironment:<i>name</i>’. If no <i>name</i> is given, then ‘UnnamedNN’ will be created. The <i>observer</i> name is a distributed notification observer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>print this message</dd> 
<dt><b>-name</b> <i>name</i></dt> 
<dd>set name of environment</dd> 
<dt><b>-type</b> <i>env</i></dt> 
<dd>use scripting environment description with name <i>env</i></dd> 
<dt><b>-observer</b> <i>name</i></dt> 
<dd>observer <i>name</i> will receive notification</dd>
</dl> <h2>AUTHOR</h2>
<p><b>stenvironment</b> was written by Stefan Urbanek &lt;urbanek@host.sk&gt;.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 Free Software Foundation, Inc.</p>
<p>The <b>stenvironment</b> tool is available under the terms of LGPLv2.1+.</p>
<p>Copying and distribution of this manual page, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
