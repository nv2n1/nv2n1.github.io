---
title: "EBook::Tools::PalmDoc(3)"
name: "ebook-tools-palmdoc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-palmdoc/"
description: "EBook::Tools::PalmDoc – Palm::PDB handler for manipulating the PalmDoc/PilotDoc/AportisDoc format"
---

<p>EBook::Tools::PalmDoc – Palm::PDB handler for manipulating the PalmDoc/PilotDoc/AportisDoc format</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::PalmDoc qw(uncompress_palmdoc);
 use Palm::PDB;
 my $pdb = Palm::PDB-&gt;new();</code></pre><p>or</p><pre><code> use EBook::Tools::PalmDoc qw(:all);
 my $pdb = EBook::Tools::PalmDoc-&gt;new();
 $pdb-&gt;set_text($text);
 $pdb-&gt;Write('textfile.pdb');
 my $pdb2 = EBook::Tools::PalmDoc-&gt;new();
 $pdb2-&gt;{attributes}{resource} = 1;
 $pdb-&gt;import_textfile('textfile.txt');
 $pdb-&gt;Write('textfile.prc');</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a Palm::PDB handler (subclassed from Palm::Raw) and some associated general procedures for dealing with PalmDoc books. This handles PalmDoc and only PalmDoc. For Mobipocket, eReader, or other .pdb/.prc formats, see the module specific to the format.</p> <h2>CONSTRUCTOR</h2> <h3>new()</h3>
<p>Instantiates a new Ebook::Tools::PalmDoc object. To create a Palm Resource file instead of a Palm Database file, set &quot;$self-&gt;{attributes}{resource}&quot; to be true immediately after construction.</p>
<p>Create a new Doc object. By default, it's not a resource database. Setting &quot;$self-&gt;{attributes}{resource}&quot; to 1 before any manipulations will cause it to become a resource database.</p> <h2>ACCESSOR METHODS</h2> <h3>bookmarks()</h3>
<p>Returns a hash of bookmarks, where the keys are the bookmark offsets and the values are the bookmark names.</p> <h3>text()</h3>
<p>Returns the text of the file</p> <h3>html()</h3>
<p>Returns the text of the file converted to HTML via HTML::TextToHTML.</p> <h2>MODIFIER METHODS</h2>
<p>These methods have two naming/capitalization schemes -- methods directly related to the subclassing of Palm::PDB use its MethodName capitalization style. Any other methods are lowercase_with_underscores for consistency with the rest of EBook::Tools.</p> <h3>ParseRecord(%record)</h3>
<p>Parses PDB records, updating the object attributes. This method is called automatically on every database record (in .pdb files) during Load().</p> <h3>ParseResource(%resource)</h3>
<p>Parses PDB resources, updating object attributes. This is called automatically on every database resource (in .prc files) during Load().</p> <h3>&quot;ParseRecordBookmark($data,$currentrecord)&quot;</h3>
<p>Parses bookmark records/resources, updating object attributes, most notably &quot;$self-&gt;{bookmarks}&quot;.</p>
<p>The $currentrecord argument is optional, but without it the debugging information may be less useful. This is called automatically by <b>ParseRecord()</b> and <b>ParseResource()</b> as needed.</p> <h3>ParseRecordText($data)</h3>
<p>Parses text records, updating object attributes, most notably appending text to &quot;$self-&gt;{text}&quot;.</p>
<p>This is called automatically by &quot;<b>ParseRecord()</b>&quot; and &quot;<b>ParseResource()</b>&quot; as needed.</p> <h3>set_text(@text)</h3>
<p>Uses the contents of @text (concatenated) as the text of the PDB.</p> <h3>import_textfile($filename)</h3>
<p>Set the contents of the Doc to the contents of the file and sets the name of the PDB to the basename of the file.</p> <h2>PROCEDURES</h2>
<p>All procedures are exportable, but none are exported by default.</p> <h3>compress_palmdoc($text)</h3>
<p>Compresses input text using the simplified Lempel-Ziv 77 encoding used by PalmDoc and some other formats and returns the compressed string.</p>
<p>See &quot;<b>uncompress_palmdoc()</b>&quot; for more details on the algorithm.</p>
<p>This procedure was taken from Palm::Doc with some minor changes.</p> <h3>parse_palmdoc_header($data)</h3>
<p>Takes as an argument a scalar containing the 16 bytes of the PalmDoc header (also used by Mobipocket). Returns a hashref containing those values keyed to recognizable names.</p>
<p>See:</p>
<p>http://wiki.mobileread.com/wiki/DOC#PalmDOC</p>
<p>and</p>
<p>http://wiki.mobileread.com/wiki/MOBI</p>
<p><i>keys</i></p>
<p>The returned hashref will have the following keys:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;compression&quot; <p>Possible values:</p> </dd>
</dl> <dl> 
<dt>1 - no compression</dt> 
 
