---
title: "kore(1)"
name: "kore"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kore/"
description: "kore – An easy to use web platform for writing scalable, concurrent APIs in C or Python."
---

<p>kore – An easy to use web platform for writing scalable, concurrent APIs in C or Python.</p> <h2>SYNOPSIS</h2>
<pre><code>kore [options|commands]</code></pre><h2>DESCRIPTION</h2>
<p>Kore is an easy to use web platform for writing scalable, concurrent APIs in C or Python. Its primary goals are security, scalability and allowing rapid development and deployment of such APIs. Because of this Kore is an ideal candidate for building robust, scalable and secure web things.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>specify the configuration file to use</dd> 
<dt><b>-d</b></dt> 
<dd>run with debug on (if compiled in)</dd> 
<dt><b>-f</b></dt> 
<dd>start kore in foreground mode</dd> 
<dt><b>-h</b></dt> 
<dd>this help text</dd> 
<dt><b>-n</b></dt> 
<dd>do not chroot (if not starting kore as root)</dd> 
<dt><b>-r</b></dt> 
<dd>do not runas (uid drop) (if not starting kore as root)</dd> 
<dt><b>-v</b></dt> 
<dd>display kore's version information</dd> 
<dt>Production servers should be started using the options.</dt> 

</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>this help text</dd> 
<dt><b>run</b></dt> 
<dd>run an application (-fnr implied)</dd> 
<dt><b>build</b></dt> 
<dd>build an application</dd> 
<dt><b>clean</b></dt> 
<dd>cleanup the build files</dd> 
<dt><b>create</b></dt> 
<dd>create a new application skeleton</dd> 
<dt>The commands mostly exist for your convenience when hacking on your Kore applications.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Find more information on https://kore.io</p>
