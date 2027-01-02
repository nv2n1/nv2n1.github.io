---
title: "EBook::Tools::Unpack(3)"
name: "ebook-tools-unpack"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-unpack/"
description: "EBook::Tools::Unpack – Object class for unpacking e-book files into their component parts and metadata"
---

<p>EBook::Tools::Unpack – Object class for unpacking e-book files into their component parts and metadata</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::Unpack;
 my $unpacker = EBook::Tools::Unpack-&gt;new(
    'file'     =&gt; $filename,
    'dir'      =&gt; $dir,
    'encoding' =&gt; $encoding,
    'format'   =&gt; $format,
    'raw'      =&gt; $raw,
    'author'   =&gt; $author,
    'title'    =&gt; $title,
    'opffile'  =&gt; $opffile,
    'tidy'     =&gt; $tidy,
    'nosave'   =&gt; $nosave,
    );
 $unpacker-&gt;unpack;</code></pre><p>or, more simply:</p><pre><code> use EBook::Tools::Unpack;
 my $unpacker = EBook::Tools::Unpack-&gt;new('file' =&gt; 'mybook.prc');
 $unpacker-&gt;unpack;</code></pre><h2>CONSTRUCTOR</h2> <h3>new(%args)</h3>
<p>Instantiates a new Ebook::Tools::Unpack object.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;file&quot; <p>The file to unpack. Specifying this is mandatory.</p> </li> <li>&quot;dir&quot; <p>The directory to unpack into. If not specified, defaults to the basename of the file.</p> </li> <li>&quot;encoding&quot; <p>If specified, overrides the encoding to use when unpacking. This is normally detected from the file and does not need to be specified.</p> <p>Valid values are '1252' (specifying Windows-1252) and '65001' (specifying UTF-8).</p> </li> <li>&quot;htmlconvert&quot; <p>If set to true, an attempt will be made to convert non-HTML output text to HTML where possible.</p> </li> <li>&quot;key&quot; <p>The decryption key to use if necessary (not yet implemented)</p> </li> <li>&quot;keyfile&quot; <p>The file holding the decryption keys to use if necessary (not yet implemented)</p> </li> <li>&quot;language&quot; <p>If specified, overrides the detected language information.</p> </li> <li>&quot;opffile&quot; <p>The name of the file in which the metadata will be stored. If not specified, defaults to &quot;content.opf&quot;.</p> </li> <li>&quot;raw&quot; <p>If set true, this forces no corrections to be done on any extracted text and a lot of raw, unparsed, unmodified data to be dumped into the directory along with everything else. It's useful for debugging exactly what was in the file being unpacked, and (when combined with &quot;nosave&quot;) reducing the time needed to extract parsed data from an ebook container without actually unpacking it.</p> </li> <li>&quot;author&quot; <p>Overrides the detected author name.</p> </li> <li>&quot;title&quot; <p>Overrides the detected title.</p> </li> <li>&quot;tidy&quot; <p>If set to true, the unpacker will run tidy on any HTML output files to convert them to valid XHTML. Be warned that this can occasionally change the formatting, as Tidy isn't very forgiving on certain common tricks (such as empty &lt;pre&gt; elements with style elements) that abuse the standard.</p> </li> <li>&quot;nosave&quot; <p>If set to true, the unpacker will run through all of the unpacking steps except those that actually write to the disk. This is useful for testing, but also (particularly when combined with &quot;raw&quot;) can be used for extracting parsed data from an ebook container without actually unpacking it.</p> </li>
</ul> <h2>ACCESSOR METHODS</h2>
<p>See &quot;<b>new()</b>&quot; for more details on what some of these mean. Note that some values cannot be autodetected until an unpack method executes.</p> <h3>&quot;author&quot;</h3> <h3>&quot;dir&quot;</h3> <h3>&quot;file&quot;</h3> <h3>&quot;filebase&quot;</h3>
<p>In scalar context, this is the basename of &quot;file&quot;. In list context, it actually returns the basename, directory, and extension as per &quot;fileparse&quot; from File::Basename.</p> <h3>&quot;format&quot;</h3> <h3>&quot;key&quot;</h3> <h3>&quot;keyfile&quot;</h3> <h3>&quot;language&quot;</h3>
<p>This returns the language specified by the user, if any. It remains undefined if the user has not requested that a language code be set even if a language was autodetected.</p> <h3>&quot;opffile&quot;</h3> <h3>&quot;raw&quot;</h3> <h3>&quot;title&quot;</h3>
<p>This returns the title specified by the user, if any. It remains undefined if the user has not requested a title be set even if a title was autodetected.</p> <h3>&quot;detected&quot;</h3>
<p>This returns a hash containing the autodetected metadata, if any.</p> <h2>MODIFIER METHODS</h2> <h3>detect_format()</h3>
<p>Attempts to automatically detect the format of the input file and set the internal object attributes &quot;$self-&gt;{format}&quot; and &quot;$self-&gt;{formatinfo}&quot;, where the former is a one-word string used by the dispatcher to select the correct unpacking method and the latter may contain additional detected information (such as a title or version).</p>
<p>Croaks if detection fails.</p>
<p>In scalar context, returns &quot;$self-&gt;{format}&quot;. In list context, returns the two element list &quot;($self-&gt;{format},$self-&gt;{formatinfo})&quot;</p>
<p>This is automatically called by &quot;<b>new()</b>&quot; if the &quot;format&quot; argument is not specified.</p> <h3>detect_from_mobi_exth()</h3>
<p>Detects metadata values from the MOBI EXTH headers retrieved via &quot;<b>unpack_mobi_exth()</b>&quot; and places them into the &quot;detected&quot; attribute.</p> <h3>gen_opf(%args)</h3>
<p>This generates an OPF file from detected and specified metadata. It does not honor the &quot;nosave&quot; flag, and will always write its output.</p>
<p>Normally this is called automatically from inside the &quot;unpack&quot; methods, but can be called manually after an unpack if the &quot;nosave&quot; flag was set to write an OPF anyway.</p>
<p>Returns the filename of the OPF file.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;opffile&quot; (optional) <p>If specified, this overrides the object attribute &quot;opffile&quot;, and determines the filename to use for the generated OPF file. If not specified, and the object attribute &quot;opffile&quot; has somehow been cleared (the attribute is set during &quot;<b>new()</b>&quot;), it will be generated by looking at the &quot;textfile&quot; argument. If no value can be found, the method croaks. If a value was found somewhere other than the object attribute &quot;opffile&quot;, then the object attribute is updated to match.</p> </li> <li>&quot;textfile&quot; (optional) <p>The file containing the main text of the document. If specified, the method will attempt to split metadata out of the file and add whatever remains to the manifest of the OPF.</p> </li> <li>&quot;mediatype&quot; (optional) <p>The media type (mime type) of the document specified via &quot;textfile&quot;. If &quot;textfile&quot; is not specified, this argument is ignored. If &quot;textfile&quot; is specified, but</p> </li>
</ul> <h3>unpack()</h3>
<p>This is a dispatcher for the specific unpacking methods needed to unpack a particular format. Unless you feel a need to override the unpacking method specified or detected during object construction, it is probalby better to call this than the specific unpacking methods.</p> <h3>unpack_ereader()</h3>
<p>Unpacks Fictionwise/PeanutPress eReader (-er.pdb) files.</p> <h3>unpack_imp()</h3>
<p>Unpacks SoftBook/GEB/REB/eBookWise (.imp) files.</p> <h3>unpack_mobi()</h3>
<p>Unpacks Mobipocket (.prc / .mobi) files.</p> <h3>unpack_msreader()</h3>
<p>Unpacks Microsoft Reader (.lit) files</p> <h3>unpack_palmdoc()</h3>
<p>Unpacks PalmDoc / AportisDoc (.pdb) files</p> <h3>unpack_zip()</h3>
<p>Unpacks Zip archives (including ePub files).</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>DRM isn't handled. Infrastructure to support this via an external plug-in module may eventually be built, but it will never become part of the main module for legal reasons.</li> <li>Unit tests are incomplete</li> <li>Documentation is incomplete. Accessors in particular could use some cleaning up.</li> <li>Need to implement setter methods for object attributes</li> <li>Import/extraction/unpacking is currently limited to PalmDoc, Mobipocket, and eReader. Extraction from Microsoft Reader (.lit) and ePub is also eventually planned. Other formats may follow from there.</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2</p>
