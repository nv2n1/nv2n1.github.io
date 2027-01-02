---
title: "PDF::Builder(3)"
name: "pdf-builder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder/"
description: "PDF::Builder – Facilitates the creation and modification of PDF files"
---

<p>PDF::Builder – Facilitates the creation and modification of PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>    use PDF::Builder;
    # Create a blank PDF file
    $pdf = PDF::Builder-&gt;new();
    # Open an existing PDF file
    $pdf = PDF::Builder-&gt;open('some.pdf');
    # Add a blank page
    $page = $pdf-&gt;page();
    # Retrieve an existing page
    $page = $pdf-&gt;open_page($page_number);
    # Set the page size
    $page-&gt;size('Letter');  # or mediabox('Letter')
    # Add a built-in font to the PDF
    $font = $pdf-&gt;font('Helvetica-Bold'); # or corefont('Helvetica-Bold')
    # Add an external TrueType (TTF) font to the PDF
    $font = $pdf-&gt;font('/path/to/font.ttf');  # or ttfont() in this case
    # Add some text to the page
    $text = $page-&gt;text();
    $text-&gt;font($font, 20);
    $text-&gt;position(200, 700);  # or translate()
    $text-&gt;text('Hello World!');
    # Save the PDF
    $pdf-&gt;saveas('/path/to/new.pdf');</code></pre><h2>SOME SPECIAL NOTES</h2>
<p>See the file README.md (in downloadable package and on CPAN) for a summary of prerequisites and tools needed to install PDF::Builder, both mandatory and optional.</p> <h3>SOFTWARE DEVELOPMENT KIT</h3>
<p>There are four levels of involvement with PDF::Builder. Depending on what you want to do, different kinds of installs are recommended. See &quot;Software Development Kit&quot; in PDF::Builder::Docs for suggestions.</p> <h3>OPTIONAL LIBRARIES</h3>
<p>PDF::Builder can make use of some optional libraries, which are not <i>required</i> for a successful installation, but improve speed and capabilities. See &quot;Optional Libraries&quot; in PDF::Builder::Docs for more information.</p> <h3>STRINGS (CHARACTER TEXT)</h3>
<p>There are some things you should know about character encoding (for text), before you dive in to coding. Please go to &quot;Strings (Character Text)&quot; in PDF::Builder::Docs and have a read.</p> <h3>RENDERING ORDER</h3>
<p>Invoking &quot;text&quot; and &quot;graphics&quot; methods can lead to unexpected results (a different ordering of output than intended). See &quot;Rendering Order&quot; in PDF::Builder::Docs for more information.</p> <h3>PDF VERSIONS SUPPORTED</h3>
<p>PDF::Builder is mostly PDF 1.4-compliant, but there <i>are</i> complications you should be aware of. Please read &quot;PDF Versions Supported&quot; in PDF::Builder::Docs for details.</p> <h3>SUPPORTED PERL VERSIONS (BACKWARDS COMPATIBILITY GOALS)</h3>
<p>PDF::Builder intends to support all major Perl versions that were released in the past six years, plus one, in order to continue working for the life of most long-term-stable (LTS) server distributions. See &quot;Supported Perl Versions&quot; in PDF::Builder::Docs for more information, including expected cutoff dates for Perl versions.</p> <h3>KNOWN ISSUES</h3>
<p>This module does not work with Perl's -l command-line switch.</p>
<p>There is a file INFO/KNOWN_INCOMP which lists known incompatibilities with PDF::API2, in case you're thinking of porting over something from that world, or have experience there and want to try PDF::Builder. There is also a file INFO/DEPRECATED, which lists things which are planned to be removed at some point.</p> <h3>HISTORY</h3>
<p>The history of PDF::Builder is a complex and exciting saga... OK, it may be mildly interesting. Have a look at &quot;History&quot; in PDF::Builder::Docs section.</p> <h3>AUTHOR</h3>
<p>PDF::API2 was originally written by Alfred Reibenschuh. See the HISTORY section for more information.</p>
<p>It was maintained by Steve Simms, who is still contributing new code to it (which often ends up in PDF::Builder).</p>
<p>PDF::Builder is currently being maintained by Phil M. Perry.</p> <h3>SUPPORT</h3>
<p>The full source is on https://github.com/PhilterPaper/Perl-PDF-Builder.</p>
<p>The release distribution is on CPAN: https://metacpan.org/pod/PDF::Builder.</p>
<p>A formatted copy of the documentation (POD) may be found online, for your convenience, at https://www.catskilltech.com/Documentation/PDF/Builder.html.</p>
<p>Copies of most of the output of &quot;examples/&quot; sample programs may be found online at https://www.catskilltech.com/Examples/PDF/Builder.html.</p>
<p>Bug reports are on https://github.com/PhilterPaper/Perl-PDF-Builder/issues?q=is%3Aissue+sort%3Aupdated-desc (with &quot;bug&quot; label), feature requests have an &quot;enhancement&quot; label, and general discussions (architecture, roadmap, etc.) have a &quot;general discussion&quot; label.</p>
<p>Do <b>not</b> under <i>any</i> circumstances open a PR (Pull Request) to report a bug. That's <b>not</b> what a PR is for, and is a waste of both your and our time and effort. Open a regular ticket (issue), and attach a Perl (.pl) program illustrating the problem, if possible. If you believe that you have a program patch, and offer to share it as a PR, we may give the go-ahead. Unsolicited PRs may be closed without further action.</p> <h3>LICENSE</h3>
<p>This software is Copyright (c) 2017-2025 by Phil M. Perry.</p>
<p>This is free software, licensed under:</p>
<p>The GNU Lesser General Public License (LGPL) Version 2.1, February 1999</p>

<pre>  (The master copy of this license lives on the GNU website.)
  (A copy is provided in the INFO/LICENSE file for your convenience.)
</pre>
<p>This section of Builder.pm is intended only as a very brief summary of the license; please consider INFO/LICENSE to be the controlling version, if there is any conflict or ambiguity between the two.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License, as published by the Free Software Foundation, either version 2.1 of the License, or (at your option) any later version of this license.</p>
<p>NOTE: there are several files in this distribution which were incorporated from outside sources and carry different licenses. If a file states that it is under a license different than LGPL 2.1, that license and its terms will apply to that file, and not LGPL 2.1.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p> <h2>GENERAL PURPOSE METHODS</h2> <h3>new</h3>
<pre>    $pdf = PDF::Builder-&gt;new(%opts)
</pre>

<p>Creates a new PDF object.</p><p><b>Options</b></p> <dl> 
<dt>file</dt> 
<dd>If you will be saving it as a file and already know the filename, you can give the 'file' option to minimize possible memory requirements later on (the file is opened immediately for writing, rather than waiting until the &quot;save&quot;). The &quot;file&quot; may also be a filehandle.</dd> 
<dt>compress</dt> 
<dd>The 'compress' option can be given to specify stream compression: default is 'flate', 'none' (or 0) is no compression. No other compression methods are currently supported.</dd> 
<dt>outver</dt> 
<dd>The 'outver' option defaults to 1.4 as the output PDF version and the highest allowed feature version (attempts to use anything higher will give a warning). If an existing PDF with a higher version is read in, &quot;outver&quot; will be increased to that version, with a warning.</dd> 
<dt>msgver</dt> 
<dd>The 'msgver' option value of 1 (default) gives a warning message if the 'outver' PDF level has to be bumped up due to either a higher PDF level file being read in, or a higher level feature was requested. A value of 0 suppresses the warning message.</dd> 
<dt>diaglevel</dt> 
<dd>The 'diaglevel' option can be given to specify the level of diagnostics given by <b>IntegrityCheck()</b>. The default is level 2 (errors and warnings). See &quot;IntegrityCheck&quot; in PDF::Builder::Docs for more information.</dd>
</dl>
<p><b>Example:</b></p>

<pre>    $pdf = PDF::Builder-&gt;new();
    ...
    print $pdf-&gt;to_string();
    $pdf = PDF::Builder-&gt;new(compress =&gt; 'none');
    # equivalent to $pdf-&gt;{'forcecompress'} = 'none'; (or older, 0)
    $pdf = PDF::Builder-&gt;new();
    ...
    $pdf-&gt;saveas('our/new.pdf');
    $pdf = PDF::Builder-&gt;new(file =&gt; 'our/new.pdf');
    ...
    $pdf-&gt;save();
</pre> <h3>default_page_size</h3>
<pre>    @rectangle = $pdf-&gt;default_page_size($size); # Set
    @rectangle = $pdf-&gt;default_page_size() # Get
</pre>

