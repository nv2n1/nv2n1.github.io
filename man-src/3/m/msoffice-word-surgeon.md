---
title: "MsOffice::Word::Surgeon(3)"
name: "msoffice-word-surgeon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon/"
description: "MsOffice::Word::Surgeon – tamper with the guts of Microsoft docx documents, with regexes"
---

<p>MsOffice::Word::Surgeon – tamper with the guts of Microsoft docx documents, with regexes</p> <h2>SYNOPSIS</h2>
<pre><code>  my $surgeon = MsOffice::Word::Surgeon-&gt;new(docx =&gt; $filename);
  # extract plain text
  my $main_text    = $surgeon-&gt;document-&gt;plain_text;
  my @header_texts = map {$surgeon-&gt;part($_)-&gt;plain_text} $surgeon-&gt;headers;
  # unlink fields
  $surgeon-&gt;document-&gt;unlink_fields;
  # reveal bookmarks
  $surgeon-&gt;document-&gt;reveal_bookmarks(color =&gt; 'cyan');
  # anonymize
  my %alias = ('Claudio MONTEVERDI' =&gt; 'A_____', 'Heinrich SCHÜTZ' =&gt; 'B_____');
  my $pattern = join "|", keys %alias;
  my $replacement_callback = sub {
    my %args =  @_;
    my $replacement = $surgeon-&gt;new_revision(to_delete  =&gt; $args{matched},
                                             to_insert  =&gt; $alias{$args{matched}},
                                             run        =&gt; $args{run},
                                             xml_before =&gt; $args{xml_before},
                                            );
    return $replacement;
  };
  $surgeon-&gt;all_parts_do(replace =&gt; qr[$pattern], $replacement_callback);
  # save the result
  $surgeon-&gt;overwrite; # or -&gt;save_as($new_filename);</code></pre><h2>DESCRIPTION</h2> <h3>Purpose</h3>
<p>This module supports a few operations for inspecting or modifying contents in Microsoft Word documents in '.docx' format -- therefore the name 'surgeon'. Since a surgeon does not give life, there is no support for creating fresh documents; if you have such needs, use one of the other packages listed in the &quot;SEE ALSO&quot; section -- or use the companion module MsOffice::Word::Template.</p>
<p>Some applications for this module are :</p>
<ul> <li>content extraction in plain text format;</li> <li>unlinking fields (equivalent of performing Ctrl-Shift-F9 on the whole document)</li> <li>adding markers at bookmark start and end positions</li> <li>regex replacements within text, for example for :</li>
</ul> <ul> <li>anonymization, i.e. replacement of names or addresses by aliases;</li> <li>templating, i.e. replacement of special markup by contents coming from a data tree (see also MsOffice::Word::Template).</li>
</ul> 
<ul> <li>insertion of generated images (for example barcodes) -- see &quot;images&quot; in MsOffice::Word::Surgeon::PackagePart;</li> <li>pretty-printing the internal XML structure.</li>
</ul> <h3>The &quot;.docx&quot; format</h3>
<p>The format of Microsoft &quot;.docx&quot; documents is described in &lt;http://www.ecma-international.org/publications/standards/Ecma-376.htm&gt; and &lt;http://officeopenxml.com/&gt;. An excellent introduction can be found at &lt;https://www.toptal.com/xml/an-informal-introduction-to-docx&gt;. Another precious source of documentation is &lt;http://officeopenxml.com/WPcontentOverview.php&gt;. Internally, a document is a zipped archive, where the member named &quot;word/document.xml&quot; stores the main document contents, in XML format.</p> <h3>Operating mode</h3>
<p>The present module does not parse all details of the whole XML structure because it only focuses on <i>text</i> nodes (those that contain literal text) and <i>run</i> nodes (those that contain text formatting properties). All remaining XML information, for example for representing sections, paragraphs, tables, etc., is stored as opaque XML fragments; these fragments are re-inserted at proper places when reassembling the whole document after having modified some text nodes.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $surgeon = MsOffice::Word::Surgeon-&gt;new(docx =&gt; $filename_or_filehandle);
  # or simply : -&gt;new($filename);
</pre>
<p>Builds a new surgeon instance, initialized with the contents of the given filename or filehandle.</p> <h3>Accessors</h3>
<p><i>docx</i></p>
<p>Path to the &quot;.docx&quot; file</p>
<p><i>zip</i></p>
<p>Instance of Archive::Zip associated with this file</p>
<p><i>parts</i></p>
<p>Hashref to MsOffice::Word::Surgeon::PackagePart objects, keyed by their part name in the ZIP file. There is always a 'document' part. Other parts may be headers, footers, footnotes or endnotes.</p>
<p><i>document</i></p>
<p>Shortcut to &quot;$surgeon-&gt;part('document')&quot; -- the MsOffice::Word::Surgeon::PackagePart object corresponding to the main document. See the &quot;PackagePart&quot; documentation for operations on part objects. Besides, the following operations are supported directly as methods to the $surgeon object and are automatically delegated to the &quot;document&quot; part : &quot;contents&quot;, &quot;original_contents&quot;, &quot;indented_contents&quot;, &quot;plain_text&quot;, &quot;replace&quot;.</p>
<p><i>headers</i></p>

<pre>  my @header_parts = $surgeon-&gt;headers;
</pre>
<p>Returns the ordered list of names of header members stored in the ZIP file.</p>
<p><i>footers</i></p>

<pre>  my @footer_parts = $surgeon-&gt;footers;
</pre>
<p>Returns the ordered list of names of footer members stored in the ZIP file.</p> <h3>Other methods</h3>
<p><i>part</i></p>

