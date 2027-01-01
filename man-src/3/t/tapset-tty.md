---
title: "tapset::tty(3)"
name: "tapset-tty"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-tty/"
description: "tapset::tty – systemtap tty tapset"
---

<p>tapset::tty – systemtap tty tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>tty.open</b></dt> 
<dd>Called when a tty is opened</dd>
<dd>See <i>probe::tty.open</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.release</b></dt> 
<dd>Called when the tty is closed</dd>
<dd>See <i>probe::tty.release</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.resize</b></dt> 
<dd>Called when a terminal resize happens</dd>
<dd>See <i>probe::tty.resize</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.ioctl</b></dt> 
<dd>called when a ioctl is request to the tty</dd>
<dd>See <i>probe::tty.ioctl</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.init</b></dt> 
<dd>Called when a tty is being initalized</dd>
<dd>See <i>probe::tty.init</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.register</b></dt> 
<dd>Called when a tty device is registred</dd>
<dd>See <i>probe::tty.register</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.unregister</b></dt> 
<dd>Called when a tty device is being unregistered</dd>
<dd>See <i>probe::tty.unregister</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.poll</b></dt> 
<dd>Called when a tty device is being polled</dd>
<dd>See <i>probe::tty.poll</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.receive</b></dt> 
<dd>called when a tty receives a message</dd>
<dd>See <i>probe::tty.receive</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.write</b></dt> 
<dd>write to the tty line</dd>
<dd>See <i>probe::tty.write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tty.read</b></dt> 
<dd>called when a tty line will be read</dd>
<dd>See <i>probe::tty.read</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::tty.open</i>(3stap), <i>probe::tty.release</i>(3stap), <i>probe::tty.resize</i>(3stap), <i>probe::tty.ioctl</i>(3stap), <i>probe::tty.init</i>(3stap), <i>probe::tty.register</i>(3stap), <i>probe::tty.unregister</i>(3stap), <i>probe::tty.poll</i>(3stap), <i>probe::tty.receive</i>(3stap), <i>probe::tty.write</i>(3stap), <i>probe::tty.read</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