<p>Set the default physical size for pages in the PDF. If called without arguments (Get), return an array of the coordinates of the rectangle describing the default physical page size (the Media Box). <i>Setting</i> the size also returns the resulting media size.</p><p>This is essentially an alternate method of defining the mediabox() call, and added for compatibility with PDF::API2.</p>
<p>See &quot;Page Sizes&quot; in PDF::Builder::Page for possible values.</p>
<p>Note that this method is <i>only</i> at the PDF (document) level. It is not implemented at the page level. If you want to set or get the page-level override of the media size, use the mediabox() method.</p> <h3>default_page_boundaries</h3>
<pre>    %boundaries = $pdf-&gt;default_page_boundaries('media' =&gt; 
         [xmin, ymin, xmax, ymax]);  # Set the media box
    %boundaries = $pdf-&gt;default_page_boundaries(); # Get (all five)
    @media_rect = @{ $boundaries{'media'} }; # show 'media' box
</pre>

<p>Set default prepress page boundaries ('boxes') for pages in the PDF. If called without arguments, returns the coordinates of the rectangles describing each of the supported page boundaries, as a hash of array refs. Each will be US Letter size, unless it has been explicitly changed. <i>Setting</i> the values will also return the hash.</p><p>See the equivalent &quot;page_boundaries&quot; method in PDF::Builder::Page for details.</p> <h2>INPUT/OUTPUT METHODS</h2> <h3>open</h3>
<pre>    $pdf = PDF::Builder-&gt;open($pdf_file, %opts)
</pre>

<p>Opens an existing PDF file. See new() for options.</p><p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;open('our/old.pdf');
    ...
    $pdf-&gt;saveas('our/new.pdf');
    $pdf = PDF::Builder-&gt;open('our/to/be/updated.pdf');
    ...
    $pdf-&gt;update();
</pre> <h3>from_string, open_scalar, openScalar</h3>
<pre>    $pdf = PDF::Builder-&gt;from_string($pdf_string, %opts)
</pre>

<p>Opens a PDF contained in a string. See new() for other options.</p>
<dl> 
<dt>diags =&gt; 1</dt> 
<dd>Display warnings when non-conforming PDF structure is found, and fix up where possible. See PDF::Builder::Basic::PDF::File for more information.</dd>
</dl>
<p><b>Example:</b></p>

<pre>    # Read a PDF into a string, for the purpose of demonstration
    open $fh, 'our/old.pdf' or croak $@;
    undef $/;  # Read the whole file at once
    $pdf_string = &lt;$fh&gt;;
    $pdf = PDF::Builder-&gt;from_string($pdf_string);
    ...
    $pdf-&gt;saveas('our/new.pdf');
</pre>

<p><b>Alternate name:</b> &quot;open_scalar&quot;</p><p>&quot;from_string&quot; was formerly known as &quot;open_scalar&quot; (and even before that, as &quot;openScalar&quot;), and this older name is still valid as an alternative to &quot;from_string&quot;. It is <i>possible</i> that &quot;open_scalar&quot; will be deprecated and then removed some time in the future, so it may be advisable to use &quot;from_string&quot; in new work.</p> <h3>to_string, stringify</h3>
<pre>    $string = $pdf-&gt;to_string()
</pre>

<p>Return the document as a string and remove the object structure from memory.</p><p><b>Caution:</b> Although the object $pdf will still exist, it is no longer usable for any purpose after invoking this method! You will receive error messages about &quot;can't call method new_obj on an undefined value&quot;.</p>
<p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;new();
    ...
    print $pdf-&gt;to_string();
</pre>

<p><b>Alternate name:</b> &quot;stringify&quot;</p><p>&quot;to_string&quot; was formerly known as &quot;stringify&quot;, and this older name is still valid as an alternative to &quot;to_string&quot;. It is <i>possible</i> that &quot;stringify&quot; will be deprecated and then removed some time in the future, so it may be advisable to use &quot;to_string&quot; in new work.</p> <h3>finishobjects</h3>
<pre>    $pdf-&gt;finishobjects(@objects)
</pre>

<p>Force objects to be written to file if possible.</p><p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;new(file =&gt; 'our/new.pdf');
    ...
    $pdf-&gt;finishobjects($page, $gfx, $txt);
    ...
    $pdf-&gt;save();
</pre>

<p><b>Note:</b> this method is now considered obsolete, and may be deprecated. It allows for objects to be written to disk in advance of finally saving and closing the file. Otherwise, it's no different than just calling save() when all changes have been made. There's no memory advantage since &quot;ship_out&quot; doesn't remove objects from memory.</p> <h3>update</h3>
<pre>    $pdf-&gt;update()
</pre>

<p>Saves a previously opened document.</p><p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;open('our/to/be/updated.pdf');
    ...
    $pdf-&gt;update();
</pre>

<p><b>Note:</b> it is considered better to simply save() the file, rather than calling update(). They end up doing the same thing, anyway. This method may be deprecated in the future.</p> <h3>saveas</h3>
<pre>    $pdf-&gt;saveas($file)
</pre>

<p>Save the document to $file and remove the object structure from memory.</p><p><b>Caution:</b> Although the object $pdf will still exist, it is no longer usable for any purpose after invoking this method! You will receive error messages about &quot;can't call method new_obj on an undefined value&quot;.</p>
<p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;new();
    ...
    $pdf-&gt;saveas('our/new.pdf');
</pre> <h3>save</h3>
<pre>    $pdf-&gt;save()
    $pdf-&gt;save(filename)
</pre>

<p>Save the document to an already-defined file (or filename) and remove the object structure from memory. Optionally, a new filename may be given.</p><p><b>Caution:</b> Although the object $pdf will still exist, it is no longer usable for any purpose after invoking this method! You will receive error messages about &quot;can't call method new_obj on an undefined value&quot;.</p>
<p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;new(file =&gt; 'file_to_output');
    ...
    $pdf-&gt;save();
</pre>

<p><b>Note:</b> now that save() can take a filename as an argument, it effectively is interchangeable with saveas(). This is strictly for compatibility with recent changes to PDF::API2. Unlike PDF::API2, we are not deprecating the saveas() method, because in user interfaces, &quot;save&quot; normally means that the current filename is known and is to be used, while &quot;saveas&quot; normally means that (whether or not there is a current filename) a new filename is to be used.</p> <h3>close, release, end</h3>
<pre>    $pdf-&gt;close();
</pre>

<p>Close an open file (if relevant) and remove the object structure from memory.</p><p>PDF::API2 contains circular references, so this call is necessary in long-running processes to keep from running out of memory.</p>
<p>This will be called automatically when you save or stringify a PDF. You should only need to call it explicitly if you are reading PDF files and not writing them.</p>
<p><b>Alternate names:</b> &quot;release&quot; and &quot;end&quot;</p> <h3>end</h3>
<pre>    $pdf-&gt;end()
</pre>

<p>Remove the object structure from memory. PDF::Builder contains circular references, so this call is necessary in long-running processes to keep from running out of memory.</p><p>This will be called automatically when you save or to_string a PDF. You should only need to call it explicitly if you are reading PDF files and not writing them.</p>
<p>This (and <i>release</i>) are older and now deprecated names formerly used in PDF::API2 and PDF::Builder. You should try to avoid having to explicitly call them.</p> <h3>METADATA METHODS</h3>
<p><i>title</i></p>

<pre>    $title = $pdf-&gt;title();
    $pdf = $pdf-&gt;title($title);
</pre>

<p>Get/set/clear the document's title.</p>
<p><i>author</i></p>

<pre>    $author = $pdf-&gt;author();
    $pdf = $pdf-&gt;author($author);
</pre>

<p>Get/set/clear the name of the person who created the document.</p>
<p><i>subject</i></p>

<pre>    $subject = $pdf-&gt;subject();
    $pdf = $pdf-&gt;subject($subject);
</pre>

<p>Get/set/clear the subject of the document.</p>
<p><i>keywords</i></p>

<pre>    $keywords = $pdf-&gt;keywords();
    $pdf = $pdf-&gt;keywords($keywords);
</pre>

<p>Get/set/clear a space-separated string of keywords associated with the document.</p>
<p><i>creator</i></p>

<pre>    $creator = $pdf-&gt;creator();
    $pdf = $pdf-&gt;creator($creator);
</pre>

<p>Get/set/clear the name of the product that created the document prior to its conversion to PDF.</p>
<p><i>producer</i></p>

<pre>    $producer = $pdf-&gt;producer();
    $pdf = $pdf-&gt;producer($producer);
</pre>

