---
title: "Boulder::XML(3)"
name: "boulder-xml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-xml/"
description: "Boulder::XML – XML format input/output for Boulder streams"
---

<p>Boulder::XML – XML format input/output for Boulder streams</p> <h2>SYNOPSIS</h2>
<pre><code>   use Boulder::XML;
   
   $stream = Boulder::XML-&gt;newFh;
   while ($stone = &lt;$stream&gt;) {
        print $stream $stone;
   }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::XML generates BoulderIO streams from XML files and/or streams. It is also able to output Boulder Stones in XML format. Its semantics are similar to those of Boulder::Stream, except that there is never any pass-through behavior.</p>
<p>Because XML was not designed for streaming, some care must be taken when reading an XML document into a series of Stones. Consider this XML document:</p>

<pre> &lt;?xml version=&quot;1.0&quot; standalone=&quot;yes&quot;?&gt;
 &lt;Paper&gt;
   &lt;Author&gt;Lincoln Stein&lt;/Author&gt;
   &lt;Author&gt;Jean Siao&lt;/Author&gt;
   &lt;Date&gt;September 29, 1999&lt;/Date&gt;
   &lt;Copyright copyrighted=&quot;yes&quot;&gt;1999 Lincoln Stein&lt;/Copright&gt;
   &lt;Abstract&gt;
       This is the abstract.  It is not anything very fancy,
       but it will do.
   &lt;/Abstract&gt;
   &lt;Citation&gt;
        &lt;Author&gt;Fitchberg J&lt;/Author&gt;
        &lt;Journal&gt;Journal of Irreproducible Results&lt;/Journal&gt;
        &lt;Volume&gt;23&lt;/Volume&gt;
        &lt;Year&gt;1998&lt;/Volume&gt;
   &lt;/Citation&gt;
   &lt;Citation&gt;
        &lt;Author&gt;Clemenson V&lt;/Author&gt;
        &lt;Journal&gt;Ecumenica&lt;/Journal&gt;
        &lt;Volume&gt;10&lt;/Volume&gt;
        &lt;Year&gt;1968&lt;/Volume&gt;
   &lt;/Citation&gt;
   &lt;Citation&gt;
        &lt;Author&gt;Ruggles M&lt;/Author&gt;
        &lt;Journal&gt;Journal of Aesthetic Surgery&lt;/Journal&gt;
        &lt;Volume&gt;10&lt;/Volume&gt;
        &lt;Year&gt;1999&lt;/Volume&gt;
   &lt;/Citation&gt;
 &lt;/Paper&gt;
</pre>
<p>Ordinarily the document will be construed as a single Paper tag containing subtags Author, Date, Copyright, Abstract, and so on. However it might be desirable to fetch out just the citation tags as a series of Stones. In this case, you can declare Citation to be the top level tag by passing the <b>-tag</b> argument to <b>new()</b>. Now calling <b>get()</b> will return each of the three Citation sections in turn. If no tag is explicitly declared to be the top level tag, then Boulder::XML will take the first tag it sees in the document.</p>
<p>It is possible to stream XML files. You can either separate them into separate documents and use the automatic ARGV processing features of the BoulderIO library, or separate the XML documents using a <b>delimiter</b> string similar to the delimiters used in MIME multipart documents. By default, BoulderIO uses a delimiter of &lt;!--Boulder::XML--&gt;.</p>
<p><b>This is not a general XML parsing engine!</b> Instead, it is a way to represent BoulderIO tag/value streams in XML format. The module uses XML::Parser to parse the XML streams, and therefore any syntactic error in the stream can cause the XML parser to quit with an error. Another thing to be aware of is that there are certain XML constructions that will not translate into BoulderIO format, specifically free text that contains embedded tags. This is OK:</p>

<pre>  &lt;Author&gt;Jean Siao&lt;/Author&gt;
</pre>
<p>but this is not:</p>

<pre>  &lt;Author&gt;The &lt;Emphatic&gt;extremely illustrious&lt;/Emphatic&gt; Jean Siao&lt;/Author&gt;
</pre>
<p>In BoulderIO format, tags can contain other tags or text, but cannot contain a mixture of tags and text.</p> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>$stream = Boulder::XML-&gt;new(*IN,*OUT);</dt> 
 
<dt>$stream = Boulder::XML-&gt;new(-in=&gt;*IN, -out=&gt;*OUT, -tag=&gt;$tag, -delim=&gt;$delim, -strip=&gt;$strip)</dt> 
<dd><b>new()</b> creates a new Boulder::XML stream that can be read from or written to. All arguments are optional.  <pre> -in    Filehandle to read from. 
        If a file name is provided, will open the file.
        Defaults to the magic &lt;&gt; filehandle.
 -out   Filehandle to write to.  
        If a file name is provided, will open the file for writing.
        Defaults to STDOUT
 -tag   The top-level XML tag to consider as the Stone record.  Defaults
        to the first tag seen when reading from an XML file, or to 
        E&lt;lt&gt;StoneE&lt;gt&gt; when writing to an output stream without
        previously having read.
 -delim Delimiter to use for delimiting multiple Stone objects in an
        XML stream.
 -strip If true, automatically strips leading and trailing whitespace 
        from text contained within tags.
    </pre> </dd> 
<dt>$fh = Boulder::XML-&gt;newFh(*IN,*OUT);</dt> 
 
<dt>$fh = Boulder::XML-&gt;newFh(-in=&gt;*IN, -out=&gt;*OUT, -tag=&gt;$tag, -delim=&gt;$delim, -strip=&gt;$strip)</dt> 
<dd>The <b>newFh()</b> constructor creates a tied filehandle that can read and write Boulder::XML streams. Invoking &lt;&gt; on the filehandle will perform a <b>get()</b>, returning a Stone object. Calling <b>print()</b> on the filehandle will perform a <b>put()</b>, writing a Stone object to output in XML format.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>$stone = $stream-&gt;<b>get()</b></dt> 
 
<dt>$stream-&gt;put($stone)</dt> 
 
<dt>$done = $stream-&gt;done</dt> 
<dd>All these methods have the same semantics as the similar methods in Boulder::Stream, except that pass-through behavior doesn't apply.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lstein@cshl.org&gt;, Cold Spring Harbor Laboratory, Cold Spring Harbor, NY. This module can be used and distributed on the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Stream, Stone</p>
