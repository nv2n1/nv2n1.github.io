---
title: "MsOffice::Word::Template(3)"
name: "msoffice-word-template"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-template/"
description: "MsOffice::Word::Template – generate Microsoft Word documents from Word templates"
---

<p>MsOffice::Word::Template – generate Microsoft Word documents from Word templates</p> <h2>SYNOPSIS</h2>
<pre><code>  my $template = MsOffice::Word::Template-&gt;new($filename);
  my $new_doc  = $template-&gt;process(\%data);
  $new_doc-&gt;save_as($path_for_new_doc);</code></pre><h2>DESCRIPTION</h2> <h3>Purpose</h3>
<p>This module treats a Microsoft Word document as a template for generating other documents. The idea is similar to the &quot;mail merge&quot; functionality in Word, but with much richer possibilities. The whole power of a Perl templating engine can be exploited, for example for</p>
<ul> <li>dealing with complex, nested datastructures</li> <li>using control directives for loops, conditionals, subroutines, etc.</li> <li>defining custom data processing functions or macros</li>
</ul>
<p>Template authors just use basic highlighing in MsWord to mark the templating directives :</p>
<ul> <li>fragments highlighted in <b>yelllow</b> are interpreted as <i>data</i> directives, i.e. the template result will be inserted at that point in the document, keeping the current formatting properties (bold, italic, font, etc.).</li> <li>fragments highlighted in <b>green</b> are interpreted as <i>control</i> directives that do not directly generate content, like loops, conditionals, etc. Paragraphs or table rows around such directives are dismissed, in order to avoid empty paragraphs or empty rows in the resulting document.</li>
</ul>
<p>The syntax of data and control directives depends on the backend templating engine. The default engine is the Perl Template Toolkit; other engines can be specified as subclasses -- see the &quot;TEMPLATE ENGINE&quot; section below.</p> <h3>Status</h3>
<p>This distribution is a major refactoring of the first version, together with a refactoring of MsOffice::Word::Surgeon. New features include support for headers and footers, for metadata and for image insertion. The internal object-oriented structure has been redesigned.</p>
<p>This module has been used successfully for a pilot project in my organization, generating quite complex documents from deeply nested datastructures. However it has not been used yet at large scale in production, so it is quite likely that some youth defects may still be discovered. If you use this module, please keep me informed of your difficulties, tricks, suggestions, etc.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $template = MsOffice::Word::Template-&gt;new($docx);
  # or : my $template = MsOffice::Word::Template-&gt;new($surgeon);   # an instance of MsOffice::Word::Surgeon
  # or : my $template = MsOffice::Word::Template-&gt;new(docx =&gt; $docx, %options);
</pre>
<p>In its simplest form, the constructor takes a single argument which is either a string (path to a <i>docx</i> document), or an instance of MsOffice::Word::Surgeon. Otherwise the constructor takes a list of named parameters, which can be</p>
<dl> 
<dt>docx</dt> 
<dd>path to a MsWord document in <i>docx</i> format. This will automatically create an instance of MsOffice::Word::Surgeon and pass it to the constructor through the &quot;surgeon&quot; keyword.</dd> 
<dt>surgeon</dt> 
<dd>an instance of MsOffice::Word::Surgeon. This is a mandatory parameter, either directly through the &quot;surgeon&quot; keyword, or indirectly through the &quot;docx&quot; keyword.</dd> 
<dt>data_color</dt> 
<dd>the Word highlight color for marking data directives (default : yellow)</dd> 
<dt>control_color</dt> 
<dd>the Word highlight color for marking control directives (default : green). Such directives should produce no content. They are treated outside of the regular text flow.</dd> 
<dt>part_names</dt> 
<dd>an arrayref to the list of package parts to be processed as templates within the &quot;.docx&quot; ZIP archive. The default list is the main document (&quot;document.xml&quot;), together with all headers and footers found in the ZIP archive.</dd> 
<dt>property_files</dt> 
<dd>an arrayref to the list of property files (i.e. metadata) to be processed as templates within the &quot;.docx&quot; ZIP archive. For historical reasons, MsWord has three different XML files for storing document properties : &quot;core.xml&quot;, &quot;app.xml&quot; and &quot;custom.xml&quot; : the default list contains those three files. Supply an empty list if you don't want any document property to be processed.</dd>
</dl>
<p>In addition to the attributes above, other attributes can be passed to the constructor for specifying a templating engine different from the default Perl Template Toolkit. These are described in section &quot;TEMPLATE ENGINE&quot; below.</p> <h3>process</h3>
<pre>  my $new_doc = $template-&gt;process(\%data);
  $new_doc-&gt;save_as($path_for_new_doc);