<p>Get/set/clear the name of the product that converted the original document to PDF.</p><p>PDF::Builder fills in this field when creating a PDF.</p> <p><i>created</i></p>

<pre>    $date = $pdf-&gt;created();
    $pdf = $pdf-&gt;created($date);
</pre>

<p>Get/set/clear the document's creation date.</p><p>The date format is &quot;D:YYYYMMDDHHmmSSOHH'mm&quot;, where &quot;D:&quot; is a static prefix identifying the string as a PDF date. The date may be truncated at any point after the year. &quot;O&quot; is one of &quot;+&quot;, &quot;-&quot;, or &quot;Z&quot;, with the following &quot;HH'mm&quot; representing an offset from UTC.</p>
<p>See comments in the internal function _is_date() for more information on the inconsistency of PDF standards on exactly what the date format should be!</p>
<p>When setting the date, &quot;D:&quot; will be prepended automatically if omitted.</p> <p><i>modified</i></p>

<pre>    $date = $pdf-&gt;modified();
    $pdf = $pdf-&gt;modified($date);
</pre>

<p>Get/set/clear the document's modification date. The date format is as described in &quot;created&quot; above.</p><p>See comments in the internal function _is_date() for more information on the inconsistency of PDF standards on exactly what the date format should be!</p> <p><i>info_metadata</i></p>

<pre>    %info = $pdf-&gt;info_metadata(); # Get all keys and values
    $value = $pdf-&gt;info_metadata($key); # Get the value of one key
    $pdf = $pdf-&gt;info_metadata($key, $value); # Set the value of one key
</pre>

<p>Get/set/clear a key in the document's information dictionary. The standard keys (title, author, etc.) have their own accessors, so this is primarily intended for interacting with custom metadata.</p><p>Pass &quot;undef&quot; as the value in order to remove the key from the dictionary.</p>
<p>See comments in the internal function _is_date() for more information on the inconsistency of PDF standards on exactly what the date format should be! This applies to CreationDate and ModDate keys.</p> <p><i>info</i></p>

<pre>    %infohash = $pdf-&gt;info()
    %infohash = $pdf-&gt;info(%infohash)
</pre>

<p>Gets/sets the info structure of the document.</p><p>See &quot;info Example&quot; in PDF::Builder::Docs section for an example of the use of this method.</p>
<p><b>Note:</b> this method is still available, for compatibility purposes. It is better to use individual accessors or &quot;info_metadata&quot; instead.</p> <p><i>infoMetaAttributes</i></p>

<pre>    @metadata_attributes = $pdf-&gt;infoMetaAttributes()
    @metadata_attributes = $pdf-&gt;infoMetaAttributes(@metadata_attributes)
</pre>

<p>Gets/sets the supported info-structure tags.</p><p><b>Example:</b></p> 
<pre>    @attributes = $pdf-&gt;infoMetaAttributes;
    print &quot;Supported Attributes: @attr\n&quot;;
    @attributes = $pdf-&gt;infoMetaAttributes('CustomField1');
    print &quot;Supported Attributes: @attributes\n&quot;;
</pre>

<p><b>Note:</b> this method is still available for compatibility purposes, but the use of &quot;info_metadata&quot; instead is encouraged.</p>
<p><i>xml_metadata</i></p>

<pre>    $xml = $pdf-&gt;xml_metadata();
    $pdf = $pdf-&gt;xml_metadata($xml);
</pre>

<p>Gets/sets the document's XML metadata stream.</p>
<p><i>xmpMetadata</i></p>

<pre>    $xml = $pdf-&gt;xmpMetadata()  # Get
    $xml = $pdf-&gt;xmpMetadata($xml)  # Set (also returns $xml value)
</pre>

<p>Gets/sets the XMP XML data stream.</p><p>See &quot;XMP XML example&quot; in PDF::Builder::Docs section for an example of the use of this method.</p>
<p>This method is considered <b>obsolete</b>. Use &quot;xml_metadata&quot; instead.</p> <p><i>default</i></p>

<pre>    $val = $pdf-&gt;default($parameter)
    $pdf-&gt;default($parameter, $value)
</pre>

<p>Gets/sets the default value for a behavior of PDF::Builder.</p><p><b>Supported Parameters:</b></p> <dl> 
<dt>nounrotate</dt> 
<dd>prohibits Builder from rotating imported/opened page to re-create a default pdf-context.</dd> 
<dt>pageencaps</dt> 
<dd>enables Builder's adding save/restore commands upon importing/opening pages to preserve graphics-state for modification.</dd> 
<dt>copyannots</dt> 
<dd>enables importing of annotations (<b>*EXPERIMENTAL*</b>).  </dd>
</dl>
<p><b>CAUTION:</b> Perl::Critic (tools/1_pc.pl) has started flagging the name &quot;default&quot; as a reserved keyword in higher Perl versions. Use with caution, and be aware that this name <i>may</i> have to be changed in the future.</p>
<p><i>version</i></p>

<pre>    $version = $pdf-&gt;pdf_version() # Get
    $version = $pdf-&gt;pdf_version($version) # Set (also returns newly set version)
</pre>

<p>Gets/sets the PDF version (e.g., 1.5). For compatibility with earlier releases, if no decimal point is given, assume &quot;1.&quot; precedes the number given.</p><p>A warning message is given if you attempt to <i>decrease</i> the PDF version, as you might have already read in a higher level file, or used a higher level feature.</p>
<p>See PDF::Builder::Basic::PDF::File for additional information on the &quot;version&quot; method.</p> <p><i>is_encrypted, isEncrypted</i></p>

<pre>    $bool = $pdf-&gt;is_encrypted()
</pre>

<p>Checks if the previously opened PDF is encrypted.</p><p><b>Alternate name:</b> &quot;isEncrypted&quot;</p>
<p>This is the older name; it is kept for compatibility with PDF::API2.</p> <h2>INTERACTIVE FEATURE METHODS</h2> <h3>outline, outlines</h3>
<pre>    $otls = $pdf-&gt;outline()
</pre>

<p>Creates (if needed) and returns the document's 'outline' tree, which is also known as its 'bookmarks' or the 'table of contents', depending on the PDF reader being used.</p><p>To examine or modify the outline tree, see PDF::Builder::Outlines.</p>
<p><b>Alternate name:</b> &quot;outlines&quot;</p>
<p>This is the older name; it is kept for compatibility.</p> <h3>page_layout</h3>
<pre>    $layout = $pdf-&gt;page_layout();
    $pdf = $pdf-&gt;page_layout($layout);
</pre>

<p>Gets/sets the page layout that should be used when the PDF is opened.</p><p>$layout is one of the following:</p> <dl> 
<dt>single_page (or undef)</dt> 
<dd>Display one page at a time.</dd> 
<dt>one_column</dt> 
<dd>Display the pages in one column (a.k.a. continuous).</dd> 
<dt>two_column_left</dt> 
<dd>Display the pages in two columns, with odd-numbered pages on the left.</dd> 
<dt>two_column_right</dt> 
<dd>Display the pages in two columns, with odd-numbered pages on the right.</dd> 
<dt>two_page_left</dt> 
<dd>Display two pages at a time, with odd-numbered pages on the left.</dd> 
<dt>two_page_right</dt> 
<dd>Display two pages at a time, with odd-numbered pages on the right.  </dd>
</dl>
<p>This has been split out from preferences() for compatibility with PDF::API2. It also can both set (assign) and get (query) the settings used.</p> <h3>page_mode</h3>
<pre>    $mode = $pdf-&gt;page_mode(); # Get
    $pdf = $pdf-&gt;page_mode($mode); # Set
</pre>

<p>Gets/sets the page mode, which describes how the PDF should be displayed when opened.</p><p>$mode is one of the following:</p> <dl> 
<dt>none (or undef)</dt> 
<dd>Neither outlines nor thumbnails should be displayed.</dd> 
<dt>outlines</dt> 
<dd>Show the document outline.</dd> 
<dt>thumbnails</dt> 
<dd>Show the page thumbnails.</dd> 
<dt>full_screen</dt> 
<dd>Open in full-screen mode, with no menu bar, window controls, or any other window visible.</dd> 
<dt>optional_content</dt> 
<dd>Show the optional content group panel.</dd> 
<dt>attachments</dt> 
<dd>Show the attachments panel.  </dd>
</dl>
<p>This has been split out from preferences() for compatibility with PDF::API2. It also can both set (assign) and get (query) the settings used.</p> <h3>viewer_preferences</h3>
<pre>    %preferences = $pdf-&gt;viewer_preferences(); # Get
    $pdf = $pdf-&gt;viewer_preferences(%preferences); # Set
