---
title: "pyro5-nsc(1)"
name: "pyro5-nsc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyro5-nsc/"
description: "pyro5-nsc – pyro name server control utility."
---

<p><b>pyro5-nsc </b>- pyro name server control utility. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code> pyro5-nsc [-h] [-n HOST] [-p PORT] [-u UNIXSOCKET] [-v]
               {list,lookup,register,remove,removematching,listmatching,yplookup_all,yplookup_any,setmeta,ping}</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple control utility for pyro5 name server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b><b>-n</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></b></dt> 
<dd>hostname of the NS</dd> 
<dt><b><b>-p</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></b></dt> 
<dd>port of the NS (or bc-port if host isn't specified) <b>-u</b> <i>UNIXSOCKET</i>, <b>--unixsocket</b> <i>UNIXSOCKET</i> Unix domain socket name of the NS</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>verbose output</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Irmen de Jong &lt;irmen@razorvine.net&gt;</p>
<p>This manual page was written by Bo YU &lt;tsu.yubo@gmail.com&gt;</p>
