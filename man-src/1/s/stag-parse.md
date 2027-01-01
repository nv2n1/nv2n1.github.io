---
title: "stag-parse(1)"
name: "stag-parse"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-parse/"
description: "stag-parse – parses a file and fires events (e.g. sxpr to xml)"
---

<p>stag-parse – parses a file and fires events (e.g. sxpr to xml)</p> <h2>SYNOPSIS</h2>
<pre><code>  # convert XML to IText
  stag-parse -p xml -w itext file1.xml file2.xml
  # use a custom parser/generator and a custom writer/generator
  stag-parse -p MyMod::MyParser -w MyMod::MyWriter file.txt</code></pre><h2>DESCRIPTION</h2>
<p>script wrapper for the Data::Stag modules</p>
<p>feeds in files into a parser object that generates nestarray events, and feeds the events into a handler/writer class</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>this is the class that parsers the input file(s) and generates stag events</p> <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>this is the class that catches the events thrown by the parser; it can be any class, but the class is typically a writer</p> <p>xml assumed as default</p> </dd> 
<dt>-o|out FILE</dt> 
<dd>the writer will use this file (defaults to STDOUT)</dd> 
<dt>-e|errf FILE</dt> 
<dd>file to store parse error handler output</dd> 
<dt>-errhandler FORMAT/MODULE</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>all parse error events go to this module</p> </dd> 
<dt>-r|root NODE_NAME</dt> 
<dd>if this is specified, NODE_NAME becomes the root of the stag tree, and anything that was previously the root is placed below this. <p>this happens automatically if more than one file is parsed (because there can only be one tree root)</p> </dd> 
<dt>-color</dt> 
<dd>Works only if the output handler is able to provide ASCII-colors (currently supported for itext and xml)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
<p>This script is a wrapper for the method</p>

<pre>  Data::Stag-&gt;parse()
</pre>