</pre>

<p>Gets/sets PDF viewer preferences, as described in PDF::Builder::ViewerPreferences.</p><p>This has been split out from preferences() for compatibility with PDF::API2. It also can both set (assign) and get (query) the settings used.</p> <h3>preferences</h3>
<pre>    $pdf-&gt;preferences(%opts)
</pre>

<p>Controls viewing preferences for the PDF, including the <b>Page Mode</b>, <b>Page Layout</b>, <b>Viewer</b>, and <b>Initial Page</b> Options. See &quot;Preferences - set user display preferences&quot; in PDF::Builder::Docs for details on all these option groups, and &quot;Page Fit Options&quot; in PDF::Builder::Docs for page positioning.</p><p><b>Note:</b> the various preferences have been split out into their own methods. It is preferred that you use these specific methods.</p> <h2>PAGE METHODS</h2> <h3>page</h3>
<pre>    $page = $pdf-&gt;page()
    $page = $pdf-&gt;page($page_number)
</pre>

<p>Returns a <i>new</i> page object. By default, the page is added to the end of the document. If you give an existing page number, the new page will be inserted in that position, pushing existing pages back by 1 (e.g., page(5) would insert an empty page 5, with the old page 5 now page 6, etc.</p><p>If $page_number is -1, the new page is inserted as the second-to-last page; if $page_number is 0, the new page is inserted as the last page.</p>
<p><b>Example:</b></p>

<pre>    $pdf = PDF::Builder-&gt;new();
    # Add a page.  This becomes page 1.
    $page = $pdf-&gt;page();
    # Add a new first page.  $page becomes page 2.
    $another_page = $pdf-&gt;page(1);
</pre> <h3>open_page, openpage</h3>
<pre>    $page = $pdf-&gt;open_page($page_number)
</pre>

<p>Returns the PDF::Builder::Page object of page $page_number. This is similar to &quot;$page = $pdf-&gt;page()&quot;, except that $page is <i>not</i> a new, empty page; but contains the contents of that existing page.</p><p>If $page_number is 0, -1, or unspecified, it will return the last page in the document. If the requested page is out of range, the $page returned will be undefined.</p>
<p><b>Example:</b></p> 
<pre>    $pdf  = PDF::Builder-&gt;open('our/99page.pdf');
    $page = $pdf-&gt;open_page(1);   # returns the first page
    $page = $pdf-&gt;open_page(99);  # returns the last page
    $page = $pdf-&gt;open_page(-1);  # returns the last page
    $page = $pdf-&gt;open_page(999); # returns undef
    $page = $pdf-&gt;open_page(0);   # returns the last page
    $page = $pdf-&gt;open_page();    # returns the last page
</pre>

<p><b>Alternate name:</b> &quot;openpage&quot;</p><p>This is the older name; it is kept for compatibility until after June 2023 (deprecated, as previously announced).</p> <h3>import_page, importpage</h3>
<pre>    $page = $pdf-&gt;import_page($source_pdf)
    $page = $pdf-&gt;import_page($source_pdf, $source_page_number)
    $page = $pdf-&gt;import_page($source_pdf, $source_page_number, $target_page_number)
    $page = $pdf-&gt;import_page($source_pdf, $source_page_number, $target_page_object)
</pre>

<p>Imports a page from $source_pdf and adds it to the specified position in $pdf.</p><p>If the $source_page_number is omitted, 0, or -1; the last page of the source is imported. If the $target_page_number is omitted, 0, or -1; the imported page will be placed as the new last page of the target ($pdf). Otherwise, as with the page() method, the page will be inserted before an existing page of that number.</p>
<p><b>Note:</b> If you pass a page <i>object</i> instead of a page <i>number</i> for $target_page_number, the contents of the page will be <b>merged</b> into the existing page.</p>
<p><b>Example:</b></p> 
<pre>    my $pdf = PDF::Builder-&gt;new();
    my $source = PDF::Builder-&gt;open('source.pdf');
    # Add page 2 from the old PDF as page 1 of the new PDF
    my $page = $pdf-&gt;import_page($source, 2);
    $pdf-&gt;saveas('sample.pdf');
</pre>

<p><b>Note:</b> You can only import a page from an existing PDF file.</p><p><b>Alternate name:</b> importpage</p>
<p>This name is still valid in PDF::API2, so it is included here for compatibility.</p> <h3>embed_page, importPageIntoForm</h3>
<pre>    $xoform = $pdf-&gt;embed_page($source_pdf, $source_page_number)
</pre>

<p>Returns a Form XObject created by extracting the specified page from $source_pdf.</p><p>This is useful if you want to transpose the imported page somewhat differently onto a page (e.g. two-up, four-up, etc.).</p>
<p>If $source_page_number is 0 or -1, it will return the last page in the document. The <b>default</b> value for the $source_page_number is 0 (return last page).</p>
<p><b>Example:</b></p> 
<pre>    # take page 2 of source.pdf and add to empty doc sample.pdf at half size
    # note that sample.pdf could be an existing document!
    #
    my $pdf = PDF::Builder-&gt;new();                      # so far, empty document
    my $source = PDF::Builder-&gt;open('source.pdf');        # content to copy over
    my $page = $pdf-&gt;page();                      # place to be actually updated
    # Import Page 2 from the source PDF
    my $xo = $pdf-&gt;embed_page($source, 2);
    # Add it to the new PDF's first page at 1/2 scale
    my ($x, $y) = (0, 0);
    $page-&gt;object($xo, $x, $y, 0.5);
    $pdf-&gt;save('sample.pdf');
</pre>

<p><b>Note:</b> You can only import a page from an existing PDF file.</p><p><b>Alternate name:</b> &quot;importPageIntoForm&quot;</p>
<p>This is the older name; it is kept for compatibility.</p> <h3>page_count, pages</h3>
<pre>    $count = $pdf-&gt;page_count()
</pre>

<p>Returns the number of pages in the document.</p><p><b>Alternate name:</b> &quot;pages&quot;</p>
<p>This is the old name; it is kept for compatibility.</p> <h3>page_labels, pageLabel</h3>
<pre>    $pdf-&gt;page_labels($page_number, %opts)
</pre>

<p>Sets page label numbering format, for the PDF Reader's page-selection slider thumb (<i>not</i> the outline/bookmarks). At this time, there is no method to automatically synchronize a page's label with the outline/bookmarks, or to somewhere on the printed page. Depending on the PDF Reader you are using, this formatted page label <i>may</i> show up in the reader control area as the current page number.</p><p><b>CAUTIONS:</b></p> <dl> 
<dt>1.</dt> 
<dd>The given page index started at 0 for the old method (pageLabel()), which is the internal PDF array index, while for the new method (page_labels()) it starts with 1, the visible page number! Don't get confused.</dd> 
<dt>2.</dt> 
<dd>Options for the old method (&quot;pageLabel&quot;) were a hashref, while for the new method (&quot;page_labels&quot;) it is a hash. This permits <b>pageLabel()</b> to accept <i>multiple</i> page number schemes in one call, rather than one per call as per <b>page_labels()</b>.</dd> 
<dt>3.</dt> 
<dd>Many PDF readers do not support page labels; they simply (at most) label the sliding thumb with the physical page number. <b>Adobe Acrobat Reader</b> (free version) appears to have a bug in some versions, where if the only page label is 'decimal' (the default), it labels the thumb as though no page labels were defined (&quot;Page <i>m</i> of <i>n</i>&quot;). You can get around this problem by using an explicit <b>start</b> option value, e.g., &quot;'start' =&gt; 1&quot;. However, for your convenience, the <b>start</b> option now defaults to 1.</dd>
</dl>

<pre>    # Generate a 30-page PDF
    my $pdf = PDF::Builder-&gt;new();
    $pdf-&gt;page() for 1..30;
    # Number pages i to v, 1 to 20, and A-1 to A-5, respectively
    $pdf-&gt;page_labels(1, 'style' =&gt; 'roman');
    $pdf-&gt;page_labels(6, 'style' =&gt; 'decimal');
    $pdf-&gt;page_labels(26, 'style' =&gt; 'decimal', 'prefix' =&gt; 'A-');
    or...
    $pdf-&gt;pageLabel(0,  { style =&gt; 'roman' },
                    5,  { style =&gt; 'decimal' },
                    25, { style =&gt; 'decimal', prefix =&gt; 'A-' });
    $pdf-&gt;save('sample.pdf');
</pre>
<p><b>Supported Options:</b></p>
<dl> 
<dt>style</dt> 
<dd><b>Roman</b> (I,II,III,...), <b>roman</b> (i,ii,iii,...), <b>decimal</b> (1,2,3,...), <b>Alpha</b> (A,B,C,...), <b>alpha</b> (a,b,c,...), or <b>nocounter</b>. This is the styling of the counter part of the label (unless &quot;nocounter&quot;, in which case there is no counter output). Note that <b>arabic</b> is permitted as a synonym for <b>decimal</b>.</dd> 
<dt>start</dt> 
<dd>(Re)start numbering the <i>counter</i> at given page number (this is a decimal integer, <i>not</i> the styled counter). By default it starts at 1, and <b>resets</b> to 1 at each call to page_labels()! You need to explicitly give &quot;start&quot; if you want to <i>continue</i> counting at the current page number when you call page_labels(), whether or not you are changing the format. <p>Also note that the counter starts at physical page <b>1</b>, while the page $index number in the page_labels() call (as well as the PDF PageLabels dictionary) starts at logical page (index) <b>0</b>.</p> </dd> 
<dt>prefix</dt> 
<dd>Text prefix for numbering, such as an Appendix letter <b>B-</b>. If &quot;style&quot; is <i>nocounter</i>, just this text is used, otherwise a styled counter will be appended. If &quot;style&quot; is omitted, remember that it will default to a decimal number, which will be appended to the prefix. <p>According to the Adobe/ISO PDF specification, a prefix of 'Content' has a special meaning, in that any /S counter is ignored and only that text is used. However, this appears to be ignored (use a style of <i>nocounter</i> to suppress the counter).</p>  </dd>
</dl>
<p><b>Dotted inserted page numbers</b></p><p>To easily insert a range of pages, e.g., 3 pages between existing pages 37 and 38, use a &quot;prefix&quot; of '37.' and decimal numbering starting (&quot;start&quot;) at 1 or a specified point. This would produce pages 37.1, 37.2, and 37.3. To put leading 0's on the numbers, if you find that you later need to insert additional pages between those, e.g., page 37.05 between 37 and 37.1, use a &quot;prefix&quot; of '37.0' and &quot;start&quot; at 5.</p>
<p>Just remember that only the (rightmost) <i>counter</i>, which begins at the &quot;start&quot; value, is incremented (and formatted) by the PDF Reader. Everything else (the &quot;prefix&quot;) is a constant string. At worst, you might have to define a page label for each individual page.</p>
<p><b>Example:</b></p> 
<pre>    # Start with lowercase Roman Numerals at the 1st page, starting with i (1)
    $pdf-&gt;page_labels(1, 
        'style' =&gt; 'roman',
    );
    or,
    $pdf-&gt;pageLabel(0, 
        { 'style' =&gt; 'roman' },
    );
    # Switch to Arabic (decimal) at the 5th page, starting with 1
    $pdf-&gt;page_labels(5, 
        'style' =&gt; 'decimal',
    );
    or, 
    $pdf-&gt;pageLabel(4, 
        { 'style' =&gt; 'decimal' },
    );
    # invalid style at the 25th page, should just continue 
    # with decimal at the current counter
    $pdf-&gt;page_labels(25, 
        'style' =&gt; 'raman_noodles',  # fail over to decimal
           # note that older versions of PDF::API2 may see the 'r' and 
           #   treat it as 'roman'
        'start' =&gt; 25,  # necessary, otherwise would restart at 1
    );
    # No page label at the 31st and 32nd pages. Note that this could be
    # confusing to the person viewing the PDF, but may be appropriate if
    # the page itself has no numbering.
    $pdf-&gt;page_labels(31, 
        'style' =&gt; 'nocounter',
    );
    # Numbering for Appendix A at the 33rd page, A-1, A-2,...
    $pdf-&gt;page_labels(33, 
        'start' =&gt; 1,  # unnecessary
        'prefix' =&gt; 'A-'
    );
    # Numbering for Appendix B at the 37th page, B-1, B-2,...
    $pdf-&gt;page_labels(37, 
        'prefix' =&gt; 'B-'
    );
    # Numbering for the Index at the 41st page, Index I, Index II,...
    $pdf-&gt;page_labels(41, 
        'style' =&gt; 'Roman',
        'start' =&gt; 1,  # unnecessary
        'prefix' =&gt; 'Index '  # note trailing space
    );
    # Unnumbered 'Index' at the 45th page, Index, Index,...
    $pdf-&gt;page_labels(45, 
        'style' =&gt; 'nocounter',
        'prefix' =&gt; 'Index '
    );
</pre>

<p><b>Alternate name:</b> &quot;pageLabel&quot;</p><p>This old method name is retained for compatibility with old user code. Note that with &quot;pageLabel&quot;, you need to make the &quot;options&quot; list an anonymous hash by placing <b>{ }</b> around the entire list, even if it has only one item in it. Also remember that the page number (index) for &quot;pageLabel&quot; starts at 0 (same as the PDF page index), rather than 1 (as in &quot;page_labels&quot;). Finally, <b>pageLabel()</b> still permits you to define multiple page numbering schemes in one call.</p> <h3>userunit</h3>
<pre>    $pdf-&gt;userunit($value)
</pre>

<p>Sets the global UserUnit, defining the scale factor to multiply any size or coordinate by. For example, userunit(72) results in a User Unit of 72 points, or 1 inch.</p><p>See &quot;User Units&quot; in PDF::Builder::Docs for more information.</p> <h3>mediabox</h3>
<pre>    $pdf-&gt;mediabox($name)
    $pdf-&gt;mediabox($name, 'orient' =&gt; 'orientation')
    $pdf-&gt;mediabox($w,$h)
    $pdf-&gt;mediabox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;mediabox()
</pre>

<p>Sets (or gets) the global MediaBox, defining the width and height (or by corner coordinates, or by standard name) of the output page itself, such as the physical paper size.</p><p>See &quot;Media Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p> <h3>cropbox</h3>
<pre>    $pdf-&gt;cropbox($name)
    $pdf-&gt;cropbox($name, 'orient' =&gt; 'orientation')
    $pdf-&gt;cropbox($w,$h)
    $pdf-&gt;cropbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;cropbox()
</pre>

<p>Sets (or gets) the global CropBox. This will define the media size to which the output will later be clipped.</p><p>See &quot;Crop Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p> <h3>bleedbox</h3>
<pre>    $pdf-&gt;bleedbox($name)
    $pdf-&gt;bleedbox($name, 'orient' =&gt; 'orientation')
    $pdf-&gt;bleedbox($w,$h)
    $pdf-&gt;bleedbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;bleedbox()
</pre>

<p>Sets (or gets) the global BleedBox. This is typically used for hard copy printing where you want ink to go to the edge of the cut paper.</p><p>See &quot;Bleed Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p> <h3>trimbox</h3>
<pre>    $pdf-&gt;trimbox($name)
    $pdf-&gt;trimbox($name, 'orient' =&gt; 'orientation')
    $pdf-&gt;trimbox($w,$h)
    $pdf-&gt;trimbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;trimbox()
</pre>

<p>Sets (or gets) the global TrimBox. This is supposed to be the actual dimensions of the finished page (after trimming of the paper).</p><p>See &quot;Trim Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p> <h3>artbox</h3>
<pre>    $pdf-&gt;artbox($name)
    $pdf-&gt;artbox($name, 'orient' =&gt; 'orientation')
    $pdf-&gt;artbox($w,$h)
    $pdf-&gt;artbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;artbox()
</pre>

<p>Sets (or gets) the global ArtBox. This is supposed to define &quot;the extent of the page's <i>meaningful</i> content&quot;. What is considered &quot;meaningful&quot; is up to the author of the page, but would usually exclude &quot;decorative&quot; graphics and such; and possibly titles, headers, footers, and page numbers.</p><p>See &quot;Art Box&quot; in PDF::Builder::Docs for more information. The method always returns the current bounds (after any set operation).</p> <h2>FONT METHODS</h2> <h3>Embedding of Fonts</h3>
<p><b>CAUTION:</b> Some font routines (currently only ttfont()) automatically embed font definitions for the purpose of improving portability of PDF files. Note that font copyright and licensing terms vary by font provider, and some may prohibit embedding of their fonts, either entirely, or allowing only the subset of glyphs actually used in the document. You should be aware of the terms, and use the &quot;embed&quot; and &quot;nosubset&quot; flags as appropriate. The PDF::Builder font routines currently have no means to automatically detect any embedding limitations for a given font, and cannot default their behavior accordingly!</p> <h3>Font-related Methods</h3>
<p><i>corefont</i></p>

<pre>    $font = $pdf-&gt;corefont($fontname, %opts)
</pre>

<p>Returns a new Adobe core font object. For details, including supported %opts, see PDF::Builder::Resource::Font::CoreFont. Note that this is an Adobe-standard corefont <i>name</i>, and not a file name.</p><p>See also &quot;Core Fonts&quot; in PDF::Builder::Docs for additional information, including Notes and Limitations.</p> <p><i>psfont</i></p>

<pre>    $font = $pdf-&gt;psfont($ps_file, %opts)
</pre>

<p>Returns a new Adobe Type1 (&quot;PostScript&quot;, &quot;T1&quot;) font object. For details, including supported %opts, see PDF::Builder::Resource::Font::Postscript.</p><p>See also &quot;PS Fonts&quot; in PDF::Builder::Docs for additional information, including Notes and Limitations.</p> <p><i>ttfont</i></p>

<pre>    $font = $pdf-&gt;ttfont($ttf_file, %opts)
</pre>

<p>Returns a new TrueType (or OpenType) font object. For details, including supported %opts, see PDF::Builder::Resource::CIDFont::TrueType.</p><p>See also &quot;TrueType Fonts&quot; in PDF::Builder::Docs for additional information, including Notes and Limitations.</p> <p><i>bdfont</i></p>

<pre>    $font = $pdf-&gt;bdfont($bdf_file, @opts)
</pre>

<p>Returns a new BDF (bitmapped distribution format) font object, based on the specified Adobe BDF file. These are very low resolution fonts that appear to have come off a dot-matrix printer, and should only be used for decorative or novelty purposes.</p><p>See also PDF::Builder::Resource::Font::BdFont</p> <p><i>cjkfont</i></p>

<pre>    $font = $pdf-&gt;cjkfont($cjkname, %opts)
</pre>

<p>Returns a new CJK font object. These are TrueType-like fonts for East Asian languages (Chinese, Japanese, Korean). For details, including supported %opts, see PDF::Builder::Resource::CIDFont::CJKFont, as well as &quot;CJK Fonts&quot; in PDF::Builder::Docs.</p><p><b>NOTE:</b> &quot;cjkfont&quot; is quite old and is not well supported. We recommend that you try using &quot;ttfont&quot; (or another font routine, if not TTF/OTF) with the appropriate CJK font file. Most appear to be .ttf or .otf format. PDFs created using &quot;cjkfont&quot; may not be fully portable, and support for &quot;cjkfont&quot; <i>may</i> be dropped in a future release. We would appreciate hearing from you if you are successfully using &quot;cjkfont&quot;, and are unable to use &quot;ttfont&quot; instead.</p>
<p>Among other things, &quot;cjkfont&quot; selections are limited, as they require CMAP files; they may or may not subset correctly; and they can not be used as the base for synthetic fonts.</p> <p><i>font</i></p>

<pre>    $font = $pdf-&gt;font($name, %opts)
</pre>

<p>A convenience function to add a font to the PDF without having to specify the format. Returns the font object, to be used by PDF::Builder::Content.</p><p>The font $name is either the name of one of the standard 14 fonts (&quot;STANDARD FONTS&quot; in PDF::Builder::Resource::Font::CoreFont), such as &quot;Helvetica&quot;, a &quot;Font::TTF::Font&quot; object, or the path to a font file (including an extension/filetype). There are 15 additional core fonts on a Windows system. Note that the exact name of a core font needs to be given. The file extension (if path given) determines what type of font file it is.</p> 
<pre>    my $pdf = PDF::Builder-&gt;new();
    my $font1 = $pdf-&gt;font('Helvetica-Bold');
    my $font2 = $pdf-&gt;font('/path/to/ComicSans.ttf');
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;text();
    $content-&gt;position(1 * 72, 9 * 72);
    $content-&gt;font($font1, 24);
    $content-&gt;text('Hello, World!');
    $content-&gt;position(0, -36);
    $content-&gt;font($font2, 12);
    $content-&gt;text('This is some sample text.');
    $pdf-&gt;saveas('sample.pdf');
</pre>

<p>The path can be omitted if the font file is in the current directory or one of the directories returned by &quot;font_path&quot;.</p><p>Core, TrueType (ttf/otf), Adobe PostScript Type 1 (pfa/pfb/t1), and Adobe Glyph Bitmap Distribution Format (bdf) fonts are supported.</p> <p>The following options (%opts) are available:</p>
<dl> 
<dt>format</dt> 
<dd>The font format is normally detected automatically based on the file's extension (if one is given, as in non-core fonts). If you're using a font with an atypical extension, you can set &quot;format&quot; to one of &quot;truetype&quot; (TrueType or OpenType), &quot;type1&quot; (PostScript Type 1), or &quot;bitmap&quot; (Adobe Bitmap). There is no &quot;format&quot; entry for Core fonts, as the name must be an exact match.</dd> 
<dt>(other options)</dt> 
<dd>The %opts entries are passed on to the appropriate font format routine (corefont(), ttfont(), etc.), so they can be used here. These include 'encode', 'pdfname', 'pfmfile', 'dokern', etc. See the appropriate font routine for a full list of the supported options.</dd>
</dl>
<p><i>standard_fonts</i></p>

<pre>    @names = $pdf-&gt;standard_fonts($flag)
</pre>
<p>Returns the names of the 14 standard (built-in) &quot;core&quot; fonts, if $flag is omitted or &quot;false&quot; (0). See PDF::API2::Resource::Font::CoreFont for details. <b>Note</b> that these do <i>not</i> include the 14 additional Windows &quot;core&quot; fonts extension, unless $flag is given with a value of &quot;true&quot; (1).</p>
<p><i>is_standard_font</i></p>

<pre>    $boolean = PDF::Builder-&gt;is_standard_font($name);
 
    $boolean = PDF::Builder-&gt;is_standard_font($name, $flag);
</pre>
<p>Returns true if $name is an exact, case-sensitive match for one of the standard font names.</p>
<p><b>Note</b> that these do <i>not</i> include the 14 additional Windows &quot;core&quot; fonts extension, unless $flag is given with a value of &quot;true&quot; (1), in which case, $name will also be checked against the additional font names.</p>
<p><i>font_path</i></p>

<pre>    @directories = PDF::Builder-&gt;font_path()
</pre>

<p>Return the list of directories that will be searched (in order) in addition to the current directory when you add a font to a PDF without including the full path to the font file.</p>
<p><i>add_to_font_path, addFontDirs</i></p>

<pre>    @directories = PDF::Builder::add_to_font_path('/my/fonts', '/path/to/fonts', ...)
</pre>

<p>Adds one or more directories to the list of paths to be searched for font files.</p><p>Returns the font search path.</p>
<p><b>Alternate name:</b> &quot;addFontDirs&quot;</p>
<p>Prior to recent changes to PDF::API2, this method was <b>addFontDirs()</b>. This method is still available, but may be deprecated some time in the future.</p> <p><i>set_font_path</i></p>

<pre>    @directories = PDF::Builder-&gt;set_font_path('/my/fonts', '/path/to/fonts');
</pre>

<p>Replace the existing font search path. This should only be necessary if you need to remove a directory from the path for some reason, or if you need to reorder the list.</p><p>Returns the font search path.</p> <p><i>synfont, synthetic_font</i></p>

<pre>    $font = $pdf-&gt;synfont($basefont, %opts)
</pre>

<p>Returns a new synthetic font object. These are modifications to a core (or PS/T1 or TTF/OTF) font, where the font may be replaced by a Type1 or Type3 PostScript font. This does not appear to work with CJK fonts (created with &quot;cjkfont&quot; method). For details, see &quot;Synthetic Fonts&quot; in PDF::Builder::Docs.</p><p>See also PDF::Builder::Resource::Font::SynFont</p>
<p><b>Alternate name:</b> &quot;synthetic_font&quot;</p>
<p>Prior to recent PDF::API2 changes, the routine to create modified fonts was &quot;synfont&quot;. PDF::API2 has renamed it to &quot;synthetic_font&quot;, which I don't like, but to maintain compatibility, &quot;synthetic_font&quot; is available as an alias.</p>
<p>There are also some minor option differences (incompatibilities) discussed in &quot;SynFont&quot;, including the value of 'bold' between the two entry points.</p> <p><i>unifont</i></p>

<pre>    $font = $pdf-&gt;unifont(@fontspecs, %opts)
</pre>

<p>Returns a new uni-font object, based on the specified fonts and options.</p><p><b>BEWARE:</b> This is not a true PDF-object, but a virtual/abstract font definition!</p>
<p>See also PDF::Builder::Resource::UniFont.</p> <h3>Font Manager methods</h3>
<p>The Font Manager is automatically initialized.</p>
<p><i>font_settings</i></p>

<pre>    @list = $pdf-&gt;font_settings()  # Get
    $pdf-&gt;font_settings(%info)  # Set
</pre>

<p>Change one or more default settings. See PDF::Builder::FontManager/font_settings for details.</p>
<p><i>add_font_path</i></p>

<pre>    $rc = $pdf-&gt;add_font_path(&quot;a directory path&quot;, %opts)
</pre>

<p>Add a search path for Font Manager font entries. See PDF::Builder::FontManager/add_font_path for details.</p>
<p><i>add_font</i></p>

<pre>    $rc = $pdf-&gt;add_font(%info)
</pre>

<p>Add a font (face) definition to the Font Manager list. See PDF::Builder::FontManager/add_font for details.</p>
<p><i>get_font</i></p>

<pre>    @current = $pdf-&gt;get_font()  # Get
    $font = $pdf-&gt;get_font(%info)  # Set
</pre>

<p>Retrieve a ready-to-use font, or find out what the current one is. See PDF::Builder::FontManager/get_font for details.</p>
<p><i>get_external_font</i></p>

<pre>    $rc = $pdf-&gt;get_external_font()
</pre>

<p>See if there is already a predefined (opened) font that the user wants to use. See PDF::Builder::FontManager/get_external_font for details.</p>
<p><i>dump_font_tables</i></p>

<pre>    $pdf-&gt;dump_font_tables()
</pre>

<p>Dump all known font information to STDOUT. See PDF::Builder::FontManager/dump_font_tables for details.</p> <h2>IMAGE METHODS</h2> <h3>image</h3>
<pre>    $object = $pdf-&gt;image($file, %opts);
</pre>

<p>A convenience function to attempt to determine the image type, and import a file of that type and return an object that can be placed as part of a page's content:</p>

<pre>    my $pdf = PDF::Builder-&gt;new();
    my $page = $pdf-&gt;page();
    my $image = $pdf-&gt;image('/path/to/image.jpg');
    $page-&gt;object($image, 100, 100);
    $pdf-&gt;save('sample.pdf');
</pre>

<p>$file may be either a file name, a filehandle, or a PDF::Builder::Resource::XObject::Image::GD object.</p><p><b>Caution:</b> Do not confuse this &quot;image&quot; ($pdf-&gt;) with the image method found in the graphics (gfx) class ($gfx-&gt;), used to actually <i>place</i> a read-in or decoded image on the page!</p>
<p>See &quot;image&quot; in PDF::Builder::Content and &quot;object&quot; in PDF::Builder::Content for details about placing images on a page once they're imported.</p>
<p>The image format is normally detected automatically based on the file's extension (.gif, .png, .tif/.tiff, .jpg/.jpeg, .pnm/.pbm/.pgm/.ppm). If passed a filehandle, image formats GIF, JPEG, PNM, and PNG will be detected based on the file's header. Unfortunately, at this time, other image formats (TIFF and GD) cannot be automatically detected. (TIFF <i>could</i> be, except that image_tiff() cannot use a filehandle anyway as input when using the libtiff library, which is highly recommended.)</p>
<p>If the file has an atypical extension or the filehandle is for a different kind of image, you can set the &quot;format&quot; option to one of the supported types: &quot;gif&quot;, &quot;jpeg&quot;, &quot;png&quot;, &quot;pnm&quot;, or &quot;tiff&quot;.</p>
<p><b>Note:</b> PNG images that include an alpha (transparency) channel go through a relatively slow process of splitting the image into separate RGB and alpha components as is required by images in PDFs. If you're having performance issues, install Image::PNG::Libpng to speed up this process by an order of magnitude; either module will be used automatically if available. See the &quot;image_png&quot; method for details.</p>
<p><b>Note:</b> TIFF image processing is very slow if using the pure Perl decoder. We highly recommend using the Graphics::TIFF library to improve performance. See the &quot;image_tiff&quot; method for details.</p> <h3>image_jpeg</h3>
<pre>    $jpeg = $pdf-&gt;image_jpeg($file, %opts)
</pre>

<p>Imports and returns a new JPEG image object. $file may be either a filename or a filehandle.</p><p>See PDF::Builder::Resource::XObject::Image::JPEG for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page.</p> <h3>image_tiff</h3>
<pre>    $tiff = $pdf-&gt;image_tiff($file, %opts)
</pre>

<p>Imports and returns a new TIFF image object. $file may be either a filename or a filehandle. For details, see &quot;TIFF Images&quot; in PDF::Builder::Docs.</p><p>See PDF::Builder::Resource::XObject::Image::TIFF and PDF::Builder::Resource::XObject::Image::TIFF_GT for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same). There is an optional TIFF library (TIFF_GT) described, that gives more capability than the default one. See the TIFF_GT documentation for further information on using this library, particularly when passing a <i>filehandle</i> for the file.</p> <p><i>LA_GT</i></p>

