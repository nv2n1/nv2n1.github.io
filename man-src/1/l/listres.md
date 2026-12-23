---

title: "listres(1)"
name: "listres"
section: "1"
letter: "l"
url: "/docs/linux/man/1-listres/"
description: "listres – list resources in widgets"
---

<p>listres – list resources in widgets</p> <h2>SYNOPSIS</h2>
<pre><code>listres [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>listres</i> program generates a list of a widget's resource database. The class in which each resource is first defined, the instance and class name, and the type of each resource is listed. If no specific widgets or the <i>-all</i> switch are given, a two-column list of widget names and their class hierarchies is printed.</p> <h2>OPTIONS</h2>
<p><i>Listres</i> accepts all of the standard toolkit command line options along with those listed below:</p>
<dl> 
<dt><b>-all</b></dt> 
<dd>This option indicates that <i>listres</i> should print information for all known widgets and objects.</dd> 
<dt><b>-nosuper</b></dt> 
<dd>This option indicates that resources that are inherited from a superclass should not be listed. This is useful for determining which resources are new to a subclass.</dd> 
<dt><b>-variable</b></dt> 
<dd>This option indicates that widgets should be identified by the names of the class record variables rather than the class name given in the variable. This is useful for distinguishing subclasses that have the same class name as their superclasses.</dd> 
<dt><b>-top <i>name</i></b></dt> 
<dd>This option specifies the name of the widget to be treated as the top of the hierarchy. Case is not significant, and the name may match either the class variable name or the class name. The default is ``core''.</dd> 
<dt><b>-format <i>printf-string</i></b></dt> 
<dd>This option specifies the <i>printf</i>-style format string to be used to print out the name, instance, class, and type of each resource.</dd> 
<dt><b>-help</b></dt> 
<dd>This option indicates that <i>listres</i> should print a usage message and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>This option indicates that <i>listres</i> should print version info and exit.</dd>
</dl> <h2>X DEFAULTS</h2>
<p>To be written.</p> <h2>SEE ALSO</h2>
<p>X(7), <a href="/docs/linux/man/1-xrdb/">xrdb</a>(1), appropriate widget documents</p> <h2>BUGS</h2>
<p>On operating systems that do not support dynamic linking of run-time routines, this program must have all of its known widgets compiled in. The sources provide several tools for automating this process for various widget sets.</p> <h2>AUTHOR</h2>
<p>Jim Fulton, MIT X Consortium</p>
