---
title: "CAM::PDF(3)"
name: "cam-pdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf/"
description: "CAM::PDF – PDF manipulation library"
---

<p>CAM::PDF – PDF manipulation library</p> <h2>LICENSE</h2>
<p>Copyright 2002-2006 Clotho Advanced Media, Inc., &lt;http://www.clotho.com/&gt;</p>
<p>Copyright 2007-2008 Chris Dolan</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    
    my $pdf = CAM::PDF-&gt;new('test1.pdf');
    
    my $page1 = $pdf-&gt;getPageContent(1);
    [ ... mess with page ... ]
    $pdf-&gt;setPageContent(1, $page1);
    [ ... create some new content ... ]
    $pdf-&gt;appendPageContent(1, $newcontent);
    
    my $anotherpdf = CAM::PDF-&gt;new('test2.pdf');
    $pdf-&gt;appendPDF($anotherpdf);
    
    my @prefs = $pdf-&gt;getPrefs();
    $prefs[$CAM::PDF::PREF_OPASS] = 'mypassword';
    $prefs[$CAM::PDF::PREF_UPASS] = 'mypassword';
    $pdf-&gt;setPrefs(@prefs);
    
    $pdf-&gt;cleanoutput('out1.pdf');
    print $pdf-&gt;toPDF();</code></pre><p>Many example programs are included in this distribution to do useful tasks. See the "bin" subdirectory.</p><h2>DESCRIPTION</h2>
<p>This package reads and writes any document that conforms to the PDF specification generously provided by Adobe at &lt;http://partners.adobe.com/public/developer/pdf/index_reference.html&gt; (link last checked Oct 2005).</p>
<p>The file format through PDF 1.5 is well-supported, with the exception of the &quot;linearized&quot; or &quot;optimized&quot; output format, which this module can read but not write. Many specific aspects of the document model are not manipulable with this package (like fonts), but if the input document is correctly written, then this module will preserve the model integrity.</p>
<p>The PDF writing feature saves as PDF 1.4-compatible. That means that we cannot write compressed object streams. The consequence is that reading and then writing a PDF 1.5+ document may enlarge the resulting file by a fair margin.</p>
<p>This library grants you some power over the PDF security model. Note that applications editing PDF documents via this library MUST respect the security preferences of the document. Any violation of this respect is contrary to Adobe's intellectual property position, as stated in the reference manual at the above URL.</p>
<p>Technical detail regarding corrupt PDFs: This library adheres strictly to the PDF specification. Adobe's Acrobat Reader is more lenient, allowing some corrupted PDFs to be viewable. Therefore, it is possible that some PDFs may be readable by Acrobat that are illegible to this library. In particular, files which have had line endings converted to or from DOS/Windows style (i.e. CR-NL) may be rendered unusable even though Acrobat does not complain. Future library versions may relax the parser, but not yet.</p> <h2>API</h2> <h3>Functions intended to be used externally</h3>
<pre> $self = CAM::PDF-&gt;new(content | filename | '-')
 $self-&gt;toPDF()
 $self-&gt;needsSave()
 $self-&gt;save()
 $self-&gt;cleansave()
 $self-&gt;output(filename | '-')
 $self-&gt;cleanoutput(filename | '-')
 $self-&gt;previousRevision()
 $self-&gt;allRevisions()
 $self-&gt;preserveOrder()
 $self-&gt;appendObject(olddoc, oldnum, [follow=(1|0)])
 $self-&gt;replaceObject(newnum, olddoc, oldnum, [follow=(1|0)])
    (olddoc can be undef in the above for adding new objects)
 $self-&gt;numPages()
 $self-&gt;getPageText(pagenum)
 $self-&gt;getPageDimensions(pagenum)
 $self-&gt;getPageContent(pagenum)
 $self-&gt;setPageContent(pagenum, content)
 $self-&gt;appendPageContent(pagenum, content)
 $self-&gt;deletePage(pagenum)
 $self-&gt;deletePages(pagenum, pagenum, ...)
 $self-&gt;extractPages(pagenum, pagenum, ...)
 $self-&gt;appendPDF(CAM::PDF object)
 $self-&gt;prependPDF(CAM::PDF object)
 $self-&gt;wrapString(string, width, fontsize, page, fontlabel)
 $self-&gt;getFontNames(pagenum)
 $self-&gt;addFont(page, fontname, fontlabel, [fontmetrics])
 $self-&gt;deEmbedFont(page, fontname, [newfontname])
 $self-&gt;deEmbedFontByBaseName(page, basename, [newfont])
 $self-&gt;getPrefs()
 $self-&gt;setPrefs()
 $self-&gt;canPrint()
 $self-&gt;canModify()
 $self-&gt;canCopy()
 $self-&gt;canAdd()
 $self-&gt;getFormFieldList()
 $self-&gt;fillFormFields(fieldname, value, [fieldname, value, ...])
   or $self-&gt;fillFormFields(%values)
 $self-&gt;clearFormFieldTriggers(fieldname, fieldname, ...)
