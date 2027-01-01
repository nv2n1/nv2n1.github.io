---
title: "stag-filter(1)"
name: "stag-filter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-filter/"
description: "stag-filter – filters a stag file (xml, itext, sxpr) for nodes of interest"
---

<p>stag-filter – filters a stag file (xml, itext, sxpr) for nodes of interest</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-filter person -q name=fred file1.xml
  stag-filter person 'sub {shift-&gt;get_name =~ /^A*/}' file1.xml
  stag-filter -p My::Foo -w sxpr record 'sub{..}' file2</code></pre><h2>USAGE</h2>
<pre>  stag-filter [-p|parser PARSER] [-w|writer WRITER] NODE -q tag=val FILE
  stag-filter [-p|parser PARSER] [-w|writer WRITER] NODE SUB FILE
  stag-filter [-p|parser PARSER] [-w|writer WRITER]  NODE -f PERLFILE FILE
</pre> <h2>DESCRIPTION</h2>
<p>parsers an input file using the specified parser (which may be a built in stag parser, such as xml) and filters the resulting stag tree according to a user-supplied subroutine, writing out only the nodes/elements that pass the test.</p>
<p>the parser is event based, so it should be able to handle large files (although if the node you parse is large, it will take up more memory)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module</dd> 
<dt>-c|count</dt> 
<dd>prints the number of nodes that pass the test</dd> 
<dt>-filterfile|f</dt> 
<dd>a file containing a perl subroutine (in place of the SUB argument)</dd> 
<dt>-q|query TAG1=VAL1 -q|query TAG2=VAL2 ... -q|query TAGN=VALN</dt> 
<dd>filters based on the field TAG <p>other operators can be used too - eg &lt;, &lt;=, etc</p> <p>multiple q arguments can be passed in</p> <p>for more complex operations, pass in your own subroutine, see below</p> </dd> 
<dt>SUB</dt> 
<dd>a perl subroutine. this subroutine is evaluated evry time NODE is encountered - the stag object for NODE is passed into the subroutine. <p>if the subroutine passes, the node will be passed to the writer for display</p> </dd> 
<dt>NODE</dt> 
<dd>the name of the node/element we are filtering on</dd> 
<dt>FILE</dt> 
<dd>the file to be parser. If no parser option is supplied, this is assumed to a be a stag compatible syntax (xml, sxpr or itext); otherwise you should parse in a parser name or a parser module that throws stag events</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