<dt>2 - PalmDoc compression</dt> 
 
<dt>128 - iSilo3?</dt> 
 
<dt>17480 (the characters 'DH') - Mobipocket 'Dictionary Huffman' compression (aka HuffDic aka Huff/CDIC)</dt> 

</dl> <p>A warning will be carped if an unknown value is found.</p> <ul> <li>&quot;textlength&quot; <p>Uncompressed length of book text in bytes</p> </li> <li>&quot;textrecords&quot; <p>Number of PDB records used for book text</p> </li> <li>&quot;recordsize&quot; <p>Maximum size of each record containing book text. This should always be 2048 (for some Mobipocket files) or 4096 (for everything else). A warning will be carped if it isn't.</p> </li> <li>&quot;spare&quot; <p>Two bytes that should always be zero. A warning will be carped if they aren't.</p> </li> <li>&quot;unknown12&quot; <p>32 bits of unknown data, generally zero. This key may be changed later if more information is discovered. Use with caution.</p> </li>
</ul>
<p>Note that the current position component of the header is discarded.</p> <h3>&quot;uncompress_palmdoc($data,%args)&quot;</h3>
<p>Uncompresses data compressed using the simplified Lempel-Ziv 77 scheme used by PalmDoc and some other formats, and returns the uncompressed string.</p>
<p>If an error is encountered during uncompression outputs a debug message and returns undef.</p>
<p><i>Arguments</i></p>
<p>&quot;uncompress_palmdoc&quot; takes one optional named argument:</p>
<dl> 
<dt>&quot;trailing&quot;</dt> 
<dd>This specifies the number of trailing bytes to ignore on each record during decompression. Extra data such as this is sometimes found on version 6 Mobipocket records.</dd>
</dl>
<p><i>Algorithm</i></p>
<p>The decoding mechanism is as follows:</p>
<p>Start by reading a byte from the compressed stream. If the byte is:</p>
<ul> <li>0x00: copy unmodified</li> <li>0x01 to 0x08: &quot;Type A&quot; command <p>This specifies that the next 1-8 bytes are to be copied unmodified.</p> </li> <li>0x09 to 0x7f: copy unmodified</li> <li>0x80 to 0xbf: &quot;Type B&quot; command <p>This specifies that the 16 bits (two characters) starting at that point represent a length-offset pair. Of the 16 bits that make up these two bytes, the two leftmost bits (which should be '10') are simply an identifier and are discarded. The next 11 bits encode the offset backwards from the end of uncompressed text, and the last three encode the length of text to copy from that point (copying n+3 bytes).</p> </li> <li>0xc0 to 0xff: &quot;Type C&quot; command <p>This compresses spaces with the next character, with the value of that character being XORed with 0x80.</p> </li>
</ul> <h2>BUGS</h2>
<ul> <li>There isn't really any good way to detect the encoding from a PalmDoc file, and I haven't even tried. You may have some luck with Encode::Detect. On top of this, the encodings aren't entirely conformant with what you might expect, and vary by version of PalmOS. See: <p>&lt;http://www.df.lth.se/~triad/krad/recode/palm.html&gt;</p> <p>for details.</p> </li> <li>PalmDoc files in resource (.prc) form are almost entirely untested. Use at your own risk (but feel free to file bug reports).</li> <li>Although bookmarks can be extracted, they cannot be added to a new file.</li> <li>Unit tests are unwritten.</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2</p> <h2>SEE ALSO</h2>
<ul> <li>EBook::Tools</li> <li>Palm::PDB</li> <li>Palm::Doc <p>Palm::Doc was the inspiration for this component, but it has been completely redesigned and the only code remaining from it is in &quot;<b>compress_palmdoc()</b>&quot;.</p> </li>
</ul>