<pre>    $rc = $pdf-&gt;LA_GT()
</pre>

<p>Returns 1 if the library name (package) Graphics::TIFF is installed, and 0 otherwise. For this optional library, this call can be used to know if it is safe to use certain functions. For example:</p>

<pre>    if ($pdf-&gt;LA_GT() {
        # is installed and usable
    } else {
        # not available. you will be running the old, pure PERL code
    }
</pre> <h3>image_pnm</h3>
<pre>    $pnm = $pdf-&gt;image_pnm($file, %opts)
</pre>

<p>Imports and returns a new PNM image object. $file may be either a filename or a filehandle.</p><p>See PDF::Builder::Resource::XObject::Image::PNM for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same).</p> <h3>image_png</h3>
<pre>    $png = $pdf-&gt;image_png($file, %opts)
</pre>

<p>Imports and returns a new PNG image object. $file may be either a filename or a filehandle. For details, see &quot;PNG Images&quot; in PDF::Builder::Docs.</p><p>See PDF::Builder::Resource::XObject::Image::PNG and PDF::Builder::Resource::XObject::Image::PNG_IPL for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same).</p>
<p>There is an optional PNG library (PNG_IPL) described, that gives more capability than the default one. See the PNG_IPL documentation for further information on using this library, particularly when passing a <i>filehandle</i> for the file.</p> <p><i>LA_IPL</i></p>

