---
title: "is(3)"
name: "is"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is/"
description: "is – test argument to see if it is a class or an object"
---

<p>is – test argument to see if it is a class or an object</p> <h2>SYNOPSIS</h2>
<p>itcl::is option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>is</b> command is used to check if the argument given is a class or an object; depending on the option given. If the argument if a class or object, then 1 is returned. Otherwise, 0 is returned. The <b>is</b> command also recognizes the commands wrapped in the itcl <b>code command.</b></p>
<p>The <i>option</i> argument determines what action is carried out by the command. The legal <i>options</i> (which may be abbreviated) are:</p>
<dl> 
<dt><b>is class </b><i>command</i></dt> 
<dd>Returns 1 if command is a class, and returns 0 otherwise. <p>The fully qualified name of the class needs to be given as the <i>command</i> argument. So, if a class resides in a namespace, then the namespace needs to be specified as well. So, if a class <b>C resides in a namespace </b><b>N, then</b> <b>the command should be called like:</b></p> </dd>
</dl> <pre><b>is N::C</b>
    or
<b>is ::N::C</b></pre> <dl> 
<dt><b>is</b> object ?<b>-class </b><i>className</i>? <i>command</i></dt> 
<dd>Returns 1 if <i>command</i> is an object, and returns 0 otherwise. <p>If the optional &quot;<b>-class</b>&quot; parameter is specified, then the <i>command</i> will be checked within the context of the class given. Note that <i>className</i> has to exist. If not, then an error will be given. So, if <i>className</i> is uncertain to be a class, then the programmer will need to check it's existance beforehand, or wrap it in a catch statement.</p> <p>So, if <b>c</b> is an object in the class <b>C</b>, in namespace N then these are the possibilities (all return 1):</p> </dd>
</dl> <pre>set obj [N::C c]
itcl::is object N::c
itcl::is object c
itcl::is object $obj
itcl::is object [itcl::code c]</pre>  <h2>KEYWORDS</h2>
<p>class, object</p>
