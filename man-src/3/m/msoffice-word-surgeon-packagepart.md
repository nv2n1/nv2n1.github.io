---
title: "MsOffice::Word::Surgeon::PackagePart(3)"
name: "msoffice-word-surgeon-packagepart"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-packagepart/"
description: "MsOffice::Word::Surgeon::PackagePart – Operations on a single part within the ZIP package of a docx document"
---

<p>MsOffice::Word::Surgeon::PackagePart – Operations on a single part within the ZIP package of a docx document</p> <h2>SYNOPSIS</h2>
<pre><code>  my $part = $surgeon-&gt;document;
  print $part-&gt;plain_text;
  $part-&gt;replace(qr[$pattern], $replacement_callback);
  $part-&gt;replace_image($image_alt_text, $image_PNG_content);
  $part-&gt;unlink_fields;
  $part-&gt;reveal_bookmarks;</code></pre><h2>DESCRIPTION</h2>
<p>This class is part of MsOffice::Word::Surgeon; it encapsulates operations for a single <i>package part</i> within the ZIP package of a &quot;.docx&quot; document. It is mostly used for the <i>document</i> part, that contains the XML representation of the main document body. However, other parts such as headers, footers, footnotes, etc. have the same internal representation and therefore the same operations can be invoked.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $part = MsOffice::Word::Surgeon::PackagePart-&gt;new(
    surgeon   =&gt; $surgeon,
    part_name =&gt; $name,
  );