</pre>
<p>Note: 'clean' as in <b>cleansave()</b> and <b>cleanobject()</b> means write a fresh PDF document. The alternative (e.g. <b>save()</b>) reuses the existing doc and just appends to it. Also note that 'clean' functions sort the objects numerically. If you prefer that the new PDF docs more closely resemble the old ones, call <b>preserveOrder()</b> before <b>cleansave()</b> or <b>cleanobject()</b>.</p> <h3>Slightly less external, but useful, functions</h3>
<pre> $self-&gt;toString()
 $self-&gt;getPage(pagenum)
 $self-&gt;getFont(pagenum, fontname)
 $self-&gt;getFonts(pagenum)
 $self-&gt;getStringWidth(fontdict, string)
 $self-&gt;getFormField(fieldname)
 $self-&gt;getFormFieldDict(object)
 $self-&gt;isLinearized()
 $self-&gt;decodeObject(objectnum)
 $self-&gt;decodeAll(any-node)
 $self-&gt;decodeOne(dict-node)
 $self-&gt;encodeObject(objectnum, filter)
 $self-&gt;encodeOne(any-node, filter)
 $self-&gt;changeString(obj-node, hashref)
</pre> <h3>Deeper utilities</h3>
<pre> $self-&gt;pageAddName(pagenum, name, objectnum)
 $self-&gt;getPageObjnum(pagenum)
 $self-&gt;getPropertyNames(pagenum)
 $self-&gt;getProperty(pagenum, propname)
 $self-&gt;getValue(any-node)
 $self-&gt;dereference(objectnum)  or $self-&gt;dereference(name,pagenum)
 $self-&gt;deleteObject(objectnum)
 $self-&gt;copyObject(obj-node)
 $self-&gt;cacheObjects()
 $self-&gt;setObjNum(obj-node, num)
 $self-&gt;getRefList(obj-node)
 $self-&gt;changeRefKeys(obj-node, hashref)
</pre> <h3>More rarely needed utilities</h3>
<pre> $self-&gt;getObjValue(objectnum)
</pre> <h3>Routines that should not be called</h3>
<pre> $self-&gt;_startdoc()
 $self-&gt;delinearlize()
 $self-&gt;build*()
 $self-&gt;parse*()
 $self-&gt;write*()
 $self-&gt;*CB()
 $self-&gt;traverse()
 $self-&gt;fixDecode()
 $self-&gt;abbrevInlineImage()
 $self-&gt;unabbrevInlineImage()
 $self-&gt;cleanse()
 $self-&gt;clean()
 $self-&gt;createID()
</pre> <h2>FUNCTIONS</h2> <h3>Object creation/manipulation</h3>
<dl> 
<dt>$doc-&gt;new($package, $content)</dt> 
 
<dt>$doc-&gt;new($package, $content, $ownerpass, $userpass)</dt> 
 
<dt>$doc-&gt;new($package, $content, $ownerpass, $userpass, $prompt)</dt> 
 
<dt>$doc-&gt;new($package, $content, $ownerpass, $userpass, $options)</dt> 
<dd>Instantiate a new CAM::PDF object. $content can be a document in a string, a filename, or '-'. The latter indicates that the document should be read from standard input. If the document is password protected, the passwords should be passed as additional arguments. If they are not known, a boolean $prompt argument allows the programmer to suggest that the constructor prompt the user for a password. This is rudimentary prompting: passwords are in the clear on the console. <p>This constructor takes an optional final argument which is a hash reference. This hash can contain any of the following optional parameters:</p> </dd>
</dl> <dl> 
<dt>prompt_for_password =&gt; $boolean</dt> 
<dd>This is the same as the $prompt argument described above.</dd> 
<dt>fault_tolerant =&gt; $boolean</dt> 
<dd>This flag causes the instance to be more lenient when reading the input PDF. Currently, this only affects PDFs which cannot be successfully decrypted.</dd>
</dl> 
<dl> 
<dt>$doc-&gt;<b>toPDF()</b></dt> 
<dd>Serializes the data structure as a PDF document stream and returns as in a scalar.</dd> 
<dt>$doc-&gt;<b>toString()</b></dt> 
<dd>Returns a serialized representation of the data structure. Implemented via Data::Dumper.</dd>
</dl> <h3>Document reading</h3>
<p>(all of these functions are intended for internal only)</p>
<dl> 
<dt>$doc-&gt;<b>getRootDict()</b></dt> 
<dd>Returns the Root dictionary for the PDF.</dd> 
<dt>$doc-&gt;<b>getPagesDict()</b></dt> 
<dd>Returns the root Pages dictionary for the PDF.</dd> 
<dt>$doc-&gt;parseObj($string)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return an object Node. This can be called as a class method in most circumstances, but is intended as an instance method.</p> </dd> 
<dt>$doc-&gt;parseInlineImage($string)</dt> 
 
