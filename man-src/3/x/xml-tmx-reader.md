---
title: "XML::TMX::Reader(3)"
name: "xml-tmx-reader"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-tmx-reader/"
description: "XML::TMX::Reader – Perl extension for reading TMX files"
---

<p>XML::TMX::Reader – Perl extension for reading TMX files</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   use XML::TMX::Reader;
   my $reader = XML::TMX::Reader-&gt;new( $filename );
   $reader -&gt; for_tu( sub {
       my $tu = shift;
       #blah blah blah
   });
   @used_languages = $reader-&gt;languages;
   $reader-&gt;to_html()</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple way for reading TMX files.</p> <h2>METHODS</h2>
<p>The following methods are available:</p> <h3>&quot;new&quot;</h3>
<p>This method creates a new XML::TMX::Reader object. This process checks for the existence of the file and extracts some meta-information from the TMX header;</p>

<pre>  my $reader = XML::TMX::Reader-&gt;new(&quot;my.tmx&quot;);
</pre> <h3>&quot;ignore_markup&quot;</h3>
<p>This method is used to set the flag to ignore (or not) markup inside translation unit segments. The default is to ignore those markup.</p>
<p>If called without parameters, it sets the flag to ignore the markup. If you don't want to do that, use</p>

<pre>  $reader-&gt;ignore_markup(0);
</pre> <h3>&quot;languages&quot;</h3>
<p>This method returns the languages being used on the specified translation memory. Note that the module does not check for language code correctness or existence.</p> <h3>&quot;for_tu&quot;</h3>
<p>Use &quot;for_tu&quot; to process all translation units from a TMX file. This version iterates for all tu (one at the time)</p>
<p>The configuration hash is a reference to a Perl hash. At the moment these are valid options:</p>
<dl> 
<dt>&quot;-verbose&quot;</dt> 
<dd>Set this option to a true value and a counter of the number of processed translation units will be printed to stderr.</dd> 
<dt>&quot;-output&quot; | &quot;output&quot;</dt> 
<dd>Filename to output the changed TMX to. Note that if you use this option, your function should return a hash reference where keys are language names, and values their respective translation.</dd> 
<dt>&quot;gen_tu&quot;</dt> 
<dd>Write at most &quot;gen_tu&quot; TUs</dd> 
<dt>&quot;proc_tu&quot;</dt> 
<dd>Process at most &quot;proc_tu&quot; TUs</dd> 
<dt>&quot;patt&quot;</dt> 
<dd>Only process TU that match &quot;patt&quot;.</dd> 
<dt>&quot;-raw&quot;</dt> 
<dd>Pass the XML directly to the method instead of parsing it.</dd> 
<dt>&quot;-verbatim&quot;</dt> 
<dd>Use segment contents verbatim, without any normalization.</dd> 
<dt>&quot;-prop&quot;</dt> 
<dd>A hashref of properties to be <b>added</b> to the TMX header block.</dd> 
<dt>&quot;-note&quot;</dt> 
<dd>An arrayref of notes to be <b>added</b> to the TMX header block.</dd> 
<dt>&quot;-header&quot;</dt> 
<dd>A boolean value. If set to true, the heading tags (and closing tag) of the TMX file are written. Otherwise, only the translation unit tags are written.</dd>
</dl>
<p>The function will receive two arguments:</p>
<ul> <li>a reference to a hash which maps: <p>the language codes to the respective translation unit segment;</p> <p>a special key &quot;-prop&quot; that maps property names to properties;</p> <p>a special key &quot;-note&quot; that maps to a list of notes.</p> </li> <li>a reference to a hash which contains the attributes for those translation unit tag;</li>
</ul>
<p>If you want to process the TMX and return it again, your function should return an hash reference where keys are the languages, and values their respective translation.</p> <h3>&quot;to_html&quot;</h3>
<p>Use this method to create a nice HTML file with the translation memories. Notice that this method is not finished yet, and relies on some images, on some specific locations.</p> <h3>&quot;for_tu2&quot;</h3>
<p>deprecated. use &quot;for_tu&quot;</p> <h2>SEE ALSO</h2>
<p><b>XML::Writer</b>(3), TMX Specification &lt;https://www.gala-global.org/oscarStandards/tmx/tmx14b.html&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Paulo Jorge Jesus Silva, &lt;paulojjs@bragatel.pt&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