</pre>
<p>Processes the template on a given data tree, and returns a new document (actually, a new instance of MsOffice::Word::Surgeon). That document can then be saved using &quot;save_as&quot; in MsOffice::Word::Surgeon.</p> <h2>AUTHORING TEMPLATES</h2> <h3>Textual content</h3>
<p>A template is just a regular Word document, in which the highlighted fragments represent templating directives.</p>
<p>The data directives, i.e. the &quot;holes&quot; to be filled must be highlighted in <b>yellow</b>. Such zones must contain the names of variables to fill the holes. If the template engine supports it, names of variables can be paths into a complex datastructure, with dots separating the levels, like &quot;foo.3.bar.-1&quot; -- see &quot;GET&quot; in Template::Manual::Directive and Template::Manual::Variables if you are using the Template Toolkit.</p>
<p>Control directives like &quot;IF&quot;, &quot;FOREACH&quot;, etc. must be highlighted in <b>green</b>. When seeing a green zone, the system will remove XML markup for the surrounding text and run nodes. If the directive is the only content of the paragraph, then the paragraph node is also removed. If this occurs within the first cell of a table row, the markup for that row is also removed. This mechanism ensures that the final result will not contain empty paragraphs or empty rows at places corresponding to control directives.</p>
<p>In consequence of this distinction between yellow and green highlights, templating zones cannot mix data directives with control directives : a data directive within a green zone would generate output outside of the regular XML flow (paragraph nodes, run nodes and text nodes), and therefore MsWord would generate an error when trying to open such content. There is a workaround, however : data directives within a green zone will work if they <i>also generate the appropriate markup</i> for paragraph nodes, run nodes and text nodes.</p>
<p>To highlight using LibreOffice, set the Character Highlighting to Export As &quot;Highlighting&quot; instead of the default &quot;Shading&quot;. See https://help.libreoffice.org/7.5/en-US/text/shared/optionen/01130200.html.</p>
<p>See also MsOffice::Word::Template::Engine::TT2 for additional advice on authoring templates based on the Template Toolkit.</p> <h3>Images</h3>
<p>Insertion of generated images such as barcodes is done in two steps:</p>
<ul> <li>the template must contain a <i>placeholder image</i> : this is an arbitrary image, positioned within the document through usual MsWord commands, including alignment instructions, border, etc. That image must be given an <i>alternative text</i> -- see https://support.microsoft.com/en-us/office/add-alternative-text-to-a-shape-picture-chart-smartart-graphic-or-other-object-44989b2a-903c-4d9a-b742-6a75b451c669). That text will be used as a unique identifier for the image.</li> <li>somewhere in the document (it doesn't matter where), a directive must replace the placeholder image by a generated image. For example for a barcode, the TT2 directive looks like :  <pre>  [[ PROCESS barcode type=&quot;QRCode&quot; img=&quot;my_image_name&quot; content=&quot;some value for the QR code&quot; ]]
    </pre> <p>See &quot;barcodes&quot; in MsOffice::Word::Template::Engine::TT2 for details. The source code can be used as an example of how to implement other image generating blocks.</p> </li>
</ul> <h3>Metadata (also known as &quot;document properties&quot; in MsWord parlance)</h3>
<p>MsWord documents store metadata, also called &quot;document properties&quot;. Each property has a name and a value. A number of property names are builtin, like 'author' or 'description'; other custom properties can be defined. Properties are edited from the MsWord &quot;Backstage view&quot; (the screen displayed after a click on the File tab).</p>
<p>For feeding values into document properties, just use the regular syntax of the templating engine. For example with the default Template Toolkit engine, directives are enclosed in '[% ' and ' %]'; so you can write</p>