<dt>$doc-&gt;parseInlineImage($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseInlineImage($string, $objnum, $gennum)</dt> 
<dd>Given a fragment of PDF page content, parse it and return an object Node. This can be called as a class method in some cases, but is intended as an instance method.</dd> 
<dt>$doc-&gt;writeInlineImage($objectnode)</dt> 
<dd>This is the inverse of <b>parseInlineImage()</b>, intended for use only in the CAM::PDF::Content class.</dd> 
<dt>$doc-&gt;parseStream($string, $objnum, $gennum, $dictnode)</dt> 
<dd>This should only be used by <b>parseObj()</b>, or other specialized cases. <p>Given a fragment of PDF page content, parse it and return a stream Node. This can be called as a class method in most circumstances, but is intended as an instance method.</p> <p>The dictionary Node argument is typically the body of the object Node that precedes this stream.</p> </dd> 
<dt>$doc-&gt;parseDict($string)</dt> 
 
<dt>$doc-&gt;parseDict($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseDict($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return an dictionary Node. This can be called as a class method in most circumstances, but is intended as an instance method.</p> </dd> 
<dt>$doc-&gt;parseArray($string)</dt> 
 
<dt>$doc-&gt;parseArray($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseArray($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return an array Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseLabel($string)</dt> 
 
<dt>$doc-&gt;parseLabel($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseLabel($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a label Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseRef($string)</dt> 
 
<dt>$doc-&gt;parseRef($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseRef($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a reference Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseNum($string)</dt> 
 
<dt>$doc-&gt;parseNum($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseNum($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a number Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseString($string)</dt> 
 
<dt>$doc-&gt;parseString($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseString($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a string Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseHexString($string)</dt> 
 
<dt>$doc-&gt;parseHexString($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseHexString($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a hex string Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseBoolean($string)</dt> 
 
<dt>$doc-&gt;parseBoolean($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseBoolean($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a boolean Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseNull($string)</dt> 
 
<dt>$doc-&gt;parseNull($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseNull($string, $objnum, $gennum)</dt> 
<dd>Use <b>parseAny()</b> instead of this, if possible. <p>Given a fragment of PDF page content, parse it and return a null Node. This can be called as a class or instance method.</p> </dd> 
<dt>$doc-&gt;parseAny($string)</dt> 
 
<dt>$doc-&gt;parseAny($string, $objnum)</dt> 
 
<dt>$doc-&gt;parseAny($string, $objnum, $gennum)</dt> 
<dd>Given a fragment of PDF page content, parse it and return a Node of the appropriate type. This can be called as a class or instance method.</dd>
</dl> <h3>Data Accessors</h3>
<dl> 
<dt>$doc-&gt;getValue($object)</dt> 
<dd><i>For INTERNAL use</i> <p>Dereference a data object, return a value. Given an node object of any kind, returns raw scalar object: hashref, arrayref, string, number. This function follows all references, and descends into all objects.</p> </dd> 
<dt>$doc-&gt;getObjValue($objectnum)</dt> 
<dd><i>For INTERNAL use</i> <p>Dereference a data object, and return a value. Behaves just like the <b>getValue()</b> function, but used when all you know is the object number.</p> </dd> 
<dt>$doc-&gt;dereference($objectnum)</dt> 
 
<dt>$doc-&gt;dereference($name, $pagenum)</dt> 
<dd><i>For INTERNAL use</i> <p>Dereference a data object, return a PDF object as a node. This function makes heavy use of the internal object cache. Most (if not all) object requests should go through this function.</p> <p>$name should look something like '/R12'.</p> </dd> 
<dt>$doc-&gt;getPropertyNames($pagenum)</dt> 
 
<dt>$doc-&gt;getProperty($pagenum, $propertyname)</dt> 
<dd>Each PDF page contains a list of resources that it uses (images, fonts, etc). <b>getPropertyNames()</b> returns an array of the names of those resources. <b>getProperty()</b> returns a node representing a named property (most likely a reference node).</dd> 
<dt>$doc-&gt;getFont($pagenum, $fontname)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns a dictionary for a given font identified by its label, referenced by page.</p> </dd> 
<dt>$doc-&gt;getFontNames($pagenum)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns a list of fonts for a given page.</p> </dd> 
<dt>$doc-&gt;getFonts($pagenum)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns an array of font objects for a given page.</p> </dd> 
<dt>$doc-&gt;getFontByBaseName($pagenum, $fontname)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns a dictionary for a given font, referenced by page and the name of the base font.</p> </dd> 
<dt>$doc-&gt;getFontMetrics($properties $fontname)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns a data structure representing the font metrics for the named font. The property list is the results of something like the following:</p>  <pre>  $self-&gt;_buildNameTable($pagenum);
  my $properties = $self-&gt;{Names}-&gt;{$pagenum};
    </pre> <p>Alternatively, if you know the page number, it might be easier to do:</p>  <pre>  my $font = $self-&gt;dereference($fontlabel, $pagenum);
  my $fontmetrics = $font-&gt;{value}-&gt;{value};
    </pre> <p>where the $fontlabel is something like '/Helv'. The <b>getFontMetrics()</b> method is useful in the cases where you've forgotten which page number you are working on (e.g. in CAM::PDF::GS), or if your property list isn't part of any page (e.g. working with form field annotation objects).</p> </dd> 
<dt>$doc-&gt;addFont($pagenum, $fontname, $fontlabel)</dt> 
 
<dt>$doc-&gt;addFont($pagenum, $fontname, $fontlabel, $fontmetrics)</dt> 
<dd>Adds a reference to the specified font to the page. <p>If a font metrics hash is supplied (it is required for a font other than the 14 core fonts), then it is cloned and inserted into the new font structure. Note that if those font metrics contain references (e.g. to the &quot;FontDescriptor&quot;), the referred objects are not copied -- you must do that part yourself.</p> <p>For Type1 fonts, the font metrics must minimally contain the following fields: &quot;Subtype&quot;, &quot;FirstChar&quot;, &quot;LastChar&quot;, &quot;Widths&quot;, &quot;FontDescriptor&quot;.</p> </dd> 
<dt>$doc-&gt;deEmbedFont($pagenum, $fontname)</dt> 
 
<dt>$doc-&gt;deEmbedFont($pagenum, $fontname, $basefont)</dt> 
<dd>Removes embedded font data, leaving font reference intact. Returns true if the font exists and 1) font is not embedded or 2) embedded data was successfully discarded. Returns false if the font does not exist, or the embedded data could not be discarded. <p>The optional $basefont parameter allows you to change the font. This is useful when some applications embed a standard font (see below) and give it a funny name, like &quot;SYLXNP+Helvetica&quot;. In this example, it's important to change the basename back to the standard &quot;Helvetica&quot; when de-embedding.</p> <p>De-embedding the font does NOT remove it from the PDF document, it just removes references to it. To get a size reduction by throwing away unused font data, you should use the following code sometime after this method.</p>  <pre>  $self-&gt;cleanse();
    </pre> <p>For reference, the standard fonts are &quot;Times-Roman&quot;, &quot;Helvetica&quot;, and &quot;Courier&quot; (and their bold, italic and bold-italic forms) plus &quot;Symbol&quot; and &quot;Zapfdingbats&quot;. (Adobe PDF Reference v1.4, p.319)</p> </dd> 
<dt>$doc-&gt;deEmbedFontByBaseName($pagenum, $fontname)</dt> 
 
<dt>$doc-&gt;deEmbedFontByBaseName($pagenum, $fontname, $basefont)</dt> 
<dd>Just like <b>deEmbedFont()</b>, except that the font name parameter refers to the name of the current base font instead of the PDF label for the font.</dd> 
<dt>$doc-&gt;wrapString($string, $width, $fontsize, $fontmetrics)</dt> 
 
<dt>$doc-&gt;wrapString($string, $width, $fontsize, $pagenum, $fontlabel)</dt> 
<dd>Returns an array of strings wrapped to the specified width.</dd> 
<dt>$doc-&gt;getStringWidth($fontmetrics, $string)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns the width of the string, using the font metrics if possible.</p> </dd> 
<dt>$doc-&gt;<b>numPages()</b></dt> 
<dd>Returns the number of pages in the PDF document.</dd> 
<dt>$doc-&gt;getPage($pagenum)</dt> 
<dd><i>For INTERNAL use</i> <p>Returns a dictionary for a given numbered page.</p> </dd> 
<dt>$doc-&gt;getPageObjnum($pagenum)</dt> 
<dd><i>For INTERNAL use</i> <p>Return the number of the PDF object in which the specified page occurs.</p> </dd> 
<dt>$doc-&gt;getPageText($pagenum)</dt> 
<dd>Extracts the text from a PDF page as a string.</dd> 
<dt>$doc-&gt;getPageContentTree($pagenum)</dt> 
<dd>Retrieves a parsed page content data structure, or undef if there is a syntax error or if the page does not exist.</dd> 
<dt>$doc-&gt;getPageContent($pagenum)</dt> 
<dd>Return a string with the layout contents of one page.</dd> 
<dt>$doc-&gt;getPageDimensions($pagenum)</dt> 
<dd>Returns an array of &quot;x&quot;, &quot;y&quot;, &quot;width&quot; and &quot;height&quot; numbers that define the dimensions of the specified page in points (1/72 inches). Technically, this is the &quot;MediaBox&quot; dimensions, which explains why it's possible for &quot;x&quot; and &quot;y&quot; to be non-zero, but that's a rare case. <p>For example, given a simple 8.5 by 11 inch page, this method will return &quot;(0,0,612,792)&quot;.</p> <p>This method will <b>die()</b> if the specified page number does not exist.</p> </dd> 
<dt>$doc-&gt;getName($object)</dt> 
<dd><i>For INTERNAL use</i> <p>Given a PDF object reference, return it's name, if it has one. This is useful for indirect references to images in particular.</p> </dd> 
<dt>$doc-&gt;<b>getPrefs()</b></dt> 
<dd>Return an array of security information for the document:  <pre>  owner password
  user password
  print boolean
  modify boolean
  copy boolean
  add boolean
    </pre> <p>See the PDF reference for the intended use of the latter four booleans.</p> <p>This module publishes the array indices of these values for your convenience:</p>  <pre>  $CAM::PDF::PREF_OPASS
  $CAM::PDF::PREF_UPASS
  $CAM::PDF::PREF_PRINT
  $CAM::PDF::PREF_MODIFY
  $CAM::PDF::PREF_COPY
  $CAM::PDF::PREF_ADD
    </pre> <p>So, you can retrieve the value of the Copy boolean via:</p>  <pre>  my ($canCopy) = ($self-&gt;getPrefs())[$CAM::PDF::PREF_COPY];
    </pre> </dd> 
<dt>$doc-&gt;<b>canPrint()</b></dt> 
<dd>Return a boolean indicating whether the Print permission is enabled on the PDF.</dd> 
<dt>$doc-&gt;<b>canModify()</b></dt> 
<dd>Return a boolean indicating whether the Modify permission is enabled on the PDF.</dd> 
<dt>$doc-&gt;<b>canCopy()</b></dt> 
<dd>Return a boolean indicating whether the Copy permission is enabled on the PDF.</dd> 
<dt>$doc-&gt;<b>canAdd()</b></dt> 
<dd>Return a boolean indicating whether the Add permission is enabled on the PDF.</dd> 
<dt>$doc-&gt;<b>getFormFieldList()</b></dt> 
<dd>Return an array of the names of all of the PDF form fields. The names are the full hierarchical names constructed as explained in the PDF reference manual. These names are useful for the <b>fillFormFields()</b> function.</dd> 
<dt>$doc-&gt;getFormField($name)</dt> 
<dd><i>For INTERNAL use</i> <p>Return the object containing the form field definition for the specified field name. $name can be either the full name or the &quot;short/alternate&quot; name.</p> </dd> 
<dt>$doc-&gt;getFormFieldDict($formfieldobject)</dt> 
<dd><i>For INTERNAL use</i> <p>Return a hash reference representing the accumulated property list for a form field, including all of it's inherited properties. This should be treated as a read-only hash! It ONLY retrieves the properties it knows about.</p> </dd>
</dl> <h3>Data/Object Manipulation</h3>
<dl> 
<dt>$doc-&gt;setPrefs($ownerpass, $userpass, $print?, $modify?, $copy?, $add?)</dt> 
<dd>Alter the document's security information. Note that modifying these parameters must be done respecting the intellectual property of the original document. See Adobe's statement in the introduction of the reference manual. <p><b>Important Note:</b> Most PDF readers (Acrobat, Preview.app) only offer one password field for opening documents. So, if the $ownerpass and $userpass are different, those applications cannot read the documents. (Perhaps this is a bug in CAM::PDF?)</p> <p>Note: any omitted booleans default to false. So, these two are equivalent:</p>  <pre>    $doc-&gt;setPrefs('password', 'password');
    $doc-&gt;setPrefs('password', 'password', 0, 0, 0, 0);
    </pre> </dd> 
<dt>$doc-&gt;setName($object, $name)</dt> 
<dd><i>For INTERNAL use</i> <p>Change the name of a PDF object structure.</p> </dd> 
<dt>$doc-&gt;removeName($object)</dt> 
<dd><i>For INTERNAL use</i> <p>Delete the name of a PDF object structure.</p> </dd> 
<dt>$doc-&gt;pageAddName($pagenum, $name, $objectnum)</dt> 
<dd><i>For INTERNAL use</i> <p>Append a named object to the metadata for a given page.</p> </dd> 
<dt>$doc-&gt;setPageContent($pagenum, $content)</dt> 
 
<dt>$doc-&gt;setPageContent($pagenum, $tree-&gt;toString)</dt> 
<dd>Replace the content of the specified page with a new version. This function is often used after the <b>getPageContent()</b> function and some manipulation of the returned string from that function. <p>If your content is a parsed tree (i.e. the result of getPageContentTree) then you should serialize it via toString first.</p> </dd> 
<dt>$doc-&gt;appendPageContent($pagenum, $content)</dt> 
<dd>Add more content to the specified page. Note that this function does NOT do any page metadata work for you (like creating font objects for any newly defined fonts).</dd> 
<dt>$doc-&gt;extractPages($pages...)</dt> 
<dd>Remove all pages from the PDF except the specified ones. Like <b>deletePages()</b>, the pages can be multiple arguments, comma separated lists, ranges (open or closed).</dd> 
<dt>$doc-&gt;deletePages($pages...)</dt> 
<dd>Remove the specified pages from the PDF. The pages can be multiple arguments, comma separated lists, ranges (open or closed).</dd> 
<dt>$doc-&gt;deletePage($pagenum)</dt> 
<dd>Remove the specified page from the PDF. If the PDF has only one page, this method will fail.</dd> 
<dt>$doc-&gt;decachePages($pagenum, $pagenum, ...)</dt> 
<dd>Clears cached copies of the specified page data structures. This is useful if an operation has been performed that changes a page.</dd> 
<dt>$doc-&gt;addPageResources($pagenum, $resourcehash)</dt> 
<dd>Add the resources from the given object to the page resource dictionary. If the page does not have a resource dictionary, create one. This function avoids duplicating resources where feasible.</dd> 
<dt>$doc-&gt;appendPDF($pdf)</dt> 
<dd>Append pages from another PDF document to this one. No optimization is done -- the pieces are just appended and the internal table of contents is updated. <p>Note that this can break documents with annotations. See the <i>appendpdf.pl</i> script for a workaround.</p> </dd> 
<dt>$doc-&gt;prependPDF($pdf)</dt> 
<dd>Just like <b>appendPDF()</b> except the new document is inserted on page 1 instead of at the end.</dd> 
<dt>$doc-&gt;duplicatePage($pagenum)</dt> 
 
<dt>$doc-&gt;duplicatePage($pagenum, $leaveblank)</dt> 
<dd>Inserts an identical copy of the specified page into the document. The new page's number will be &quot;$pagenum + 1&quot;. <p>If $leaveblank is true, the new page does not get any content. Thus, the document is broken until you subsequently call <b>setPageContent()</b>.</p> </dd> 
<dt>$doc-&gt;createStreamObject($content)</dt> 
 
<dt>$doc-&gt;createStreamObject($content, $filter ...)</dt> 
<dd><i>For INTERNAL use</i> <p>Create a new Stream object. This object is NOT added to the document. Use the <b>appendObject()</b> function to do that after calling this function.</p> </dd> 
<dt>$doc-&gt;<b>uninlineImages()</b></dt> 
 
<dt>$doc-&gt;uninlineImages($pagenum)</dt> 
<dd>Search the content of the specified page (or all pages if the page number is omitted) for embedded images. If there are any, replace them with indirect objects. This procedure uses heuristics to detect in-line images, and is subject to confusion in extremely rare cases of text that uses &quot;BI&quot; and &quot;ID&quot; a lot.</dd> 
<dt>$doc-&gt;appendObject($doc, $objectnum, $recurse?)</dt> 
 
<dt>$doc-&gt;appendObject($undef, $object, $recurse?)</dt> 
<dd>Duplicate an object from another PDF document and add it to this document, optionally descending into the object and copying any other objects it references. <p>Like <b>replaceObject()</b>, the second form allows you to append a newly-created block to the PDF.</p> </dd> 
<dt>$doc-&gt;replaceObject($objectnum, $doc, $objectnum, $recurse?)</dt> 
 
<dt>$doc-&gt;replaceObject($objectnum, $undef, $object)</dt> 
<dd>Duplicate an object from another PDF document and insert it into this document, replacing an existing object. Optionally descend into the original object and copy any other objects it references. <p>If the other document is undefined, then the object to copy is taken to be an anonymous object that is not part of any other document. This is useful when you've just created that anonymous object.</p> </dd> 
<dt>$doc-&gt;deleteObject($objectnum)</dt> 
<dd>Remove an object from the document. This function does NOT take care of dependencies on this object.</dd> 
<dt>$doc-&gt;<b>cleanse()</b></dt> 
<dd>Remove unused objects. <i>WARNING:</i> this function breaks some PDF documents because it removes objects that are strictly part of the page model hierarchy, but which are required anyway (like some font definition objects).</dd> 
<dt>$doc-&gt;<b>createID()</b></dt> 
<dd><i>For INTERNAL use</i> <p>Generate a new document ID. Contrary the Adobe recommendation, this is a random number.</p> </dd> 
<dt>$doc-&gt;fillFormFields($name =&gt; $value, ...)</dt> 
 
<dt>$doc-&gt;fillFormFields($opts_hash, $name =&gt; $value, ...)</dt> 
<dd>Set the default values of PDF form fields. The name should be the full hierarchical name of the field as output by the <b>getFormFieldList()</b> function. The argument list can be a hash if you like. A simple way to use this function is something like this:  <pre>    my %fields = (fname =&gt; 'John', lname =&gt; 'Smith', state =&gt; 'WI');
    $field{zip} = 53703;
    $self-&gt;fillFormFields(%fields);
    </pre> <p>If the first argument is a hash reference, it is interpreted as options for how to render the filled data:</p> </dd>
</dl> <dl> 
<dt>background_color =&lt; 'none' | $gray | [$r, $g, $b]</dt> 
<dd>Specify the background color for the text field.</dd> 
<dt>max_autoscale_fontsize =&lt; $size</dt> 
 
<dt>min_autoscale_fontsize =&lt; $size</dt> 
<dd>If the form field is set to auto-size the text to fit, then you may use these options to constrain the limits of that autoscaling. Otherwise, for example, a very long string will become arbitrarily small to fit in the box.</dd>
</dl> 
<dl> 
<dt>$doc-&gt;clearFormFieldTriggers($name, $name, ...)</dt> 
<dd>Disable any triggers set on data entry for the specified form field names. This is useful in the case where, for example, the data entry Javascript forbids punctuation and you want to prefill with a hyphenated word. If you don't clear the trigger, the prefill may not happen.</dd> 
<dt>$doc-&gt;<b>clearAnnotations()</b></dt> 
<dd>Remove all annotations from the document. If form fields are encountered, their text is added to the appropriate page.</dd> 
<dt>$doc-&gt;<b>previousRevision()</b></dt> 
<dd>If this PDF was previously saved in append mode (that is, if &quot;clean()&quot; was not invoked on it), return a new instance representing that previous version. Otherwise return void. If this is an encrypted PDF, this method assumes that previous revisions were encrypted with the same password, which may be an incorrect assumption.</dd> 
<dt>$doc-&gt;<b>allRevisions()</b></dt> 
<dd>Accumulate CAM::PDF instances returned by &quot;previousRevision&quot; until there are no more previous revisions. Returns a list of instances from newest to oldest including this instance as the newest.</dd>
</dl> <h3>Document Writing</h3>
<dl> 
<dt>$doc-&gt;<b>preserveOrder()</b></dt> 
<dd>Try to recreate the original document as much as possible. This may help in recreating documents which use undocumented tricks of saving font information in adjacent objects.</dd> 
<dt>$doc-&gt;<b>isLinearized()</b></dt> 
<dd>Returns a boolean indicating whether this PDF is linearized (aka &quot;optimized&quot;).</dd> 
<dt>$doc-&gt;<b>delinearize()</b></dt> 
<dd><i>For INTERNAL use</i> <p>Undo the tweaks used to make the document 'optimized'. This function is automatically called on every save or output since this library does not yet support linearized documents.</p> </dd> 
<dt>$doc-&gt;<b>clean()</b></dt> 
<dd>Cache all parts of the document and throw away it's old structure. This is useful for writing PDFs anew, instead of simply appending changes to the existing documents. This is called by <b>cleansave()</b> and <b>cleanoutput()</b>.</dd> 
<dt>$doc-&gt;<b>needsSave()</b></dt> 
<dd>Returns a boolean indicating whether the <b>save()</b> method needs to be called. Like <b>save()</b>, this has nothing to do with whether the document has been saved to disk, but whether the in-memory representation of the document has been serialized.</dd> 
<dt>$doc-&gt;<b>save()</b></dt> 
<dd>Serialize the document into a single string. All changed document elements are normalized, and a new index and an updated trailer are created. <p>This function operates solely in memory. It DOES NOT write the document to a file. See the <b>output()</b> function for that.</p> </dd> 
<dt>$doc-&gt;<b>cleansave()</b></dt> 
<dd>Call the <b>clean()</b> function, then call the <b>save()</b> function.</dd> 
<dt>$doc-&gt;output($filename)</dt> 
 
<dt>$doc-&gt;<b>output()</b></dt> 
<dd>Save the document to a file. The <b>save()</b> function is called first to serialize the data structure. If no filename is specified, or if the filename is '-', the document is written to standard output. <p>Note: it is the responsibility of the application to ensure that the PDF document has either the Modify or Add permission. You can do this like the following:</p>  <pre>   if ($self-&gt;canModify()) {
      $self-&gt;output($outfile);
   } else {
      die &quot;The PDF file denies permission to make modifications\n&quot;;
   }
    </pre> </dd> 
<dt>$doc-&gt;cleanoutput($file)</dt> 
 
<dt>$doc-&gt;<b>cleanoutput()</b></dt> 
<dd>Call the <b>clean()</b> function, then call the <b>output()</b> function to write a fresh copy of the document to a file.</dd> 
<dt>$doc-&gt;writeObject($objnum)</dt> 
<dd>Return the serialization of the specified object.</dd> 
<dt>$doc-&gt;writeString($string)</dt> 
<dd>Return the serialization of the specified string. Works on normal or hex strings. If encryption is desired, the string should be encrypted before being passed here.</dd> 
<dt>$doc-&gt;writeAny($node)</dt> 
<dd>Returns the serialization of the specified node. This handles all Node types, including object Nodes.</dd>
</dl> <h3>Document Traversing</h3>
<dl> 
<dt>$doc-&gt;traverse($dereference, $node, $callbackfunc, $callbackdata)</dt> 
<dd>Recursive traversal of a PDF data structure. <p>In many cases, it's useful to apply one action to every node in an object tree. The routines below all use this <b>traverse()</b> function. One of the most important parameters is the first: the $dereference boolean. If true, the traversal follows reference Nodes. If false, it does not descend into reference Nodes.</p> <p>Optionally, you can pass in a hashref as a final argument to reduce redundant traversing across multiple calls. Just pass in an empty hashref the first time and pass in the same hashref each time. See &quot;changeRefKeys()&quot; for an example.</p> </dd> 
<dt>$doc-&gt;decodeObject($objectnum)</dt> 
<dd><i>For INTERNAL use</i> <p>Remove any filters (like compression, etc) from a data stream indicated by the object number.</p> </dd> 
<dt>$doc-&gt;decodeAll($object)</dt> 
<dd><i>For INTERNAL use</i> <p>Remove any filters from any data stream in this object or any object referenced by it.</p> </dd> 
<dt>$doc-&gt;decodeOne($object)</dt> 
 
<dt>$doc-&gt;decodeOne($object, $save?)</dt> 
<dd><i>For INTERNAL use</i> <p>Remove any filters from an object. The boolean flag $save (defaults to false) indicates whether this removal should be permanent or just this once. If true, the function returns success or failure. If false, the function returns the defiltered content.</p> </dd> 
<dt>$doc-&gt;fixDecode($streamdata, $filter, $params)</dt> 
<dd>This is a utility method to do any tweaking after removing the filter from a data stream.</dd> 
<dt>$doc-&gt;encodeObject($objectnum, $filter)</dt> 
<dd>Apply the specified filter to the object.</dd> 
<dt>$doc-&gt;encodeOne($object, $filter)</dt> 
<dd>Apply the specified filter to the object.</dd> 
<dt>$doc-&gt;setObjNum($object, $objectnum, $gennum)</dt> 
<dd>Descend into an object and change all of the INTERNAL object number flags to a new number. This is just for consistency of internal accounting.</dd> 
<dt>$doc-&gt;getRefList($object)</dt> 
<dd><i>For INTERNAL use</i> <p>Return an array all of objects referred to in this object.</p> </dd> 
<dt>$doc-&gt;changeRefKeys($object, $hashref)</dt> 
<dd><i>For INTERNAL use</i> <p>Renumber all references in an object.</p> </dd> 
<dt>$doc-&gt;abbrevInlineImage($object)</dt> 
<dd>Contract all image keywords to inline abbreviations.</dd> 
<dt>$doc-&gt;unabbrevInlineImage($object)</dt> 
<dd>Expand all inline image abbreviations.</dd> 
<dt>$doc-&gt;changeString($object, $hashref)</dt> 
<dd>Alter all instances of a given string. The hashref is a dictionary of from-string and to-string. If the from-string looks like &quot;regex(...)&quot; then it is interpreted as a Perl regular expression and is eval'ed. Otherwise the search-and-replace is literal.</dd>
</dl> <h3>Utility functions</h3>
<dl> 
<dt>$doc-&gt;rangeToArray($min, $max, $list...)</dt> 
<dd>Converts string lists of numbers to an array. For example,  <pre>    CAM::PDF-&gt;rangeToArray(1, 15, '1,3-5,12,9', '14-', '8 - 6, -2');
    </pre> <p>becomes</p>  <pre>    (1,3,4,5,12,9,14,15,8,7,6,1,2)
    </pre> </dd> 
<dt>$doc-&gt;trimstr($string)</dt> 
<dd>Used solely for debugging. Trims a string to a max of 40 characters, handling nulls and non-Unix line endings.</dd> 
<dt>$doc-&gt;copyObject($node)</dt> 
<dd>Clones a node via Data::Dumper and <b>eval()</b>.</dd> 
<dt>$doc-&gt;<b>cacheObjects()</b></dt> 
<dd>Parses all object Nodes and stores them in the cache. This is useful for cases where you intend to do some global manipulation and want all of the data conveniently in RAM.</dd> 
<dt>$doc-&gt;asciify($string)</dt> 
<dd>Helper class/instance method to massage a string, cleaning up some non-ASCII problems. This is a very incomplete list. Specifically:</dd>
</dl> <dl> 
<dt>f-i ligatures</dt> 
 
<dt>(R) symbol</dt> 

</dl>  <h2>COMPATIBILITY</h2>
<p>This library was primarily developed against the 3rd edition of the reference (PDF v1.4) with several important updates from 4th edition (PDF v1.5). This library focuses most deeply on PDF v1.2 features. Nonetheless, it should be forward and backward compatible in the majority of cases.</p> <h2>PERFORMANCE</h2>
<p>This module is written with good speed and flexibility in mind, often at the expense of memory consumption. Entire PDF documents are typically slurped into RAM. As an example, simply calling &quot;new('PDFReference15_v15.pdf')&quot; (the 13.5 MB Adobe PDF Reference V1.5 document) pushes Perl to consume 89 MB of RAM on my development machine.</p> <h2>SEE ALSO</h2>
<p>There are several other PDF modules on CPAN. Below is a brief description of a few of them. If these comments are out of date, please inform me.</p>
<dl> 
<dt>PDF::API2</dt> 
<dd>As of v0.46.003, LGPL license. <p>This is the leading PDF library, in my opinion.</p> <p>Excellent text and font support. This is the highest level library of the bunch, and is the most complete implementation of the Adobe PDF spec. The author is amazingly responsive and patient.</p> </dd> 
<dt>Text::PDF</dt> 
<dd>As of v0.25, Artistic license. <p>Excellent compression support (CAM::PDF cribs off this Text::PDF feature). This has not been developed since 2003.</p> </dd> 
<dt>PDF::Reuse</dt> 
<dd>As of v0.32, Artistic/GPL license, like Perl itself. <p>This library is not object oriented, so it can only process one PDF at a time, while storing all data in global variables. I'm not fond of it, but it's quite popular, so don't take my word for it!</p> </dd>
</dl>
<p>CAM::PDF is the only one of these that has regression tests. Currently, CAM::PDF has test coverage of about 50%, as reported by &quot;Build testcover&quot;.</p>
<p>Additionally, PDFLib is a commercial package not on CPAN (www.pdflib.com). It is a C-based library with a Perl interface. It is designed for PDF creation, not for reuse.</p> <h2>INTERNALS</h2>
<p>The data structure used to represent the PDF document is composed primarily of a hierarchy of Node objects. Every node in the document tree has this structure:</p>

<pre>    type =&gt; &lt;type&gt;
    value =&gt; &lt;value&gt;
    objnum =&gt; &lt;object number&gt;
    gennum =&gt; &lt;generation number&gt;
</pre>
<p>where the &lt;value&gt; depends on the &lt;type&gt;, and &lt;type&gt; is one of</p>

<pre>     Type        Value
     ----        -----
     object      Node
     stream      byte string
     string      byte string
     hexstring   byte string
     number      number
     reference   integer (object number)
     boolean     &quot;true&quot; | &quot;false&quot;
     label       string
     array       arrayref of Nodes
     dictionary  hashref of (string =&gt; Node)
     null        undef
</pre>
<p>All of these except &quot;stream&quot; are directly related to the PDF data types of the same name. Streams are treated as special cases in this library since the have a non-general syntax and placement in the document body. Internally, streams are very much like strings, except that they have filters applied to them.</p>
<p>All objects are referenced indirectly by their numbers, as defined in the PDF document. In all cases, the <b>dereference()</b> function should be used to deserialize objects into their internal representation. This function is also useful for looking up named objects in the page model metadata. Every node in the hierarchy contains its object and generation number. You can think of this as a sort of a pointer back to the root of each node tree. This serves in place of a &quot;parent&quot; link for every node, which would be harder to maintain.</p>
<p>The PDF document itself is represented internally as a hash reference with many components, including the document content, the document metadata (index, trailer and root node), the object cache, and several other caches, in addition to a few assorted bookkeeping structures.</p>
<p>The core of the document is represented in the object cache, which is only populated as needed, thus avoiding the overhead of parsing the whole document at read time.</p> <h2>AUTHOR</h2>
<p>Chris Dolan</p>
<p>This module was originally developed by me at Clotho Advanced Media Inc. Now I maintain it in my spare time.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to all the people who have submitted bug reports over the years! I've belatedly started crediting people in the <i>CHANGES</i> file. Apologies to contributors I've overlooked...</p>
