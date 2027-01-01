---
title: "stag-splitter(1)"
name: "stag-splitter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-splitter/"
description: "stag-splitter – splits a stag file into multiple files"
---

<p>stag-splitter – splits a stag file into multiple files</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-splitter -split person -name social_security_no file.xml</code></pre><h2>DESCRIPTION</h2>
<p>Splits a file using a user specified parser (default xml) around a specified split node, naming each file according to the name argument</p>
<p>the files will be named anonymously, unless the '-name' switch is specified; this will use the value of the specified element as the filename</p>
<p>eg; if we have</p>

<pre>  &lt;top&gt;
    &lt;a&gt;
      &lt;b&gt;foo&lt;/b&gt;
      &lt;c&gt;yah&lt;/c&gt;
      &lt;d&gt;
        &lt;e&gt;xxx&lt;/e&gt;
      &lt;/d&gt;
    &lt;/a&gt;
    &lt;a&gt;
      &lt;b&gt;bar&lt;/b&gt;
      &lt;d&gt;
        &lt;e&gt;wibble&lt;/e&gt;
      &lt;/d&gt;
    &lt;/a&gt;
  &lt;/top&gt;
</pre>
<p>if we run</p>

<pre>  stag-splitter -split a -name b
</pre>
<p>it will generate two files, &quot;foo.xml&quot; and &quot;bar.xml&quot;</p>
<p>input format can be 'xml', 'sxpr' or 'itext' - if this is left blank the format will be guessed from the file suffix</p>
<p>the output format defaults to the same as the input format, but another can be chosen.</p>
<p>files go in the current directory, but this can be overridden with the '-dir' switch</p> <h2>USAGE</h2>
<pre>   stag-splitter [-split &lt;ELEMENT-NAME&gt;] [-name &lt;ELEMENT-NAME&gt;] [-dir &lt;DIR&gt;] [-format &lt;INPUT-FORMAT&gt;] [-outformat &lt;OUTPUT-FORMAT&gt;] &lt;FILENAMES&gt;
</pre>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module</dd> 
<dt>-split|s NODE</dt> 
<dd>node to split on</dd> 
<dt>-name|n NODE</dt> 
<dd>field/element to use when naming files <p>will use surrogate IDs if this argument not specified</p> </dd> 
<dt>-dir|d DIR</dt> 
<dd>write files to this directory</dd>
</dl>