<pre>    $rc = $pdf-&gt;LA_IPL()
</pre>

<p>Returns 1 if the library name (package) Image::PNG::Libpng is installed, and 0 otherwise. For this optional library, this call can be used to know if it is safe to use certain functions. For example:</p>

<pre>    if ($pdf-&gt;LA_IPL() {
        # is installed and usable
    } else {
        # not available. don't use 16bps or interlaced PNG image files
    }
</pre> <h3>image_gif</h3>
<pre>    $gif = $pdf-&gt;image_gif($file, %opts)
</pre>

<p>Imports and returns a new GIF image object. $file may be either a filename or a filehandle.</p><p>See PDF::Builder::Resource::XObject::Image::GIF for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same).</p> <h3>image_svg</h3>
<pre>    $pnm = $pdf-&gt;image_svg($file, %opts)
</pre>

<p>Imports and returns a new SVG image object. $file may be a filename, a string, or a filehandle.</p><p>See PDF::Builder::Resource::XObject::Image::SVG for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same). Note that object() is preferably used rather than image(). If &quot;image&quot; determines that the image object is a processed SVG array, it simply passes it on to &quot;object&quot;.</p>
<p><b>CAUTIONS:</b> 1. If using image(), the final two (optional) parameters are <i>not</i> width and height, but instead the horizontal scale and vertical scale. 2. Results are unpredictable if allowing &quot;x&quot; and &quot;y&quot; positions to default to <i>Lower Left</i> corner at &quot;(0,0)&quot;, due to different scaling. It is best to explicitly give the &quot;x&quot; and &quot;y&quot; positions. 3. Be aware that due to different scaling, some resulting images may be much larger than expected. Account for this when setting any &quot;scale&quot; factor.</p> <p><i>LA_SVG</i></p>

