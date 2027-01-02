---
title: "objfw-new(1)"
name: "objfw-new"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objfw-new/"
description: "objfw-new – create source code from templates"
---

<p>objfw-new – create source code from templates</p> <h2>SYNOPSIS</h2>
<pre><code>objfw-new --app|--class|--test [--superclass=class] [--property=property] name</code></pre><h2>DESCRIPTION</h2>
<p><b>objfw-new</b> is a program which creates source code from templates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-a</b></b>, <b><b>--app</b></b></dt> 
<dd>Create a new app.</dd> 
<dt><b><b>-c</b></b>, <b><b>--class</b></b></dt> 
<dd>Create a new class.</dd> 
<dt><b><b>-h</b></b>, <b><b>--help</b></b></dt> 
<dd>Show the help.</dd> 
<dt><b><b>-p</b></b> <b><i>property</i></b>, <b><b>--property=</b><i>property</i></b></dt> 
<dd>Add a property to the class. See examples for syntax.</dd> 
<dt><b><b>-s</b></b> <b><i>class</i></b>, <b><b>--superclass=</b><i>class</i></b></dt> 
 
<dt><b><b>-t</b></b>, <b><b>--test</b></b></dt> 
<dd>Create a new test.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a new application:</p>
<p>	objfw-new -a MyApp</p>
<p>Create a new class <b>Dog</b> with a property <b>name</b> and superclass <b>Animal</b>:</p>
<p>	objfw-new -c -s Animal -p '(copy, nonatomic) OFString *name' Dog</p>
<p>Create a new test:</p>
<p>	objfw-new -t DogTest</p> <h2>SEE ALSO</h2>
<p><i>objfw-compile</i>(1)</p>
