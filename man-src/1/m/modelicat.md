---
title: "modelicat(1)"
name: "modelicat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modelicat/"
description: "modelicat – translator for Xcos from Modelica 2.x to flat Modelica"
---

<p>modelicat – translator for Xcos from Modelica 2.x to flat Modelica</p> <h2>SYNOPSIS</h2>
<pre><code>modelicat [-lib &lt;filename&gt;] [-o &lt;filename&gt;] [-fundir &lt;dirname&gt;] -command "command"</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-fundir &lt;dirname&gt;</b></dt> 
<dd>Directory containing the Modelica functions</dd> 
<dt><b>-lib &lt;filename&gt;</b></dt> 
<dd>Declare the file as containing a Modelica library of classes</dd> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Specify target filename (default is `&lt;instance name&gt;.mo`)</dd> 
<dt><b>-command command</b></dt> 
<dd>Define the component to be created as a regular Modelica component declaration</dd> 
<dt><b>-xml</b></dt> 
<dd>Generate an XML version of the model instead of flat Modelica code</dd> 
<dt><b>-with-init</b></dt> 
<dd>Generate an XML version of the initialization problem in a file named &lt;filename&gt;_init.xml</dd>
</dl> <h2>AUTHOR</h2>
<p>Manpage written by Julien Puydt for Debian</p>