</pre>
<p>Constructor for a new part object. This is called internally from MsOffice::Word::Surgeon; it is not meant to be called directly by clients.</p>
<p><i>Constructor arguments</i></p>
<dl> 
<dt>surgeon</dt> 
<dd>a weak reference to the main surgeon object</dd> 
<dt>part_name</dt> 
<dd>ZIP member name of this part</dd>
</dl>
<p><i>Other attributes</i></p>
<p>Other attributes, not passed through the constructor but generated lazily on demand, are :</p>
<dl> 
<dt>contents</dt> 
<dd>the XML contents of this part</dd> 
<dt>runs</dt> 
<dd>a decomposition of the XML contents into a collection of MsOffice::Word::Surgeon::Run objects.</dd> 
<dt>relationships</dt> 
<dd>an arrayref of Office relationships associated with this part. This information comes from a &quot;.rels&quot; member in the ZIP archive, named after the name of the package part. Array indices correspond to relationship numbers. Array values are hashrefs with keys</dd>
</dl> <dl> 
<dt>Id</dt> 
<dd>the full relationship id</dd> 
<dt>num</dt> 
<dd>the numeric part of &quot;rId&quot;</dd> 
<dt>Type</dt> 
<dd>the full reference to the XML schema for this relationship</dd> 
<dt>short_type</dt> 
<dd>only the last word of the type, e.g. 'image', 'style', etc.</dd> 
<dt>Target</dt> 
<dd>designation of the target within the ZIP file. The prefix 'word/' must be added for having a complete Zip member name.</dd>
</dl> 
<dl> 
<dt>images</dt> 
<dd>a hashref of images within this package part. Keys of the hash are image <i>alternative texts</i>. If present, the alternative <i>title</i> will be preferred; otherwise the alternative <i>description</i> will be taken (note : the <i>title</i> field was displayed in Office 2013 and 2016, but more recent versions only display the <i>description</i> field -- see MsOffice documentation &lt;https://support.microsoft.com/en-us/office/add-alternative-text-to-a-shape-picture-chart-smartart-graphic-or-other-object-44989b2a-903c-4d9a-b742-6a75b451c669&gt;). <p>Images without alternative text will not be accessible through the current Perl module.</p> <p>Values of the hash are zip member names for the corresponding image representations in &quot;.png&quot; format.</p> </dd>
</dl> <h3>Contents restitution</h3>
<p><i>contents</i></p>
<p>Returns a Perl string with the current internal XML representation of the part contents.</p>
<p><i>original_contents</i></p>
<p>Returns a Perl string with the XML representation of the part contents, as it was in the ZIP archive before any modification.</p>
<p><i>indented_contents</i></p>
<p>Returns an indented version of the XML contents, suitable for inspection in a text editor. This is produced by &quot;toString&quot; in XML::LibXML::Document and therefore is returned as an encoded byte string, not a Perl string.</p>
<p><i>plain_text</i></p>
<p>Returns the text contents of the part, without any markup. Paragraphs and breaks are converted to newlines, all other formatting instructions are ignored.</p>
<p><i>runs</i></p>
<p>Returns a list of MsOffice::Word::Surgeon::Run objects. Each of these objects holds an XML fragment; joining all fragments restores the complete document.</p>

<pre>  my $contents = join &quot;&quot;, map {$_-&gt;as_xml} $self-&gt;runs;
</pre> <h3>Modifying contents</h3>
<p><i>cleanup_XML</i></p>

<pre>  $part-&gt;cleanup_XML(%args);
</pre>
<p>Apply several other methods for removing unnecessary nodes within the internal XML. This method successively calls &quot;reduce_all_noises&quot;, &quot;unlink_fields&quot;, &quot;suppress_bookmarks&quot; and &quot;merge_runs&quot;.</p>
<p>Currently there is only one legal arg :</p>
<dl> 
<dt>&quot;no_caps&quot;</dt> 
<dd>If true, the method &quot;remove_caps_property&quot; in MsOffice::Word::Surgeon::Run is automatically called for each run object. As a result, all texts within runs with the &quot;caps&quot; property are automatically converted to uppercase.</dd>
</dl>
<p><i>reduce_noise</i></p>

<pre>  $part-&gt;reduce_noise($regex1, $regex2, ...);
</pre>
<p>This method is used for removing unnecessary information in the XML markup. It applies the given list of regexes to the whole document, suppressing matches. The final result is put back into &quot;$self-&gt;contents&quot;. Regexes may be given either as &quot;qr/.../&quot; references, or as names of builtin regexes (described below). Regexes are applied to the whole XML contents, not only to run nodes.</p>
<p><i>noise_reduction_regex</i></p>

<pre>  my $regex = $part-&gt;noise_reduction_regex($regex_name);
</pre>
<p>Returns the builtin regex corresponding to the given name. Known regexes are :</p>

<pre>  proof_checking       =&gt; qr(&lt;w:(?:proofErr[^&gt;]+|noProof/)&gt;),
  revision_ids         =&gt; qr(\sw:rsid\w+=&quot;[^&quot;]+&quot;),
  complex_script_bold  =&gt; qr(&lt;w:bCs/&gt;),
  page_breaks          =&gt; qr(&lt;w:lastRenderedPageBreak/&gt;),
  language             =&gt; qr(&lt;w:lang w:val=&quot;[^/&gt;]+/&gt;),
  empty_run_props      =&gt; qr(&lt;w:rPr&gt;&lt;/w:rPr&gt;),
  soft_hyphens         =&gt; qr(&lt;w:softHyphen/&gt;),
</pre>
<p><i>reduce_all_noises</i></p>

<pre>  $part-&gt;reduce_all_noises;
</pre>
<p>Applies all regexes from the previous method.</p>
<p><i>merge_runs</i></p>

<pre>  $part-&gt;merge_runs(no_caps =&gt; 1); # optional arg
</pre>
<p>Walks through all runs of text within the document, trying to merge adjacent runs when possible (i.e. when both runs have the same properties, and there is no other XML node inbetween).</p>
<p>This operation is a prerequisite before performing replace operations, because documents edited in MsWord often have run boundaries across sentences or even in the middle of words; so regex searches can only be successful if those artificial boundaries have been removed.</p>
<p>If the argument &quot;no_caps =&gt; 1&quot; is present, the merge operation will also convert runs with the &quot;w:caps&quot; property, putting all letters into uppercase and removing the property; this makes more merges possible.</p>
<p><i>replace</i></p>

<pre>  $part-&gt;replace($pattern, $replacement, %replacement_args);
</pre>
<p>Replaces all occurrences of $pattern regex within the text nodes by the given $replacement. This is not exactly like a search-replace operation performed within MsWord, because the search does not cross boundaries of text nodes. In order to maximize the chances of successful replacements, the &quot;cleanup_XML&quot; method is automatically called before starting the operation.</p>
<p>The argument $pattern can be either a string or a reference to a regular expression. It should not contain any capturing parentheses, because that would perturb text splitting operations.</p>
<p>The argument $replacement can be either a fixed string, or a reference to a callback subroutine that will be called for each match.</p>
<p>The %replacement_args hash can be used to pass information to the callback subroutine. That hash will be enriched with three entries :</p>
<dl> 
<dt>matched</dt> 
<dd>The string that has been matched by $pattern.</dd> 
<dt>run</dt> 
<dd>The run object in which this text resides.</dd> 
<dt>xml_before</dt> 
<dd>The XML fragment (possibly empty) found before the matched text .</dd>
</dl>
<p>The callback subroutine may return either plain text or structured XML. See &quot;SYNOPSIS&quot; in MsOffice::Word::Surgeon::Run for an example of a replacement callback.</p>
<p>The following special keys within %replacement_args are interpreted by the replace() method itself, and therefore are not passed to the callback subroutine :</p>
<dl> 
<dt>keep_xml_as_is</dt> 
<dd>if true, no call is made to the &quot;cleanup_XML&quot; method before performing the replacements</dd> 
<dt>dont_overwrite_contents</dt> 
<dd>if true, the internal XML contents is not modified in place; the new XML after performing replacements is merely returned to the caller.</dd> 
<dt>cleanup_args</dt> 
<dd>the argument should be an arrayref and will be passed to the &quot;cleanup_XML&quot; method. This is typically used as  <pre>  $part-&gt;replace($pattern, $replacement, cleanup_args =&gt; [no_caps =&gt; 1]);
    </pre> </dd>
</dl> <h3>Operations on bookmarks</h3>
<p><i>bookmark_boundaries</i></p>

<pre>  my $boundaries               = part-&gt;bookmark_boundaries;
  my ($boundaries, $final_xml) = part-&gt;bookmark_boundaries;
</pre>
<p>Parses the XML content to discover bookmark boundaries. In scalar context, returns an arrayref of MsOffice::Word::Surgeon::BookmarkBoundary objects. In list context, returns the arrayref followed by a plain string containing the final XML fragment.</p>
<p><i>suppress_bookmarks</i></p>

<pre>  $part-&gt;suppress_bookmarks(full_range =&gt; [qw/foo bar/], markup_only =&gt; qr/^_/);
</pre>
<p>Suppresses bookmarks according to the specified options :</p>
<dl> 
<dt>full_range</dt> 
<dd>For bookmark names matching this option, the bookmark will be fully suppressed (not only the start and end markers, but also any content inbetween).</dd> 
<dt>markup_only</dt> 
<dd>For bookmark names matching this option, start and end markers are suppressed, but the inner content remains.</dd>
</dl>
<p>Options may be specified as lists of strings, or regexes, or coderefs ... anything suitable to be compared through match::simple. In absence of any options, the default is &quot;markup_only =&gt; qr/./&quot;, meaning that all bookmarks markup is suppressed.</p>
<p>Removing bookmarks is useful because MsWord may silently insert bookmarks in unexpected places; therefore some searches within the text may fail because of such bookmarks.</p>
<p>The &quot;full_range&quot; option is especially convenient for removing bookmarks associated with ASK fields. Such bookmarks contain ranges of text that are never displayed by MsWord.</p>
<p><i>reveal_bookmarks</i></p>

<pre>  $part-&gt;reveal_bookmarks(color =&gt; 'green');
</pre>
<p>Usually bookmarks boundaries in MsWord are not visible; the only way to have a visual clue is to turn on an option in Advanced / Show document content / Show bookmarks &lt;https://support.microsoft.com/en-gb/office/troubleshoot-bookmarks-9cad566f-913d-49c6-8d37-c21e0e8d6db0&gt; -- but this only displays where bookmarks start and end, without the names of the bookmarks.</p>
<p>The reveal_bookmarks() method will insert a visible run before each bookmark start and after each bookmark end, showing the bookmark name. This is an interesting tool for documenting where bookmarks are located in an existing document.</p>
<p>Options to this method are :</p>
<dl> 
<dt>color</dt> 
<dd>The highlighting color for visible marks. This should be a valid highlighting color, i.e black, blue, cyan, darkBlue, darkCyan, darkGray, darkGreen, darkMagenta, darkRed, darkYellow, green, lightGray, magenta, none, red, white or yellow. Default is yellow.</dd> 
<dt>props</dt> 
<dd>A string in &quot;sprintf&quot; format for building the XML to be inserted in &quot;&lt;w:rPr&gt;&quot; node when displaying bookmarks marks, i.e. the style for displaying such marks. The default is just a highlighting property : &quot;&lt;w:highlight w:val=&quot;%s&quot;/&gt;&quot;.</dd> 
<dt>start</dt> 
<dd>A string in &quot;sprintf&quot; format for generating text before a bookmark start. Default is &quot;&lt;%s&gt;&quot;.</dd> 
<dt>end</dt> 
<dd>A string in &quot;sprintf&quot; format for generating text after a bookmark end. Default is &quot;&lt;/%s&gt;&quot;.</dd> 
<dt>ignore</dt> 
<dd>A regexp for deciding which bookmarks will not be revealed. Default is &quot;qr/^_/&quot;, because bookmarks with an initial underscore are usually technical bookmarks inserted automatically by MsWord, such as &quot;_GoBack&quot; or &quot;_Toc53196147&quot;.</dd>
</dl> <h3>Operations on fields</h3>
<p><i>fields</i></p>

<pre>  my $fields               = part-&gt;fields;
  my ($fields, $final_xml) = part-&gt;fields;
</pre>
<p>Parses the XML content to discover MsWord fields. In scalar context, returns an arrayref of MsOffice::Word::Surgeon::Field objects. In list context, returns the arrayref followed by a plain string containing the final XML fragment.</p>
<p><i>replace_fields</i></p>

<pre>  my $field_replacer = sub {my ($code, $result) = @_; return &quot;...&quot;;};
  $part-&gt;replace_fields($field_replacer);
</pre>
<p>Replaces MsWord fields by the product of the $field_replacer callback. The callback receives two arguments :</p>
<dl> 
<dt>$code</dt> 
<dd>A plain string containing the field's full code instruction, i.e a keyword followed by optional arguments and switches, including initial and final spaces. Embedded fields are represented in curly braces, like for example <p>&quot;IF { DOCPROPERTY foo } = &quot;bar&quot; &quot;is bar&quot; &quot;is not bar&quot;&quot;.</p> </dd> 
<dt>$result</dt> 
<dd>An XML fragment containing the current value for the field.</dd>
</dl>
<p>The callback should return an XML fragment suitable to be inserted within an MsWord <i>run</i>.</p>
<p><i>reveal_fields</i></p>

<pre>  $part-&gt;reveal_fields;
</pre>
<p>Replaces each field with a textual representation of its code instruction, embedded in curly braces.</p>
<p><i>unlink_fields</i></p>

<pre>  $part-&gt;unlink_fields;
</pre>
<p>Replaces each field with its current result, i.e removing the code instruction. This is the equivalent of performing Ctrl-Shift-F9 in MsWord on the whole document.</p> <h3>Operations on images</h3>
<p><i>replace_image</i></p>

<pre>  $part-&gt;replace_image($image_alt_text, $image_PNG_content);
</pre>
<p>Replaces an existing PNG image by a new image. All features of the old image will be preserved (size, positioning, border, etc.) -- only the image itself will be replaced. The $image_alt_text must correspond to the <i>alternative text</i> set in Word for this image.</p>
<p>This operation replaces a ZIP member within the &quot;.docx&quot; file. If several XML nodes refer to the <i>same</i> ZIP member, i.e. if the same image is displayed at several locations, the new image will appear at all locations, even if they do not have the same alternative text -- unfortunately this module currently has no facility for duplicating an existing image into separate instances. So if your intent is to only replace one instance of the image, your original document should contain several distinct copies of the &quot;.PNG&quot; file.</p>
<p><i>add_image</i></p>

<pre>  my $rId = $part-&gt;add_image($image_PNG_content);
</pre>
<p>Stores the given PNG image within the ZIP file, adds it as a relationship to the current part, and returns the relationship id. This operation is not sufficient to make the image visible in Word : it just stores the image, but you still have to insert a proper &quot;drawing&quot; node in the contents XML, using the $rId. Future versions of this module may offer helper methods for that purpose; currently it must be done by hand.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
