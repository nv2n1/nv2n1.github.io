---
title: "tapset::kprocess(3)"
name: "tapset-kprocess"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-kprocess/"
description: "tapset::kprocess – systemtap kprocess tapset"
---

<p>tapset::kprocess – systemtap kprocess tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe process-related activities.</p>

<dl> 
<dt><b>kprocess.create</b></dt> 
<dd>Fires whenever a new process or thread is successfully created</dd>
<dd>See <i>probe::kprocess.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kprocess.start</b></dt> 
<dd>Starting new process</dd>
<dd>See <i>probe::kprocess.start</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kprocess.exec</b></dt> 
<dd>Attempt to exec to a new program</dd>
<dd>See <i>probe::kprocess.exec</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kprocess.exec_complete</b></dt> 
<dd>Return from exec to a new program</dd>
<dd>See <i>probe::kprocess.exec_complete</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kprocess.exit</b></dt> 
<dd>Exit from process</dd>
<dd>See <i>probe::kprocess.exit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>kprocess.release</b></dt> 
<dd>Process released</dd>
<dd>See <i>probe::kprocess.release</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::kprocess.create</i>(3stap), <i>probe::kprocess.start</i>(3stap), <i>probe::kprocess.exec</i>(3stap), <i>probe::kprocess.exec_complete</i>(3stap), <i>probe::kprocess.exit</i>(3stap), <i>probe::kprocess.release</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
