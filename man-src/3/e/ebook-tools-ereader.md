---
title: "EBook::Tools::EReader(3)"
name: "ebook-tools-ereader"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-ereader/"
description: "EBook::Tools::EReader – Palm::PDB handler for manipulating the Fictionwise/PeanutPress eReader format."
---

<p>EBook::Tools::EReader – Palm::PDB handler for manipulating the Fictionwise/PeanutPress eReader format.</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::EReader;
 my $pdb = EBook::Tools::EReader-&gt;new();
 $pdb-&gt;Load('myfile-er.pdb');
 print "Loaded '",$pdb-&gt;{title},"' by ",$pdb-&gt;{author},"\n";
 my $html = $pdb-&gt;html;
 my $pml = $pdb-&gt;pml
 $pdb-&gt;write_unknown_records</code></pre><h2>DEPENDENCIES</h2>
<ul> <li>&quot;Compress::Zlib&quot;</li> <li>&quot;Image::Size&quot;</li> <li>&quot;P5-Palm&quot;</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new()</h3>
<p>Instantiates a new Ebook::Tools::EReader object.</p> <h2>ACCESSOR METHODS</h2> <h3>&quot;filebase&quot;</h3>
<p>In scalar context, this is the basename of the object attribute &quot;filename&quot;. In list context, it actually returns the basename, directory, and extension as per &quot;fileparse&quot; from File::Basename.</p> <h3>footnotes()</h3>
<p>Returns a hash containing all of the footnotes found in the file, where the keys are the footnote ids and the values contain the footnote text.</p> <h3>footnotes_pml()</h3>
<p>Returns a string containing all of the footnotes in a form suitable to append to the end of PML text output. This is called as part of &quot;<b>pml()</b>&quot;.</p> <h3>footnotes_html()</h3>
<p>Returns a string containing all of the footnotes in a form suitable to append to the end of HTML text output. This is called as part of &quot;<b>html()</b>&quot;.</p> <h3>pml()</h3>
<p>Returns a string containing the entire original document text in its original encoding, including all sidebars and footnotes.</p> <h3>html()</h3>
<p>Returns a string containing the entire document text (including all sidebars and footnotes) converted to HTML.</p>
<p>Note that the PML text is stored in the object (and thus retrieving it is very fast), but generating the HTML output requires that the text be converted every time this method is used, consuming extra processing time.</p> <h3>sidebars()</h3>
<p>Returns a hash containing all of the sidebars found in the file, where the keys are the sidebar ids and the values contain the sidebar text.</p> <h3>sidebars_pml()</h3>
<p>Returns a string containing all of the sidebars in a form suitable to append to the end of PML text output. This is called as part of &quot;<b>pml()</b>&quot;.</p> <h3>sidebars_html()</h3>
<p>Returns a string containing all of the sidebars in a form suitable to append to the end of HTML text output. This is called as part of &quot;<b>html()</b>&quot;.</p> <h3>write_html($filename)</h3>
<p>Writes the raw book text to disk in PML form (including all sidebars and footnotes) with the given filename.</p>
<p>If $filename is not specified, writes to &quot;$self-&gt;filebase&quot; with a &quot;.html&quot; extension.</p>
<p>Returns the filename used on success, or undef if there was no text to write.</p> <h3>write_images()</h3>
<p>Writes each image record to the disk.</p>
<p>Returns a list containing the filenames of all images written, or undef if none were found.</p> <h3>write_pml($filename)</h3>
<p>Writes the raw book text to disk in PML form (including all sidebars and footnotes) with the given filename.</p>
<p>If $filename is not specified, writes to &quot;$self-&gt;filebase&quot; with a &quot;.pml&quot; extension.</p>
<p>Returns the filename used on success, or undef if there was no text to write.</p> <h3>write_unknown_records()</h3>
<p>Writes each unidentified record to disk with a filename in the format of 'raw-record-####', where #### is the record number (not the record ID).</p>
<p>Returns the number of records written.</p> <h2>MODIFIER METHODS</h2> <h3>Load($filename)</h3>
<p>Sets &quot;$self-&gt;{filename}&quot; and then loads and parses the file specified by $filename, calling &quot;ParseRecord(%record)&quot; on every record found.</p> <h3>ParseRecord(%record)</h3>
<p>Parses PDB records, updating the object attributes. This method is called automatically on every database record during Load().</p> <h3>ParseRecord0($data)</h3>
<p>Parses the header record and places the parsed values into the hashref &quot;$self-&gt;{header}&quot;.</p>
<p>Returns the hash (not the hashref).</p> <h2>PROCEDURES</h2> <h3>cp1252_to_pml()</h3>
<p>An unfinished and completely nonfunctional procedure to convert Windows-1252 characters to PML \a codes.</p>
<p>DO NOT USE.</p> <h3>&quot;pml_to_html($text,$filebase)&quot;</h3>
<p>Takes as input a text string in Windows-1252 encoding containing PML markup codes and returns a string with those codes converted to UTF-8 HTML.</p>
<p>Requires a second argument $filebase to specify the basename of the file (or specifically, the basename of the file to which output text will be written) so that image links can be generated correctly.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>HTML conversion doesn't handle handle the \T command used to <br/> indent.</li> <li>HTML conversion may be suboptimal in many ways. <p>Most notably, most linebreaks are handled as &lt;br /&gt;, and without any heed to whether those linebreaks occur inside of some other element. Validation is extremely unlikely.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2</p>