<pre>  my $part = $surgeon-&gt;part($part_name);
</pre>
<p>Returns the MsOffice::Word::Surgeon::PackagePart object corresponding to the given part name.</p>
<p><i>all_parts_do</i></p>

<pre>  my $result = $surgeon-&gt;all_parts_do($method_name =&gt; %args);
</pre>
<p>Calls the given method on all part objects. Results are accumulated in a hash, with part names as keys to the results. This is mostly used to invoke the &quot;replace&quot; in MsOffice::Word::Surgeon::PackagePart method, i.e.</p>

<pre>  $surgeon-&gt;all_parts_do(replace =&gt; qr[$pattern], $replacement_callback, %replacement_args);
</pre>
<p><i>xml_member</i></p>

<pre>  my $xml = $surgeon-&gt;xml_member($member_name); # reading
  # or
  $surgeon-&gt;xml_member($member_name, $new_xml); # writing
</pre>
<p>Reads or writes the given member name in the ZIP file, with utf8 decoding or encoding.</p>
<p><i>save_as</i></p>

<pre>  $surgeon-&gt;save_as($docx_file_or_filehandle);
</pre>
<p>Writes the ZIP archive into the given file or filehandle.</p>
<p><i>overwrite</i></p>

<pre>  $surgeon-&gt;overwrite;
</pre>
<p>Writes the updated ZIP archive into the initial file. If the initial &quot;docx&quot; was given as a filehandle, use the &quot;save_as&quot; method instead.</p>
<p><i>new_revision</i></p>

<pre>  my $xml = $surgeon-&gt;new_revision(
    to_delete   =&gt; $text_to_delete,
    to_insert   =&gt; $text_to_insert,
    author      =&gt; $author_string,
    date        =&gt; $date_string,
    run         =&gt; $run_object,
    xml_before  =&gt; $xml_string,
  );
</pre>
<p>This method is syntactic sugar for instantiating the MsOffice::Word::Surgeon::Revision class and returning XML markup for MsWord revisions (a.k.a. &quot;tracked changes&quot;) generated by that class. Users can then manually review those revisions within MsWord and accept or reject them. This is best used in collaboration with the &quot;replace&quot; method : the replacement callback can call &quot;$self-&gt;new_revision(...)&quot; to generate revision marks in the document.</p>
<p>Either &quot;to_delete&quot; or &quot;to_insert&quot; (or both) must be present. Other parameters are optional. The parameters are :</p>
<dl> 
<dt>to_delete</dt> 
<dd>The string of text to delete (usually this will be the &quot;matched&quot; argument passed to the replacement callback).</dd> 
<dt>to_insert</dt> 
<dd>The string of new text to insert.</dd> 
<dt>author</dt> 
<dd>A short string that will be displayed by MsWord as the &quot;author&quot; of this revision.</dd> 
<dt>date</dt> 
<dd>A date (and optional time) in ISO format that will be displayed by MsWord as the date of this revision. The current date and time will be used by default.</dd> 
<dt>run</dt> 
<dd>A reference to the MsOffice::Word::Surgeon::Run object surrounding this revision. The formatting properties of that run will be copied into the &quot;&lt;w:r&gt;&quot; nodes of the deleted and inserted text fragments.</dd> 
<dt>xml_before</dt> 
<dd>An optional XML fragment to be inserted before the &quot;&lt;w:t&gt;&quot; node of the inserted text</dd>
</dl> <h3>Operations on parts</h3>
<p>See the MsOffice::Word::Surgeon::PackagePart documentation for other operations on package parts, including operations on fields, bookmarks or images.</p> <h2>SEE ALSO</h2>
<p>The &lt;https://metacpan.org/pod/Document::OOXML&gt; distribution on CPAN also manipulates &quot;docx&quot; documents, but with another approach : internally it uses XML::LibXML and XPath expressions for manipulating XML nodes. The API has some intersections with the present module, but there are also some differences : &quot;Document::OOXML&quot; has more support for styling, while &quot;MsOffice::Word::Surgeon&quot; has more flexible mechanisms for replacing text fragments.</p>
<p>Other programming languages also have packages for dealing with &quot;docx&quot; documents; here are some references :</p>
<dl> 
<dt>&lt;https://docs.microsoft.com/en-us/office/open-xml/word-processing&gt;</dt> 
<dd>The C# Open XML SDK from Microsoft</dd> 
<dt>&lt;http://www.ericwhite.com/blog/open-xml-powertools-developer-center/&gt;</dt> 
<dd>Additional functionalities built on top of the XML SDK.</dd> 
<dt>&lt;https://poi.apache.org&gt;</dt> 
<dd>An open source Java library from the Apache foundation.</dd> 
<dt>&lt;https://www.docx4java.org/trac/docx4j&gt;</dt> 
<dd>Another open source Java library, competitor to Apache POI.</dd> 
<dt>&lt;https://phpword.readthedocs.io/en/latest/&gt;</dt> 
<dd>A PHP library dealing not only with Microsoft OOXML documents but also with OASIS and RTF formats.</dd> 
<dt>&lt;https://pypi.org/project/python-docx/&gt;</dt> 
<dd>A Python library, documented at &lt;https://python-docx.readthedocs.io/en/latest/&gt;.</dd>
</dl>
<p>As far as I can tell, most of these libraries provide objects and methods that closely reflect the complete XML structure : for example they have classes for paragraphs, styles, fonts, inline shapes, etc.</p>
<p>The present module is much simpler but also much more limited : it was optimised for dealing with the text contents and offers no support for presentation or paging features. However, it has the rare advantage of providing an API for regex substitutions within Word documents.</p>
<p>The MsOffice::Word::Template module relies on the present module, together with the Perl Template Toolkit, to implement a templating system for Word documents.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
