---
title: "Text::PDF::Dict(3)"
name: "text-pdf-dict"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-dict/"
description: "Text::PDF::Dict – PDF Dictionaries and Streams. Inherits from PDF::Objind"
---

<p>Text::PDF::Dict – PDF Dictionaries and Streams. Inherits from PDF::Objind</p> <h2>INSTANCE VARIABLES</h2>
<p>There are various special instance variables which are used to look after, particularly, streams. Each begins with a space:</p>
<dl> 
<dt>stream</dt> 
<dd>Holds the stream contents for output</dd> 
<dt>streamfile</dt> 
<dd>Holds the stream contents in an external file rather than in memory. This is not the same as a PDF file stream. The data is stored in its unfiltered form.</dd> 
<dt>streamloc</dt> 
<dd>If both ' stream' and ' streamfile' are empty, this indicates where in the source PDF the stream starts.</dd>
</dl> <h2>METHODS</h2> <h3>$d-&gt;outobjdeep($fh)</h3>
<p>Outputs the contents of the dictionary to a PDF file. This is a recursive call.</p>
<p>It also outputs a stream if the dictionary has a stream element. If this occurs then this method will calculate the length of the stream and insert it into the stream's dictionary.</p> <h3>$d-&gt;read_stream($force_memory)</h3>
<p>Reads in a stream from a PDF file. If the stream is greater than &quot;PDF::Dict::mincache&quot; (defaults to 32768) bytes to be stored, then the default action is to create a file for it somewhere and to use that file as a data cache. If $force_memory is set, this caching will not occur and the data will all be stored in the $self-&gt;{' stream'} variable.</p> <h3>$d-&gt;val</h3>
<p>Returns the dictionary, which is itself.</p> <h3>$d-&gt;copy($inpdf, $res, $unique, $outpdf, %opts)</h3>
<p>Copies an object. See <b>Text::PDF::Objind::Copy()</b> for details</p>
