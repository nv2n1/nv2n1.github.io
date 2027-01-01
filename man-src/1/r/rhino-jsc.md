---
title: "rhino-jsc(1)"
name: "rhino-jsc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhino-jsc/"
description: "rhino-jsc – invokes the rhino JavaScript compiler"
---

<p>rhino-jsc – invokes the rhino JavaScript compiler</p>
 <h2>SYNOPSIS</h2>
<pre><code>rhino-jsc [options] file1.js [file2.js...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rhino-jsc</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page. It is written according to the html documentation.</p>
<p><b>rhino-jsc</b> is a start script for the rhino JavaScript compiler. The JavaScript compiler translates JavaScript source into Java class files. The resulting Java class files can then be loaded and executed at another time, providing a convenient method for transferring JavaScript, and for avoiding translation cost. Note that the top-level functions available to the shell (such as print) are not available to compiled scripts when they are run outside the shell.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-version <i>versionNumber</i></dt> 
<dd>Specifies the language version to compile with. The string versionNumber must be one of 100, 110, 120, 130, 140, 150, 160 or 170. See JavaScript Language Versions for more information on language versions.</dd> 
<dt>-opt, -O <i>optLevel</i></dt> 
<dd>Optimizes at level optLevel, which must be an integer between 0 and 9.</dd> 
<dt>-debug, -g</dt> 
<dd>Specifies that debug information should be generated. May not be combined with optimization at an optLevel greater than zero.</dd> 
<dt>-nosource</dt> 
<dd>Does not save the source in the class file. Functions and scripts compiled this way cannot be decompiled. This option can be used to avoid distributing source or simply to save space in the resulting class file.</dd> 
<dt>-o <i>outputFile</i></dt> 
<dd>Writes the class file to the given file (which should end in .class). The string outputFile must be a writable filename.</dd> 
<dt>-package <i>packageName</i></dt> 
<dd>Specifies the package to generate the class into. The string packageName must be composed of valid identifier characters optionally separated by periods.</dd> 
<dt>-d <i>outputDirectory</i></dt> 
<dd>Uses outputDirectory as destination directory for generated classes. If omitted, it defaults to parent directory of the source file.</dd> 
<dt>-encoding <i>charset</i></dt> 
<dd>Sets the character encoding of the source files.</dd> 
<dt>-extends <i>java_class_name</i></dt> 
<dd>Specifies that a java class extending the Java class java_class_name should be generated from the incoming JavaScript source file. Each global function in the source file is made a method of the generated class, overriding any methods in the base class by the same name.</dd> 
<dt>-implements <i>java_intf_name</i></dt> 
<dd>Specifies that a java class implementing the Java interface java_intf_name should be generated from the incoming JavaScript source file. Each global function in the source file is made a method of the generated class, implementing any methods in the interface by the same name.</dd> 
<dt>-main-method-class <i>className</i></dt> 
<dd>Specifies the class name used for main method implementation. The class must have a method matching public static void main(Script sc, String[] args).</dd> 
<dt>-observe-instruction-count</dt> 
<dd>Generates code that contains callbacks to accumulate counts of executed instructions. Code compiled with this flag can be monitored using Context.setInstructionObserverThreshold.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Example compiling the NervousText.js applet written in JavaScript. The example is provided in the librhino-java-doc package.</p>
<p>$ rhino-jsc -extends java.applet.Applet -implements java.lang.Runnable NervousText.js</p>
 <h2>SEE ALSO</h2>
<p>The online documentation under https://developer.mozilla.org/en-US/docs/Mozilla/Projects/Rhino/JavaScript_Compiler</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Wolfgang Baer &lt;WBaer@gmx.de&gt;, for the Debian project (but may be used by others).</p>
