---
title: "ajdoc(1)"
name: "ajdoc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ajdoc/"
description: "ajdoc – generate HTML API documentation, including crosscutting structure"
---

<p>ajdoc – generate HTML API documentation, including crosscutting structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>ajdoc [ -bootclasspath classpathlist ] [ -classpath classpathlist ] [-d path] [-help] [-package] [-protected] [-private] [-public] [-overview overviewFile] [ -sourcepath sourcepathlist ] [-verbose] [-version] [sourcefiles... | packages... | @file... | -argfile file... ] [ ajc options ]</code></pre><h2>Description</h2>
<p><b>ajdoc</b> renders HTML documentation for AspectJ constructs as well as the Java constructs that <b>javadoc</b> renders. In addition <b>ajdoc</b> displays the crosscutting nature in the form of links. That means, for example, that you can see everything affecting a method when reading the documentation for the method.</p>

<p>To run <b>ajdoc</b>, use one of the scripts in the AspectJ <b>bin</b> directory. The <b>ajdoc</b> implementation builds on Sun's <b>javadoc</b> command line tool, and you use it in the same way with many of the same options (<b>javadoc</b> options are not documented here; for more information on <b>javadoc</b> usage, see the <i>Javadoc homepage http://java.sun.com/j2se/javadoc/) </i>.</p>

<p>As with <b>ajc</b> (but unlike <b>javadoc</b>), you pass <b>ajdoc</b> all your aspect source files and any files containing types affected by the aspects; it's often easiest to just pass all the <b>.java</b> and <b>.aj</b> files in your system. Unlike <b>ajc</b>, <b>ajdoc</b> will try to find package sources using the specified sourcepath if you list packages on the command line.</p>

<p>To provide an argfile listing the source files, you can use use the same argfile (<b>@filename</b>) conventions as with <b>ajc</b>. For example, the following documents all the source files listed in <b>argfile.lst</b>, sending the output to the <b>docDir</b> output directory.</p>

<pre>ajdoc -d docDir @argfile.lst </pre>
<p>See the <i>ajc documentation</i> for details on the text file format.</p>

<p><b>ajdoc</b> honours <b>ajc</b> options. See the <i>ajc documentation</i> for details on these options.</p>

<p><b>ajdoc</b> currently requires the <b>tools.jar</b> from J2SE 1.3 to be on the classpath. Normally the scripts set this up, assuming that your <b>JAVA_HOME</b> variable points to an appropriate installation of Java. You may need to provide this jar when using a different version of Java or a JRE.</p>
 <h2>Examples</h2>
<p><b>Documenting Spacewar</b></p>
<dl> 
<dt> •</dt> 
<dd>Change into the <b>examples</b> directory.  </dd> 
<dt> •</dt> 
<dd>Type <b>mkdir doc</b> <b>destination directory for the documentation.</b>  </dd> 
<dt> •</dt> 
<dd>Type <b>ajdoc -private -d doc spacewar</b> <b>coordination</b>  </dd>
</dl> <dl> 
<dt> •</dt> 
<dd>(Use <b>-private</b> to get all members, since may of the interesting ones in spacewar are not public.)  </dd>
</dl> <dl> 
<dt> •</dt> 
<dd>Type <b>ajdoc -private -d doc @spacewar/demo.lst</b> <b>to use the argfile associated with Spacewar.</b>  </dd> 
<dt> •</dt> 
<dd>To view the documentation, open the file <b>index.html</b> in the <b>doc</b> directory using a web browser.  </dd>
</dl>
