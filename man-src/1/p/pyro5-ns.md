---
title: "pyro5-ns(1)"
name: "pyro5-ns"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyro5-ns/"
description: "pyro5-ns – pyro name server command line launcher."
---

<p><b>pyro5-ns </b>- pyro name server command line launcher. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code> pyro5-ns [-h] [-n HOST] [-p PORT] [-u UNIXSOCKET] [-s STORAGE]
              [--bchost BCHOST] [--bcport BCPORT] [--nathost NATHOST]
              [--natport NATPORT] [-x]</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple command line to easily get a name server running.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b><b>-n</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></b></dt> 
<dd>hostname to bind server on</dd> 
<dt><b><b>-p</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></b></dt> 
<dd>port to bind server on (0=random) <b>-u</b> <i>UNIXSOCKET</i>, <b>--unixsocket</b> <i>UNIXSOCKET</i> Unix domain socket name to bind server on <b>-s</b> <i>STORAGE</i>, <b>--storage</b> <i>STORAGE</i> Storage system to use (memory, sql:file)</dd> 
<dt><b><b>--bchost</b> <i>BCHOST</i></b></dt> 
<dd>hostname to bind broadcast server on (default is &quot;&quot;)</dd> 
<dt><b><b>--bcport</b> <i>BCPORT</i></b></dt> 
<dd>port to bind broadcast server on (0=random)</dd> 
<dt><b><b>--nathost</b> <i>NATHOST</i></b></dt> 
<dd>external hostname in case of NAT</dd> 
<dt><b><b>--natport</b> <i>NATPORT</i></b></dt> 
<dd>external port in case of NAT</dd> 
<dt><b><b>-x</b>, <b>--nobc</b></b></dt> 
<dd>don't start a broadcast server</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Irmen de Jong &lt;irmen@razorvine.net&gt;</p>
<p>This manual page was written by Bo YU &lt;tsu.yubo@gmail.com&gt;</p>
