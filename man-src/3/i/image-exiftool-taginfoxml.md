---
title: "Image::ExifTool::TagInfoXML(3)"
name: "image-exiftool-taginfoxml"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-taginfoxml/"
description: "Image::ExifTool::TagInfoXML – Read/write tag information XML database"
---

<p>Image::ExifTool::TagInfoXML – Read/write tag information XML database</p> <h2>DESCRIPTION</h2>
<p>This module is used to generate an XML database from all ExifTool tag information. The XML database may then be edited and used to re-generate the language modules (Image::ExifTool::Lang::*).</p> <h2>METHODS</h2> <h3>Write</h3>
<p>Print complete tag information database in XML format.</p>

<pre>  # save list of all tags
  $success = Image::ExifTool::TagInfoXML::Write('dst.xml');
  # list all IPTC tags to console, including Flags
  Image::ExifTool::TagInfoXML::Write(undef, 'IPTC', Flags =&gt; 1);
  # write all EXIF Camera tags to file
  Image::ExifTool::TagInfoXML::Write($outfile, 'exif:camera');
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) [optional] Output file name, or undef for console output. Output file will be overwritten if it already exists. <p>1) [optional] String of group names separated by colons to specify the group to print. A specific IFD may not be given as a group, since EXIF tags may be written to any IFD. Saves all groups if not specified.</p> <p>2) [optional] Hash of options values:</p>  <pre>    Flags   - Set to output 'flags' attribute
    NoDesc  - Set to suppress output of descriptions
    Lang    - Select a single language for output
    </pre> </dd> 
<dt>Return Value:</dt> 
<dd>True on success.</dd> 
<dt>Sample XML Output:</dt> 

</dl>

<pre>  &lt;?xml version='1.0' encoding='UTF-8'?&gt;
  &lt;taginfo&gt;
  &lt;table name='XMP::dc' g0='XMP' g1='XMP-dc' g2='Other'&gt;
   &lt;desc lang='en'&gt;XMP Dublin Core&lt;/desc&gt;
   &lt;tag id='title' name='Title' type='lang-alt' writable='true' g2='Image'&gt;
    &lt;desc lang='en'&gt;Title&lt;/desc&gt;
    &lt;desc lang='de'&gt;Titel&lt;/desc&gt;
    &lt;desc lang='fr'&gt;Titre&lt;/desc&gt;
   &lt;/tag&gt;
   ...
  &lt;/table&gt;
  &lt;/taginfo&gt;
</pre>
<p>Flags (if selected and available) are formatted as a comma-separated list of the following possible values: Avoid, Binary, List, Mandatory, Permanent, Protected, Unknown and Unsafe. See the tag name documentation and lib/Image/ExifTool/README for a description of these flags. For XMP List tags, the list type (Alt, Bag or Seq) is also output as a flag if applicable.</p> <h3>BuildLangModules</h3>
<p>Build all Image::ExifTool::Lang modules from an XML database file.</p>

<pre>    Image::ExifTool::TagInfoXML::BuildLangModules('src.xml');
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) XML file name <p>1) Update flags:</p>  <pre>    0x01 = preserve version numbers
    0x02 = update all modules, even if they didn't change
    0x04 = update from scratch, ignoring existing definitions
    0x08 = override existing different descriptions and values
    </pre> </dd> 
<dt>Return Value:</dt> 
<dd>Number of modules updated, or negative on error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm), <b>Image::ExifTool::TagNames</b>(3pm)</p>
