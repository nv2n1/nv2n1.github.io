---
title: "tapset::tcpmib(3)"
name: "tapset-tcpmib"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-tcpmib/"
description: "tapset::tcpmib – systemtap tcpmib tapset"
---

<p>tapset::tcpmib – systemtap tcpmib tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>tcpmib_get_state</b></dt> 
<dd>Get a socket's state</dd>
<dd>See <i>function::tcpmib_get_state</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib_local_addr</b></dt> 
<dd>Get the source address</dd>
<dd>See <i>function::tcpmib_local_addr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib_remote_addr</b></dt> 
<dd>Get the remote address</dd>
<dd>See <i>function::tcpmib_remote_addr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib_local_port</b></dt> 
<dd>Get the local port</dd>
<dd>See <i>function::tcpmib_local_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib_remote_port</b></dt> 
<dd>Get the remote port</dd>
<dd>See <i>function::tcpmib_remote_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.ActiveOpens</b></dt> 
<dd>Count an active opening of a socket</dd>
<dd>See <i>probe::tcpmib.ActiveOpens</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.AttemptFails</b></dt> 
<dd>Count a failed attempt to open a socket</dd>
<dd>See <i>probe::tcpmib.AttemptFails</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.CurrEstab</b></dt> 
<dd>Update the count of open sockets</dd>
<dd>See <i>probe::tcpmib.CurrEstab</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.EstabResets</b></dt> 
<dd>Count the reset of a socket</dd>
<dd>See <i>probe::tcpmib.EstabResets</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.InSegs</b></dt> 
<dd>Count an incoming tcp segment</dd>
<dd>See <i>probe::tcpmib.InSegs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.OutRsts</b></dt> 
<dd>Count the sending of a reset packet</dd>
<dd>See <i>probe::tcpmib.OutRsts</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.OutSegs</b></dt> 
<dd>Count the sending of a TCP segment</dd>
<dd>See <i>probe::tcpmib.OutSegs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.PassiveOpens</b></dt> 
<dd>Count the passive creation of a socket</dd>
<dd>See <i>probe::tcpmib.PassiveOpens</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcpmib.RetransSegs</b></dt> 
<dd>Count the retransmission of a TCP segment</dd>
<dd>See <i>probe::tcpmib.RetransSegs</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::tcpmib_get_state</i>(3stap), <i>function::tcpmib_local_addr</i>(3stap), <i>function::tcpmib_remote_addr</i>(3stap), <i>function::tcpmib_local_port</i>(3stap), <i>function::tcpmib_remote_port</i>(3stap), <i>probe::tcpmib.ActiveOpens</i>(3stap), <i>probe::tcpmib.AttemptFails</i>(3stap), <i>probe::tcpmib.CurrEstab</i>(3stap), <i>probe::tcpmib.EstabResets</i>(3stap), <i>probe::tcpmib.InSegs</i>(3stap), <i>probe::tcpmib.OutRsts</i>(3stap), <i>probe::tcpmib.OutSegs</i>(3stap), <i>probe::tcpmib.PassiveOpens</i>(3stap), <i>probe::tcpmib.RetransSegs</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
