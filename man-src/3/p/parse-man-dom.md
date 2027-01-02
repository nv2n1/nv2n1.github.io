---
title: "Parse::Man::DOM(3)"
name: "parse-man-dom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-man-dom/"
description: "\"Parse::Man::DOM\" – parse nroff-formatted manpages and return a DOM tree"
---

<p>&quot;Parse::Man::DOM&quot; – parse nroff-formatted manpages and return a DOM tree</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Man::DOM;
 my $parser = Parse::Man::DOM-&gt;new;
 my $document = $parser-&gt;from_file( "my_manpage.1" );
 print "The manpage name is", $document-&gt;meta( "name" ), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Parse::Man returns an object tree representing the parsed content of the input file. The returned result will be an object of the &quot;Parse::Man::DOM::Document&quot; class, which itself will contain other objects nested within it.</p> <h2>Parse::Man::DOM::Document</h2>
<p>Represents the document as a whole.</p> <h3>meta</h3>
<pre>   $meta = $document-&gt;meta( $key )
</pre>
<p>Returns a &quot;Parse::Man::DOM::Metadata&quot; object for the named item of metadata.</p>
<ul> <li>name <p>The page name given to the &quot;.TH&quot; directive.</p> </li> <li>section <p>The section number given to the &quot;.TH&quot; directive.</p> </li>
</ul> <h3>paras</h3>
<pre>   @paras = $document-&gt;paras
</pre>
<p>Returns a list of &quot;Parse::Man::DOM::Heading&quot; or &quot;Parse::Man::DOM::Para&quot; or subclass objects, containing the actual page content.</p> <h2>Parse::Man::DOM::Metadata</h2>
<p>Represents a single item of metadata about the page.</p> <h3>name</h3>
<pre>   $name = $metadata-&gt;name
</pre>
<p>The string name of the metadata</p> <h3>value</h3>
<pre>   $value = $metadata-&gt;value
</pre>
<p>The string value of the metadata</p> <h2>Parse::Man::DOM::Heading</h2>
<p>Represents the contents of a &quot;.SH&quot; or &quot;.SS&quot; heading</p> <h3>level</h3>
<pre>   $level = $heading-&gt;level
</pre>
<p>The heading level number; 1 for &quot;.SH&quot;, 2 for &quot;.SS&quot;</p> <h3>text</h3>
<pre>   $text = $heading-&gt;text
</pre>
<p>The plain text string of the heading title</p> <h2>Parse::Man::DOM::Para</h2>
<p>Represents a paragraph of formatted text content. Will be one of the following subclasses.</p> <h3>filling</h3>
<pre>   $filling = $para-&gt;filling
</pre>
<p>Returns true if filling (&quot;.fi&quot;) is in effect, or false if no-filling (&quot;.nf&quot;) is in effect.</p> <h3>body</h3>
<pre>   $chunklist = $para-&gt;body
</pre>
<p>Returns a &quot;Parse::Man::DOM::Chunklist&quot; to represent the actual content of the paragraph.</p> <h3>indent</h3>
<pre>   $indent = $para-&gt;indent
</pre>
<p>Returns the indentation size in column count, if defined.</p> <h2>Parse::Man::DOM::Para::Plain</h2>
<p>Represent a plain (&quot;.P&quot; or &quot;.PP&quot;) paragraph.</p> <h3>type</h3>
<pre>   $type = $para-&gt;type
</pre>
<p>Returns &quot;plain&quot;.</p> <h2>Parse::Man::DOM::Para::Term</h2>
<p>Represents a term paragraph (&quot;.TP&quot;).</p> <h3>type</h3>
<pre>   $type = $para-&gt;type
</pre>
<p>Returns &quot;term&quot;.</p> <h3>term</h3>
<pre>   $chunklist = $para-&gt;term
</pre>
<p>Returns a &quot;Parse::Man::DOM::Chunklist&quot; for the defined term name.</p> <h3>definition</h3>
<pre>   $chunklist = $para-&gt;definition
</pre>
<p>Returns a &quot;Parse::Man::DOM::Chunklist&quot; for the defined term definition.</p> <h2>Parse::Man::DOM::Para::Indent</h2>
<p>Represents an indented paragraph (&quot;.IP&quot;).</p> <h3>type</h3>
<pre>   $type = $para-&gt;type
</pre>
<p>Returns &quot;indent&quot;.</p> <h3>marker</h3>
<pre>   $marker = $para-&gt;marker
</pre>
<p>Returns the indentation marker text, if defined.</p> <h2>Parse::Man::DOM::Para::Example</h2>
<p>Represents an example paragraph (&quot;.EX&quot; / &quot;.EE&quot;).</p> <h3>type</h3>
<pre>   $type = $para-&gt;type
</pre>
<p>Returns &quot;example&quot;.</p> <h2>Parse::Man::DOM::Chunklist</h2>
<p>Contains a list of &quot;Parse::Man::DOM::Chunk&quot; objects to represent paragraph content.</p> <h3>chunks</h3>
<pre>   @chunks = $chunklist-&gt;chunks
</pre>
<p>Returns a list of &quot;Parse::Man::DOM::Chunk&quot; objects.</p> <h2>Parse::Man::DOM::Chunk</h2>
<p>Represents a chunk of text with a particular format applied.</p> <h3>text</h3>
<pre>   $text = $chunk-&gt;text
</pre>
<p>The plain string value of the text for this chunk.</p> <h3>font</h3>
<pre>   $font = $chunk-&gt;font
</pre>
<p>The font name in effect for this chunk. One of &quot;R&quot;, &quot;B&quot;, &quot;I&quot; or &quot;SM&quot;.</p> <h3>size</h3>
<pre>   $size = $chunk-&gt;size
</pre>
<p>The size of this chunk, relative to the paragraph base of 0.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
