---
title: "jtb(1)"
name: "jtb"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jtb/"
description: "jtb – syntax tree builder for JavaCC"
---

<p>jtb – syntax tree builder for JavaCC</p> <h2>SYNOPSIS</h2>
<pre><code>jtb [options] inputfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>jtb</b> command.</p>
<p>JTB (Java Tree Builder) is a syntax tree builder and visitors generator to be used in front of JavaCC (Java Compiler Compiler). It takes a JavaCC grammar file as input (usually a &quot;.jtb&quot; file) and automatically generates the following:</p> <p>- a set of syntax tree classes based on the productions in the grammar, utilizing the Visitor design pattern;</p>
<p>- four interfaces: IVoidVisitor, IVoidArguVisitor, IRetVisitor, IRetArguVisitor;</p>
<p>- four depth-first visitors: DepthFirstVoidVisitor, DepthFirstVoidArguVisitor, DepthFirstRetVisitor, DepthFirstREtArguVisitor, whose default methods simply visit the children of the current node; a JavaCC grammar &quot;.jj&quot; file (jtb.out.jj by default), with the proper annotations to build the syntax tree during parsing (which then must be compiled with JavaCC).</p> <p>New visitors, which subclass any generated one, can then override the default methods and perform various operations on and manipulate the generated syntax tree.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cl</b></dt> 
<dd>Print a list of the classes generated to standard out.</dd> 
<dt><b>-d </b><i>dir</i></dt> 
<dd>&quot;<b>-d </b><i>dir</i>&quot; is short for (and overwrites) &quot;<b>-nd </b><i>dir</i>/syntaxtree <b>-vd </b><i>dir</i>/visitor&quot;.</dd> 
<dt><b>-dl</b></dt> 
<dd>Generate depth level info.</dd> 
<dt><b>-e</b></dt> 
<dd>Suppress JTB semantic error checking.</dd> 
<dt><b>-f</b></dt> 
<dd>Use descriptive node class field names.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message and quit.</dd> 
<dt><b>-ia</b></dt> 
<dd>Inline visitors accept methods on base classes.</dd> 
<dt><b>-jd</b></dt> 
<dd>Generate JavaDoc-friendly comments in the nodes and visitor.</dd> 
<dt><b>-nd </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the package for the syntax tree nodes.</dd> 
<dt><b>-np </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the package for the syntax tree nodes.</dd> 
<dt><b>-ns </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the class which all node classes will extend.</dd> 
<dt><b>-o </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the filename for the annotated output grammar.</dd> 
<dt><b>-p </b><i>NAME</i></dt> 
<dd>&quot;<b>-p </b><i>pkg</i>&quot; is short for (and overwrites) &quot;<b>-np </b><i>pkg</i>.syntaxtree <b>-vp </b><i>pkg</i>.visitor&quot;.</dd> 
<dt><b>-pp</b></dt> 
<dd>Generate parent pointers in all node classes.</dd> 
<dt><b>-printer</b></dt> 
<dd>Generate a syntax tree dumping visitor.</dd> 
<dt><b>-si</b></dt> 
<dd>Read from standard input rather than a file.</dd> 
<dt><b>-scheme</b></dt> 
<dd>Generate Scheme records representing the grammar and a Scheme tree building visitor.</dd> 
<dt><b>-tk</b></dt> 
<dd>Generate special tokens into the tree.</dd> 
<dt><b>-vd </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the package for the default visitor classes.</dd> 
<dt><b>-vp </b><i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the package for the default visitor classes.</dd> 
<dt><b>-w</b></dt> 
<dd>Do not overwrite existing files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>javacc</b>(1)</p> <h2>AUTHOR</h2>
<p><b>jtb</b> was written by the UCLA Compilers Group.</p>
<p>This manual page was written by David Paleino &lt;dapal@debian.org&gt;, for the Debian project (and may be used by others).</p>
<p>This manual page was updated by Ludovico Cavedon &lt;cavedon@debian.org&gt;.</p>
