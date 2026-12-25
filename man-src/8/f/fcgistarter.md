---
title: "fcgistarter(8)"
name: "fcgistarter"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcgistarter/"
description: "fcgistarter – Start a FastCGI program"
---

<p>fcgistarter – Start a FastCGI program</p>
 <h2>SYNOPSIS</h2>
<pre><code>fcgistarter -c command -p
    port [ -i interface ] -N num </code></pre>

 <h2>NOTE</h2>
<p>Currently only works on Unix systems.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>command</i></dt> 
<dd>Absolute path of the FastCGI program</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Port which the program will listen on</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Interface which the program will listen on</dd> 
<dt><b>-N </b><i>num</i></dt> 
<dd>Number of instances of the program  </dd>
</dl>
