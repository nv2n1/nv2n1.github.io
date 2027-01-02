---
title: "XML::TMX::Writer(3)"
name: "xml-tmx-writer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-tmx-writer/"
description: "XML::TMX::Writer – Perl extension for writing TMX files"
---

<p>XML::TMX::Writer – Perl extension for writing TMX files</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   use XML::TMX::Writer;
   my $tmx = XML::TMX::Writer-&gt;new();
   $tmx-&gt;start_tmx(id =&gt; 'paulojjs');
   $tmx-&gt;add_tu('en' =&gt; 'some text', 'pt' =&gt; 'algum texto');
   $tmx-&gt;add_tu('en' =&gt; 'some text', 
                'pt' =&gt; 'algum texto',
                 -note =&gt; [32, 34 ],
                 -prop =&gt; { q =&gt; 23,
                           aut =&gt; "jj"}
               );
   $tmx-&gt;end_tmx();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple way for writing TMX files.</p> <h2>METHODS</h2>
<p>The following methods are available:</p> <h3>new</h3>
<pre>  $tmx = new XML::TMX::Writer();
</pre>
<p>Creates a new XML::TMX::Writer object</p> <h3>start_tmx</h3>
<pre>  $tmx-&gt;start_tmx(-output =&gt; 'some_file.tmx');
</pre>
<p>Begins a TMX file. Several options are available:</p>
<dl> 
<dt>-output</dt> 
<dd>Output of the TMX, if none is defined stdout is used by default.</dd> 
<dt>tool</dt> 
<dd>Tool used to create the TMX. Defaults to 'XML::TMX::Writer'</dd> 
<dt>toolversion</dt> 
<dd>Some version identification of the tool used to create the TMX. Defaults to the current module version</dd> 
<dt>segtype</dt> 
<dd>Segment type used in the <i>&lt;tu&gt;</i> elements. Possible values are <i>block</i>, <i>paragraph</i>, <i>sentence</i> and <i>phrase</i>. Defaults to <i>sentence</i>.</dd> 
<dt>srctmf</dt> 
<dd>Specifies the format of the translation memory file from which the TMX document or segment thereof have been generated.</dd> 
<dt>adminlang</dt> 
<dd>Specifies the default language for the administrative and informative elements <i>&lt;note&gt;</i> and <i>&lt;prop&gt;</i>.</dd> 
<dt>srclang</dt> 
<dd>Specifies the language of the source text. If a <i>&lt;tu&gt;</i> element does not have a srclang attribute specified, it uses the one defined in the <i>&lt;header&gt;</i> element. Defaults to <i>*all*</i>.</dd> 
<dt>datatype</dt> 
<dd>Specifies the type of data contained in the element. Depending on that type, you may apply different processes to the data. <p>The recommended values for the datatype attribute are as follow (this list is not exhaustive):</p> </dd>
</dl> <dl> 
<dt>unknown</dt> 
<dd>undefined</dd> 
<dt>alptext</dt> 
<dd>WinJoust data</dd> 
<dt>cdf</dt> 
<dd>Channel Definition Format</dd> 
<dt>cmx</dt> 
<dd>Corel CMX Format</dd> 
<dt>cpp</dt> 
<dd>C and C++ style text</dd> 
<dt>hptag</dt> 
<dd>HP-Tag</dd> 
<dt>html</dt> 
<dd>HTML, DHTML, etc</dd> 
<dt>interleaf</dt> 
<dd>Interleaf documents</dd> 
<dt>ipf</dt> 
<dd>IPF/BookMaster</dd> 
<dt>java</dt> 
<dd>Java, source and property files</dd> 
<dt>javascript</dt> 
<dd>JavaScript, ECMAScript scripts</dd> 
<dt>lisp</dt> 
<dd>Lisp</dd> 
<dt>mif</dt> 
<dd>Framemaker MIF, MML, etc</dd> 
<dt>opentag</dt> 
<dd>OpenTag data</dd> 
<dt>pascal</dt> 
<dd>Pascal, Delphi style text</dd> 
<dt>plaintext</dt> 
<dd>Plain text (default)</dd> 
<dt>pm</dt> 
<dd>PageMaker</dd> 
<dt>rtf</dt> 
<dd>Rich Text Format</dd> 
<dt>sgml</dt> 
<dd>SGML</dd> 
<dt>stf-f</dt> 
<dd>S-Tagger for FrameMaker</dd> 
<dt>stf-i</dt> 
<dd>S-Tagger for Interleaf</dd> 
<dt>transit</dt> 
<dd>Transit data</dd> 
<dt>vbscript</dt> 
<dd>Visual Basic scripts</dd> 
<dt>winres</dt> 
<dd>Windows resources from RC, DLL, EXE</dd> 
<dt>xml</dt> 
<dd>XML</dd> 
<dt>xptag</dt> 
<dd>Quark XPressTag</dd>
</dl> 
<dl> 
<dt>srcencoding</dt> 
<dd>All TMX documents are in Unicode. However, it is sometimes useful to know what code set was used to encode text that was converted to Unicode for purposes of interchange. This option specifies the original or preferred code set of the data of the element in case it is to be re-encoded in a non-Unicode code set. Defaults to none.</dd> 
<dt>id</dt> 
<dd>Specifies the identifier of the user who created the element. Defaults to none.</dd> 
<dt>-note</dt> 
<dd>A reference to a list of notes to be added in the header.</dd> 
<dt>-prop</dt> 
<dd>A reference fo a hash of properties to be added in the header. Keys are used as the &quot;type&quot; attribute, value as the tag contents.</dd>
</dl> <h3>add_tu</h3>
<pre>  $tmx-&gt;add_tu(srclang =&gt; LANG1, LANG1 =&gt; 'text1', LANG2 =&gt; 'text2');
  $tmx-&gt;add_tu(srclang =&gt; LANG1, 
               LANG1 =&gt; 'text1', 
               LANG2 =&gt; 'text2',
               -note =&gt; [&quot;value1&quot;,  ## notes
                        &quot;value2&quot;],
               -prop =&gt; { type1 =&gt; [&quot;value1&quot;,&quot;value&quot;], #multiple values
                          _ =&gt; 'value2',  # anonymound properties
                         typen =&gt; [&quot;valuen&quot;],}
              );
</pre>
<p>Adds a translation unit to the TMX file. Several optional labels can be specified:</p>
<dl> 
<dt>id</dt> 
<dd>Specifies an identifier for the <i>&lt;tu&gt;</i> element. Its value is not defined by the standard (it could be unique or not, numeric or alphanumeric, etc.).</dd> 
<dt>srcencoding</dt> 
<dd>Same meaning as told in <b>start_tmx</b> method.</dd> 
<dt>datatype</dt> 
<dd>Same meaning as told in <b>start_tmx</b> method.</dd> 
<dt>segtype</dt> 
<dd>Same meaning as told in <b>start_tmx</b> method.</dd> 
<dt>srclang</dt> 
<dd>Same meaning as told in <b>start_tmx</b> method.</dd>
</dl> <h3>end_tmx</h3>
<pre>  $tmx-&gt;end_tmx();
</pre>
<p>Ends the TMX file, closing file handles if necessary.</p> <h2>SEE ALSO</h2>
<p>TMX Specification &lt;https://www.gala-global.org/oscarStandards/tmx/tmx14b.html&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Paulo Jorge Jesus Silva, &lt;paulojjs@bragatel.pt&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
