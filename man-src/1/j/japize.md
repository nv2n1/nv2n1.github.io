---
title: "japize(1)"
name: "japize"
section: "1"
letter: "j"
url: "/docs/linux/man/1-japize/"
description: "japize – Produce a listing of an API in a machine-readable format."
---

<p>japize – Produce a listing of an API in a machine-readable format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>japize [unzip] [as &lt;name&gt;] apis &lt;zipfile&gt;|&lt;dir&gt; ... +|-&lt;pkgpath&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p><b>japize</b> is part of japitools, designed to test for compatibility between Java APIs.</p>
<p>They were originally designed for testing free implementations of Java itself for compatibility with Sun's JDK, but they can also be used for testing backward compatibility between versions of any API.</p>
<p>The tools are japize and japicompat. Japize is a Java program which emits a listing of an API in a machine-readable format. Japicompat then takes two such listings and compares them for binary compatibility, as defined by Sun in the Java Language Specification.</p>
<p>At least one +&lt;pkgpath&gt; is required. &lt;name&gt; will have &quot;.japi&quot; and/or &quot;.gz&quot; appended as appropriate.</p>
<p>The word &quot;apis&quot; can be replaced by &quot;explicitly&quot;, &quot;byname&quot;, &quot;packages&quot; or &quot;classes&quot;. These options indicate whether something of the form &quot;a.b.C&quot; should be treated as a class or a package. You may specify this unambiguously by using one of the forms &quot;a.b.cpackage,&quot; or &quot;a.b,CClass&quot;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>unzip</b></dt> 
<dd>disable zipping of the output with gzip. Zipping the output is highly recommended since it saves huge amounts of space. The only situations where you might not want to use gzip compression are when memory and CPU usage are extremely tight or if your JVM does not implement GZIPOutputStream correctly (in which case you might still want to gzip the resulting file manually).  </dd> 
<dt><b>as</b> &lt;name&gt;</dt> 
<dd>Specifying this option tells japize to write its output to a file with the specified name. When writing to a file with the &quot;as&quot; option, japize insists on writing to a file name ending in .japi.gz for compressed files, or .japi for uncompressed files. If the filename you specify doesn't have the right extension, japize will add parts to it to ensure that it does. <p>If the &quot;as&quot; option is omitted, japize will write to standard output. In this case japize has no control over the filename you use, but it is strongly recommended to use a filename with the correct extension (&quot;.japi.gz&quot; unless the &quot;unzip&quot; option was specified). If you use any other extension, japicompat and other tools may be unable to recognize the format.</p>  </dd> 
<dt><b>apis</b> | <b>explicitly</b> | <b>byname</b> | <b>packages</b> | <b>classes</b></dt> 
<dd>This option has a dual role: it indicates the boundary between japize options (unzip, as) and other arguments (files and packages), but also tells japize how to deal with ambiguously specified arguments. See &quot;+|-&lt;pkgpath&gt;&quot; below for details on the behavior of each option. If you are unsure which to specify, &quot;apis&quot; is a safe choice. <p><b>apis</b> <br/> a.b.c is tried both as a package and a class. This will always do what you want (which is why apis is described as the safe default) but at the expense of possibly doing extra unnecessary processing trying to find the wrong thing.</p> <p><b>explicitly</b> <br/> pkgpaths of the form a.b.c are illegal - you must use the explicit form.</p> <p><b>byname</b> <br/> a.b.c will be processed as a package if &quot;c&quot; starts with a lowercase letter, or as a class if it starts with an uppercase one. This usually does what you want but fails on things like org.omg.CORBA.</p> <p><b>packages</b> <br/> a.b.c will be processed as a package. If processing for a class is needed, it must be specified explicitly.</p> <p><b>classes</b> <br/> a.b.c will be processed as a class. If processing for a package is needed, it must be specified explicitly.</p>  </dd> 
<dt><b></b>&lt;zipfile&gt; | &lt;dir&gt;</dt> 
<dd>Any arguments after &quot;apis&quot; that do not start with &quot;+&quot; or &quot;-&quot; are taken to be zipfiles or directories. These should be specified exactly as you would put them in your CLASSPATH (except separated by spaces rather than colons). Anything that's a file will be assumed to be a zip (or jar) file, so you can't specify a .class file directly - if you need to do that you should specify the folder containing it and then name the class for processing.  </dd> 
<dt><b>+</b>|<b>-</b>&lt;pkgpath&gt;</dt> 
<dd>To specify which classes are included, use +pkgpath to add pkgpaths to be scanned and -pkgpath to exclude sub-pkgpaths of these. You MUST specify at least one +pkgpath option to specify which pkgpath to include, otherwise Japize could happily scan through all the zipfiles and directories but not actually process any of the classes. Since that would be a useless thing to do, japize gives an error instead. <p>A &quot;pkgpath&quot; refers to either a package (which includes, by implication, all sub-packages of it) or a single class. A pkgpath for a package looks like &quot;com.foo.pkg.sub,&quot; and a pkgpath for a class looks like &quot;com.foo.pkg,Cls&quot;. The existence and placement of the comma indicates unambiguously which type of path is intended.</p> <p>Most of the time, though, it's a pain to have to put in commas in names that are familiar with dots instead, and get the comma placement exactly right. For this reason, japize accepts pkgpaths containing only dots, and lets you tell it what to make of those names. The interpretation of &quot;a.b.c&quot; as a pkgpath depends on whether you specified apis, explicitly, byname, packages, or classes.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Sun's JDK 1.1 includes classes in java.awt.peer and in java.text.resources that are not part of the public API, even though they are public classes; however, every other class in the java.* package hierarchy is part of the public API. The syntax to construct a useful jdk11.japi.gz would therefore be:</p>
<p>$ japize as jdk11 apis classes.zip +java -java.awt.peer -java.text.resources</p>
<p>Note that since all pkgpath arguments here are packages, you could save a small amount of processing by doing this instead:</p>
<p>$ japize as jdk11 packages classes.zip +java -java.awt.peer -java.text.resources</p>
<p>or even this:</p>
<p>$ japize as jdk11 explicitly classes.zip +java, -java.awt.peer, -java.text.resources,</p>
 <h2>SEE ALSO</h2>
<p><b>japicompat</b>(1) Test Java APIs for binary backwards compatibility. <br/> <b>japilist</b>(1) List the contents of japi files. <br/> <b>japiohtml</b>(1) Convert japicompat output to pretty html format. <br/> <b>japiotext</b>(1) Convert japicompat output to readable plain text format.</p>
