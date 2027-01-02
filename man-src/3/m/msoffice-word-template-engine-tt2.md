---
title: "MsOffice::Word::Template::Engine::TT2(3)"
name: "msoffice-word-template-engine-tt2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-template-engine-tt2/"
description: "MsOffice::Word::Template::Engine::TT2 – Word::Template engine based on the Template Toolkit"
---

<p>MsOffice::Word::Template::Engine::TT2 -- Word::Template engine based on the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>  my $template = MsOffice::Word::Template-&gt;new(docx         =&gt; $filename
                                               engine_class =&gt; 'TT2',
                                               engine_args  =&gt; \%args_for_TemplateToolkit,
                                               );
  my $new_doc  = $template-&gt;process(\%data);</code></pre><p>See the main synopsis in MsOffice::Word::Template.</p><h2>DESCRIPTION</h2>
<p>Implements a templating engine for MsOffice::Word::Template, based on the Template Toolkit.</p>
<p>Like in the regular Template Toolkit, directives like &quot;INSERT&quot;, &quot;INCLUDE&quot; or &quot;PROCESS&quot; can be used to load subtemplates from other MsWord files -- but the &quot;none&quot; filter must be added after the directive, as explained in &quot;ABOUT HTML ENTITIES&quot;.</p> <h2>AUTHORING NOTES SPECIFIC TO THE TEMPLATE TOOLKIT</h2>
<p>This chapter just gives a few hints for authoring Word templates with the Template Toolkit.</p>
<p>The examples below use [[double square brackets]] to indicate segments that should be highlighted in <b>green</b> within the Word template.</p> <h3>Bookmarks</h3>
<p>The template processor is instantiated with a predefined wrapper named &quot;bookmark&quot; for generating Word bookmarks. Here is an example:</p>

<pre>  Here is a paragraph with [[WRAPPER bookmark name=&quot;my_bookmark&quot;]]bookmarked text[[END]].
</pre>
<p>The &quot;name&quot; argument is automatically truncated to 40 characters, and non-alphanumeric characters are replaced by underscores, in order to comply with the limitations imposed by Word for bookmark names.</p> <h3>Internal hyperlinks</h3>
<p>Similarly, there is a predefined wrapper named &quot;link_to_bookmark&quot; for generating hyperlinks to bookmarks. Here is an example:</p>

<pre>  Click [[WRAPPER link_to_bookmark name=&quot;my_bookmark&quot; tooltip=&quot;tip top&quot;]]here[[END]].
</pre>
<p>The &quot;tooltip&quot; argument is optional.</p> <h3>Word fields</h3>
<p>A predefined block &quot;field&quot; generates XML markup for Word fields, like for example :</p>

<pre>  Today is [[PROCESS field code=&quot;DATE \\@ \&quot;h:mm am/pm, dddd, MMMM d\&quot;&quot;]]
</pre>
<p>Beware that quotes or backslashes must be escaped so that the Template Toolkit parser does not interpret these characters.</p>
<p>The list of Word field codes is documented at &lt;https://support.microsoft.com/en-us/office/list-of-field-codes-in-word-1ad6d91a-55a7-4a8d-b535-cf7888659a51&gt;.</p>
<p>When used as a wrapper, the &quot;field&quot; block generates a Word field with alternative text content, displayed before the field gets updated. For example :</p>

<pre>  [[WRAPPER field code=&quot;TOC \o \&quot;1-3\&quot; \h \z \u&quot;]]Table of contents - press F9 to update[[END]]
</pre>
<p>The same result can also be obtained by using it as a regular block with a &quot;content&quot; argument :</p>

<pre>  [[PROCESS field code=&quot;TOC \o \&quot;1-3\&quot; \h \z \u&quot; content=&quot;Table of contents - press F9 to update&quot;]]
</pre> <h3>barcodes</h3>
<p>The predefined block &quot;barcode&quot; generates a barcode image to replace a &quot;placeholder image&quot; already present in the template. This directive can appear anywhere in the document, it doesn't have to be next to the image location.</p>

<pre>  [[ PROCESS barcode type='QRCode' img='img_name' content=&quot;some text&quot; ]]
  # or, used as a wrapper
  [[ WRAPPER barcode type='QRCode' img='img_name']]some text[[ END ]]
</pre>
<p>Parameters to the &quot;barcode&quot; block are :</p>
<dl> 
<dt>type</dt> 
<dd>The type of barcode. The currently implemented types are &quot;Code128&quot; and &quot;QRCode&quot;.</dd> 
<dt>img</dt> 
<dd>The image unique identifier (corresponding to the <i>alternative text</i> of that image within the template).</dd> 
<dt>content</dt> 
<dd>numeric value or text string that will be encoded as barcode</dd> 
<dt>options</dt> 
<dd>a hashref of options that will be passed to the barcode generator. Currently only the &quot;Code128&quot; generator takes options; these are described in the Barcode::Code128 Perl module. For example :  <pre>  [[PROCESS barcode type=&quot;Code128&quot; img=&quot;my_image&quot; content=123456 options={border=&gt;4, padding=&gt;50}]]
    </pre> </dd>
</dl> <h3>ABOUT HTML ENTITIES</h3>
<p>This module uses Template::AutoFilter, a subclass of Template that adds automatically an 'html' filter to every templating directive, so that characters such as '&lt;' or '&amp;' are automatically encoded as HTML entities.</p>
<p>If this encoding behaviour is <i>not</i> appropriate, like for example if the directive is meant to directly produces OOXML markup, then the 'none' filter must be explicitly mentioned in order to prevent html filtering :</p>

<pre>  [[ PROCESS ooxml_producing_block(foo, bar) | none ]]
</pre>
<p>This is the case in particular when including XML fragments from other &quot;.docx&quot; documents through &quot;INSERT&quot;, &quot;INCLUDE&quot; or &quot;PROCESS&quot; directives : for example</p>

<pre>  [[ INCLUDE lib/fragments/some_other_doc.docx | none ]]
</pre> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2020-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
