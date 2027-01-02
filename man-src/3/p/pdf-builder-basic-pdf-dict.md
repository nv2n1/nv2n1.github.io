---
title: "PDF::Builder::Basic::PDF::Dict(3)"
name: "pdf-builder-basic-pdf-dict"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-dict/"
description: "PDF::Builder::Basic::PDF::Dict – PDF Dictionaries and Streams"
---

<p>PDF::Builder::Basic::PDF::Dict – PDF Dictionaries and Streams</p>
<p>Inherits from PDF::Builder::Basic::PDF::Objind</p> <h2>INSTANCE VARIABLES</h2>
<p>There are various special instance variables which are used to look after, particularly, streams. Each begins with a space:</p>
<dl> 
<dt>' stream'</dt> 
<dd>Holds the stream contents for output</dd> 
<dt>' streamfile'</dt> 
<dd>Holds the stream contents in an external file rather than in memory. This is not the same as a PDF file stream. The data is stored in its unfiltered form.</dd> 
<dt>' streamloc'</dt> 
<dd>If both ' stream' and ' streamfile' are empty, this indicates where in the source PDF the stream starts.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>    $d = PDF::Builder::Basic::PDF-&gt;new()
</pre>

<p>Creates a new instance of a dictionary. The usual practice is to call PDFDict() instead.</p> <h3>type</h3>
<pre>    $type = $d-&gt;type($type)
</pre>

<p>Get/Set the standard Type key. It can be passed, and will return, a text value rather than a Name object.</p> <h3>filter</h3>
<pre>    @filters = $d-&gt;filter(@filters)
</pre>

<p>Get/Set one or more filters being used by the optional stream attached to the dictionary.</p> <h3>outobjdeep</h3>
<pre>    $d-&gt;outobjdeep($fh, $pdf)
</pre>

<p>Outputs the contents of the dictionary to a PDF file. This is a recursive call.</p><p>It also outputs a stream if the dictionary has a stream element. If this occurs then this method will calculate the length of the stream and insert it into the stream's dictionary.</p> <h3>read_stream</h3>
<pre>    $d-&gt;read_stream($force_memory)
</pre>

<p>Reads in a stream from a PDF file. If the stream is greater than &quot;PDF::Dict::mincache&quot; (defaults to 32768) bytes to be stored, then the default action is to create a file for it somewhere and to use that file as a data cache. If $force_memory is set, this caching will not occur and the data will all be stored in the $self-&gt;{' stream'} variable.</p> <h3>val</h3>
<pre>    $d-&gt;val()
</pre>

<p>Returns the dictionary, which is itself.</p>