<pre>  [% path.to.subject.data %]
</pre>
<p>within the 'subject' property of the MsWord template, and the resulting document will have its subject filled with the given data path.</p>
<p>Obviously, the reason for this different mechanism is that MsWord has no support for highlighting contents in property values.</p>
<p>Unfortunately, this mechanism only works for document properties of type 'string'. MsWord would not allow specific templating syntax within fields of type boolean, number or date.</p> <h2>TEMPLATE ENGINE</h2>
<p>This module invokes a backend <i>templating engine</i> for interpreting the template directives. The default engine is MsOffice::Word::Template::Engine::TT2, built on top of Template Toolkit. Another engine supplied in this distribution is MsOffice::Word::Template::Engine::Mustache, mostly as an example. To implement another engine, just subclass MsOffice::Word::Template::Engine.</p>
<p>To use an engine different from the default, the following arguments must be supplied to the &quot;new&quot; method :</p>
<dl> 
<dt>engine_class</dt> 
<dd>The name of the engine class. If the class sits within the MsOffice::Word::Template::Engine namespace, just the suffix is sufficient; otherwise, specify the fully qualified class name.</dd> 
<dt>engine_args</dt> 
<dd>An optional list of parameters that may be used for initializing the engine</dd>
</dl>
<p>After initialization the engine will receive a &quot;compile_template&quot; method call for each part in the &quot;.docx&quot; package. The default parts to be handled are the main document body (&quot;document.xml&quot;), and all headers and footers. A different list of package parts can be supplied through the &quot;part_names&quot; argument to the constructor.</p>
<p>In addition to the package parts, templates are also compiled for the <i>property</i> files that contain metadata such as author name, subject, description, etc. The list of files can be controlled through the &quot;property_files&quot; argument to the constructor.</p>
<p>When processing templates, the engine must make sure that ampersand characters and angle brackets are automatically replaced by the corresponding HTML entities (otherwise the resulting XML would be incorrect and could not be opened by Microsoft Word). The Mustache engine does this automatically. The Template Toolkit engine would normally require to explicitly add an &quot;html&quot; filter at each directive :</p>

<pre>  [% foo.bar | html %]
</pre>
<p>but thanks to the Template::AutoFilter module, this is performed automatically.</p> <h2>TROUBLESHOOTING</h2>
<p>If a document generated by this module cannot open in Word, it is probably because the XML generated by your template is not equilibrated and therefore not valid. For example a template like this :</p>

<pre>  This paragraph [[ IF condition ]]
     may have problems
  [[END]]
</pre>
<p>is likely to generate incorrect XML, because the IF statement starts in the middle of a paragraph and closes at a different paragraph -- therefore when the <i>condition</i> evaluates to false, the XML tag for closing the initial paragraph will be missing.</p>
<p>Compound directives like IF .. END, FOREACH .. END, TRY .. CATCH .. END should therefore be equilibrated, either all within the same paragraph, or each directive on a separate paragraph. Examples like this should be successful :</p>

<pre>  This paragraph [[ IF condition ]]has an optional part[[ ELSE ]]or an alternative[[ END ]].
  
  [[ SWITCH result ]]
  [[ CASE 123 ]]
     Not a big deal.
  [[ CASE 789 ]]
     You won the lottery.
  [[ END ]]
</pre> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2020-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 304:</dt> 
<dd>alternative text 'https://help.libreoffice.org/7.5/en-US/text/shared/optionen/01130200.html' contains non-escaped | or /</dd> 
<dt>Around line 320:</dt> 
<dd>alternative text 'https://support.microsoft.com/en-us/office/add-alternative-text-to-a-shape-picture-chart-smartart-graphic-or-other-object-44989b2a-903c-4d9a-b742-6a75b451c669' contains non-escaped | or /</dd>
</dl>
