---
title: "flowgrindd(1)"
name: "flowgrindd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flowgrindd/"
description: "flowgrindd – advanced TCP traffic generator for Linux, FreeBSD, and Mac OS X"
---

<p>flowgrindd – advanced TCP traffic generator for Linux, FreeBSD, and Mac OS X</p>
 <h2>SYNOPSIS</h2>
<pre><code>flowgrindd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>flowgrindd</b> is the daemon for the advanced TCP traffic generator <b>flowgrind</b>(1). Using the <b>flowgrind</b>(1) controller, distributed network performance measurement tests can be set up between an arbitrary number of hosts running <b>flowgrindd</b>, the flowgrind daemon.</p>
 <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b </b><i>ADDR</i></dt> 
<dd>XML-RPC server bind address. An easy way to enable support for IPv6 control-connections is to specify the IPv6 wildcard address &quot;::&quot;</dd> 
<dt><b>-c </b><i>#</i></dt> 
<dd>bound daemon to specific CPU. First CPU is 0</dd> 
<dt><b>-d</b></dt> 
<dd>don't fork into background, increase debugging verbosity. Add option multiple times to increase the verbosity</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-p </b><i>#</i></dt> 
<dd>XML-RPC server port</dd> 
<dt><b>-w </b><i>DIR</i></dt> 
<dd>target directory for dump files. Requires compiling flowgrind with libpcap support. The daemon must be run as root</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information and exit  </dd>
</dl> <h2>AUTHORS</h2>
<p>Flowgrind was original started by Daniel Schaffrath. The distributed measurement architecture and advanced traffic generation were later on added by Tim Kosse and Christian Samsel. Currently, flowgrind is developed and maintained Arnd Hannemann and Alexander Zimmermann.</p>
 <h2>BUGS</h2>
<p>The development and maintenance of flowgrind is primarily done via github &lt;<b>https://github.com/flowgrind/flowgrind</b>&gt;. Please report bugs via the issue webpage &lt;<b>https://github.com/flowgrind/flowgrind/issues</b>&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>flowgrind</b>(1), <b>flowgrind-stop</b>(1)</p>