<pre>    $rc = $pdf-&gt;LA_SVG()
</pre>

<p>Returns 1 if the library name (package) SVGPDF is installed, and 0 otherwise. For this optional library, this call can be used to know if it is safe to use certain functions. For example:</p>

<pre>    if ($pdf-&gt;LA_SVG() {
        # is installed and usable
    } else {
        # not available. can't use image_svg or any other SVG function
    }
</pre> <h3>image_gd</h3>
<pre>    $gdf = $pdf-&gt;image_gd($gd_object, %opts)
</pre>

<p>Imports and returns a new image object from Image::GD.</p><p>See PDF::Builder::Resource::XObject::Image::GD for additional information and &quot;examples/Content.pl&quot; for some examples of placing an image on a page (JPEG, but the principle is the same).</p> <h2>COLORSPACE METHODS</h2> <h3>colorspace</h3>
<pre>    $colorspace = $pdf-&gt;colorspace($type, @arguments)
</pre>

<p>Colorspaces can be added to a PDF to either specifically control the output color on a particular device (spot colors, device colors) or to save space by limiting the available colors to a defined color palette (web-safe palette, ACT file).</p><p>Once added to the PDF, they can be used in place of regular hex codes or named colors:</p> 
<pre>    my $pdf = PDF::Builder-&gt;new();
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;graphics();
    # Add colorspaces for a spot color and the web-safe color palette
    my $spot = $pdf-&gt;colorspace('spot', 'PANTONE Red 032 C', '#EF3340');
    my $web = $pdf-&gt;colorspace('web');
    # Fill using the spot color with 100% coverage
    $content-&gt;fill_color($spot, 1.0);
    # Stroke using the first color of the web-safe palette
    $content-&gt;stroke_color($web, 0);
    # Add a rectangle to the page
    $content-&gt;rectangle(100, 100, 200, 200);
    $content-&gt;paint();
    $pdf-&gt;save('sample.pdf');
</pre>

<p>The following types of colorspaces are supported</p>
<dl> 
<dt>spot</dt> 
<dd>Spot colors are used to instruct a device (usually a printer) to use or emulate a particular ink color ($tint) for parts of the document. An $alt_color is provided for devices (e.g. PDF viewers) that don't know how to produce the named color. It can either be an approximation of the color in RGB, CMYK, or HSV formats, or a wildly different color (e.g. 100% magenta, %0F00) to make it clear if the spot color isn't being used as expected.</dd>
</dl>

<pre>    my $spot = $pdf-&gt;colorspace('spot', $tint, $alt_color);
</pre>
<dl> 
<dt>web</dt> 
<dd>The web-safe color palette is a historical collection of colors that was used when many display devices only supported 256 colors.</dd>
</dl>

<pre>    my $web = $pdf-&gt;colorspace('web');
</pre>
<dl> 
<dt>act</dt> 
<dd>An Adobe Color Table (ACT) file provides a custom palette of colors that can be referenced by PDF graphics and text drawing commands.</dd>
</dl>

<pre>    my $act = $pdf-&gt;colorspace('act', $filename);
</pre>
<dl> 
<dt>device</dt> 
<dd>A device-specific colorspace allows for precise color output on a given device (typically a printing press), bypassing the normal color interpretation performed by raster image processors (RIPs).</dd>
</dl>

<pre>    my $devicen = $pdf-&gt;colorspace('device', @colorspaces);
</pre>

<p>Device colorspaces are also needed if you want to blend spot colors:</p>

<pre>    my $pdf = PDF::Builder-&gt;new();
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;graphics();
    # Create a two-color device colorspace
    my $yellow = $pdf-&gt;colorspace('spot', 'Yellow', '%00F0');
    my $spot = $pdf-&gt;colorspace('spot', 'PANTONE Red 032 C', '#EF3340');
    my $device = $pdf-&gt;colorspace('device', $yellow, $spot);
    # Fill using a blend of 25% yellow and 75% spot color
    $content-&gt;fill_color($device, 0.25, 0.75);
    # Stroke using 100% spot color
    $content-&gt;stroke_color($device, 0, 1);
    # Add a rectangle to the page
    $content-&gt;rectangle(100, 100, 200, 200);
    $content-&gt;paint();
    $pdf-&gt;save('sample.pdf');
</pre> <h3>colorspace_act</h3>
<pre>    $cs = $pdf-&gt;colorspace_act($file)
</pre>

<p>Returns a new colorspace object based on an Adobe Color Table file.</p><p>See PDF::Builder::Resource::ColorSpace::Indexed::ACTFile for a reference to the file format's specification.</p> <h3>colorspace_web</h3>
<pre>    $cs = $pdf-&gt;colorspace_web()
</pre>

<p>Returns a new colorspace-object based on the &quot;web-safe&quot; color palette.</p> <h3>colorspace_hue</h3>
<pre>    $cs = $pdf-&gt;colorspace_hue()
</pre>

<p>Returns a new colorspace-object based on the hue color palette.</p><p>See PDF::Builder::Resource::ColorSpace::Indexed::Hue for an explanation.</p> <h3>colorspace_separation</h3>
<pre>    $cs = $pdf-&gt;colorspace_separation($tint, $color)
</pre>

<p>Returns a new separation colorspace object based on the parameters.</p><p><i>$tint</i><i></i> can be any valid ink identifier, including but not limited to: 'Cyan', 'Magenta', 'Yellow', 'Black', 'Red', 'Green', 'Blue' or 'Orange'.</p>
<p><i>$color</i><i></i> must be a valid color specification limited to: '#rrggbb', '!hhssvv', '%ccmmyykk' or a &quot;named color&quot; (rgb).</p>
<p>The colorspace model will automatically be chosen based on the specified color.</p> <h3>colorspace_devicen</h3>
<pre>    $cs = $pdf-&gt;colorspace_devicen(\@tintCSx, $samples)
    $cs = $pdf-&gt;colorspace_devicen(\@tintCSx)
</pre>

<p>Returns a new DeviceN colorspace object based on the parameters.</p><p><b>Example:</b></p> 
<pre>    $cy = $pdf-&gt;colorspace_separation('Cyan',    '%f000');
    $ma = $pdf-&gt;colorspace_separation('Magenta', '%0f00');
    $ye = $pdf-&gt;colorspace_separation('Yellow',  '%00f0');
    $bk = $pdf-&gt;colorspace_separation('Black',   '%000f');
    $pms023 = $pdf-&gt;colorspace_separation('PANTONE 032CV', '%0ff0');
    $dncs = $pdf-&gt;colorspace_devicen( [ $cy,$ma,$ye,$bk, $pms023 ] );
</pre>

<p>The colorspace model will automatically be chosen based on the first colorspace specified.</p> <h2>BARCODE METHODS</h2>
<p>These are glue routines to the actual barcode rendering routines found elsewhere.</p> <h3>xo_* Bar Code routines</h3>
<pre>    $bc = $pdf-&gt;xo_codabar(%opts)
    $bc = $pdf-&gt;xo_code128(%opts)
    $bc = $pdf-&gt;xo_2of5int(%opts)
    $bc = $pdf-&gt;xo_3of9(%opts)
    $bc = $pdf-&gt;xo_ean13(%opts)
</pre>

<p>Creates the specified barcode object as a form XObject.</p> <h2>OTHER METHODS</h2> <h3>xo_form</h3>
<pre>    $xo = $pdf-&gt;xo_form()
</pre>

<p>Returns a new form XObject.</p> <h3>egstate</h3>
<pre>    $egs = $pdf-&gt;egstate()
</pre>

<p>Returns a new extended graphics state object, as described in PDF::Builder::Resource::ExtGState.</p> <h3>pattern</h3>
<pre>    $obj = $pdf-&gt;pattern(%opts)
</pre>

<p>Returns a new pattern object.</p> <h3>shading</h3>
<pre>    $obj = $pdf-&gt;shading(%opts)
</pre>

<p>Returns a new shading object.</p> <h3>named_destination</h3>
<pre>    $ndest = $pdf-&gt;named_destination($cat, $name, $obj)
</pre>

<p>Returns a new named destination object. $cat is the category, and is normally the string 'Dests' (it's a PDF keyword). The $name is the <b>unique</b> (within an entire PDF document) name, such as &quot;foo&quot; in the example below.</p><p>See PDF::Builder::NamedDestination for more information.</p>
<p><b>Example:</b></p> 
<pre>    my $dest = PDF::Builder::NamedDestination-&gt;new($pdf);
    #$dest-&gt;goto($page, 'xyz' =&gt; [undef, undef, undef]);  old style
    $dest-&gt;goto($page, 'xyz', (undef, undef, undef));
    $pdf-&gt;named_destination('Dests', 'foo', $dest);
</pre> <h3><b>init_state()</b></h3>
<p>Initialize 'state' variable that carries information across multiple document passes for column() call. See PDF::Builder::Content::Column_docs for documentation.</p> <h3><b>pass_start_state()</b></h3>
<p>Update 'state' variable that carries information across multiple document passes for column() call, at the beginning of each pass. See PDF::Builder::Content::Column_docs for documentation.</p>
