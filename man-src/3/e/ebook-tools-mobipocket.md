---
title: "EBook::Tools::Mobipocket(3)"
name: "ebook-tools-mobipocket"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-mobipocket/"
description: "EBook::Tools::Mobipocket – Palm::PDB handler for manipulating the Mobipocket format."
---

<p>EBook::Tools::Mobipocket – Palm::PDB handler for manipulating the Mobipocket format.</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::Mobipocket qw(:all);
 my $mobi = EBook::Tools::Mobipocket-&gt;new();
 $mobi-&gt;Load('filename.prc');
 print "Title: ",$mobi-&gt;{title},"\n";
 print "Author: ",$mobi-&gt;{header}{exth}{author},"\n";
 print "Language: ",$mobi-&gt;{header}{mobi}{language},"\n";
 my $mobigen = find_mobigen();
 system_mobigen('myfile.opf');</code></pre><h2>DEPENDENCIES</h2>
<ul> <li>&quot;Bit::Vector&quot;</li> <li>&quot;Compress::Zlib&quot;</li> <li>&quot;HTML::Tree&quot;</li> <li>&quot;Image::Size&quot;</li> <li>&quot;List::MoreUtils&quot;</li> <li>&quot;P5-Palm&quot;</li> <li>&quot;String::CRC32&quot;</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new()</h3>
<p>Instantiates a new Ebook::Tools::Mobipocket object.</p> <h2>ACCESSOR METHODS</h2> <h3>drm()</h3>
<p>Returns 1 if the &quot;drmoffset&quot; header value is neither 0 nor 0xffffffff. Returns undef if &quot;drmoffset&quot; is undefined. Returns 0 otherwise.</p> <h3>text()</h3>
<p>Returns the text of the file</p> <h3>write_images()</h3>
<p>Writes each image record to the disk.</p>
<p>Returns the number of images written.</p> <h3>write_text($filename)</h3>
<p>Writes the book text to disk with the given filename. This filename must match the filename given to &quot;<b>fix_html()</b>&quot; for the internal links to be consistent.</p>
<p>Croaks if $filename is not specified.</p>
<p>Returns 1 on success, or undef if there was no text to write.</p> <h3>write_unknown_records()</h3>
<p>Writes each unidentified record to disk with a filename in the format of 'raw-record-####', where #### is the record number (not the record ID).</p>
<p>Returns the number of records written.</p> <h2>MODIFIER METHODS</h2>
<p>These methods have two naming/capitalization schemes -- methods directly related to the subclassing of Palm::PDB use its MethodName capitalization style. Any other methods are lowercase_with_underscores for consistency with the rest of EBook::Tools.</p> <h3>Load($filename)</h3>
<p>Sets &quot;$self-&gt;{filename}&quot; and then loads and parses the file specified by $filename, calling &quot;ParseRecord(%record)&quot; on every record found.</p>
<p>If DictionaryHuffman compression is detected, text records will be left untouched during the ParseRecord pass, and &quot;<b>uncompress_dictionaryhuffman_records()</b>&quot; will be called after the initial parsing pass is complete.</p> <h3>ParseRecord(%record)</h3>
<p>Parses PDB records, updating the object attributes. This method is called automatically on every database record during Load().</p> <h3>ParseRecord0($data)</h3>
<p>Parses the header record and places the parsed values into the hashref &quot;$self-&gt;{header}{palm}&quot;, the hashref &quot;$self-&gt;{header}{mobi}&quot;, and &quot;$self-&gt;{header}{exth}&quot; by calling &quot;<b>parse_palmdoc_header()</b>&quot;, &quot;<b>parse_mobi_header()</b>&quot;, and &quot;<b>parse_mobi_exth()</b>&quot; respectively.</p> <h3>ParseRecordCDIC(\$data)</h3>
<p>Parses a CDIC record. Takes as a sole argument a reference to the data of the record.</p>
<p><i>Record format</i></p>
<ul> <li>Offset 0: Record identifier <p>4 bytes, always 'CDIC'</p> </li> <li>Offset 4: Header length <p>4 bytes, big-endian long int, always = 16</p> </li> <li>Offset 8: Index count <p>4 bytes, big-endian long int, marks the number of big-endian short ints immediately following the header used as index points into the dictionary data</p> </li> <li>Offset 12: Codelength <p>4 bytes, big-endian long int, number of code bits</p> </li> <li>Offset 16: Indexes <p>A number of big-endian short ints used as index points into the dictionary data</p> </li> <li>Offset ??: Dictionary data <p>Dictionary result strings immediately following the indexes</p> </li>
</ul> <h3>ParseRecordHUFF(\$data)</h3>
<p>Parses a HUFF record. Takes as a sole argument a reference to the data of the record.</p>
<p><i>Record format</i></p>
<ul> <li>Offset 0: Record identifier <p>4 bytes, always 'HUFF'</p> </li> <li>Offset 4: Header length <p>4 bytes, big-endian long int, always = 24</p> </li> <li>Offset 8: Cache table (big-endian) offset <p>4 bytes, big-endian long int, always = 24</p> </li> <li>Offset 12: Base table (big-endian) offset <p>4 bytes, big-endian long int, always = 1048</p> </li> <li>Offset 16: Cache table (little-endian) offset <p>4 bytes, big-endian long int, always = 1304</p> </li> <li>Offset 20: Base table (little-endian) offset <p>4 bytes, big-endian long int, always = 2328</p> </li> <li>Offset 24: Cache table (big-endian) <p>1024 bytes, 256 big-endian long ints</p> <p>This is a look up table for the length and decoding of short codewords. If the codeword represented by the 8 bits is unique, then bit 7 (0x80) will be set, and the low 5 bits are the length in bits of the code. The high three bytes partially represent the final symbol.</p> <p>If bit 7 is clear, then the code is looked up in the base table</p> </li> <li>Offset 1048: Base table (big-endian) <p>256 bytes, 64 big-endian long ints</p> <p>This is where the codeword is looked up if it isn't found in the cache table.</p> </li> <li>Offset 1304: Cache table (little-endian) <p>1024 bytes, 256 little-endian long ints.</p> <p>This contains exactly the same data as in the cache table at offset 24, except that all of the values are stored in little-endian format instead of big-endian.</p> <p>Presumably this is for a speed advantage on slow little-endian processors. This module uses only the big-endian tables.</p> </li> <li>Offset 2328: Base table (little-endian) <p>256 bytes, 64 little-endian long ints</p> <p>This contains exactly the same data as in the base table at offset 1048, except that all of the values are stored in little-endian format instead of big-endian.</p> <p>Presumably this is for a speed advantage on slow little-endian processors. This module uses only the big-endian tables.</p> </li>
</ul> <h3>ParseRecordImage(\$dataref)</h3>
<p>Parses image records, updating object attributes, most notably adding the image data to the hash &quot;$self-&gt;{imagedata}&quot;, adding the image filename to &quot;$self-&gt;{recindexlinks}&quot;, and incrementing &quot;$self-&gt;{recindex}&quot;.</p>
<p>Takes as an argument a reference to the record data. Croaks if it isn't provided, or isn't a reference.</p>
<p>This is called automatically by &quot;<b>ParseRecord()</b>&quot; and &quot;<b>ParseResource()</b>&quot; as needed.</p> <h3>ParseRecordText(\$dataref)</h3>
<p>Parses text records, updating object attributes, most notably appending text to &quot;$self-&gt;{text}&quot;. Takes as an argument a reference to the record data.</p>
<p>This is called automatically by &quot;<b>ParseRecord()</b>&quot; and &quot;<b>ParseResource()</b>&quot; as needed.</p> <h3>fix_html(%args)</h3>
<p>Takes raw Mobipocket text and replaces the custom tags and file position anchors</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;filename&quot; <p>The name of the output HTML file (used in generating hrefs). The procedure croaks if this is not supplied.</p> </li> <li>&quot;nonewlines&quot; (optional) <p>If this is set to true, the procedure will not attempt to insert newlines for readability. This will leave the output in a single unreadable line, but has the advantage of reducing the processing time, especially useful if tidy is going to be run on the output anyway.</p> </li>
</ul> <h3>fix_html_filepos()</h3>
<p>Takes the raw HTML text of the object and replaces the filepos anchors. This has to be called before any other action that modifies the text, or the filepos positions will not be valid.</p>
<p>Returns 1 if successful, undef if there was no text to fix.</p>
<p>This is called automatically by &quot;<b>fix_html()</b>&quot;.</p> <h3>uncompress_dictionaryhuffman_records()</h3>
<p>Uncompresses all text records using &quot;<b>uncompress_dictionaryhuffman()</b>&quot;. This destroys the existing contents of $self-&gt;{text} if any.</p>
<p>This method is called automatically at the end of Load() if DictionaryHuffman encoding is detected.</p> <h2>PROCEDURES</h2>
<p>All procedures are exportable, but none are exported by default. All procedures can be exported by using the &quot;:all&quot; tag.</p> <h3>find_mobidedrm()</h3>
<p>Attempts to locate a copy of the MobiDeDrm script by searching PATH and looking in the EBook::Tools user configuration directory (see &quot;<b>userconfigdir()</b>&quot; in EBook::Tools.</p>
<p>Returns the complete path to the script, or undef if nothing was found.</p>
<p>This will use package variable $mobidedrm_cmd as its first guess, and set that variable to the return value as well.</p> <h3>find_mobigen()</h3>
<p>Attempts to locate the mobigen executable by making a test execution on predicted locations (including just checking PATH) and looking in the EBook::Tools user configuration directory (see &quot;<b>userconfigdir()</b>&quot; in EBook::Tools.</p>
<p>Returns the system command used for a successful invocation, or undef if nothing worked.</p>
<p>This will use package variable $mobigen_cmd as its first guess, and set that variable to the return value as well.</p> <h3>parse_mobi_exth($headerdata)</h3>
<p>Takes as an argument a scalar containing the variable-length Mobipocket EXTH data from the first record. Returns an array of hashes, each hash containing the data from one EXTH record with values from that data keyed to recognizable names.</p>
<p>If $headerdata doesn't appear to be an EXTH header, carps a warning and returns an empty list.</p>
<p>See:</p>
<p>http://wiki.mobileread.com/wiki/MOBI</p>
<p><i>Hash keys</i></p>
<ul> <li>&quot;type&quot; <p>A numeric value indicating the type of EXTH data in the record. See package variable %exthtypes.</p> </li> <li>&quot;length&quot; <p>The length of the &quot;data&quot; value in bytes</p> </li> <li>&quot;data&quot; <p>The data of the record.</p> </li>
</ul> <h3>parse_mobi_header($headerdata)</h3>
<p>Takes as an argument a scalar containing the variable-length Mobipocket-specific header data from the first record. Returns a hash containing values from that data keyed to recognizable names.</p>
<p>See:</p>
<p>http://wiki.mobileread.com/wiki/MOBI</p>
<p><i>keys</i></p>
<p>The returned hash will have the following keys (documented in the order in which they are encountered in the header):</p>
<dl> 
<dt>&quot;identifier&quot;</dt> 
<dd>This should always be the string 'MOBI'. If it isn't, the procedure croaks.</dd> 
<dt>&quot;headerlength&quot;</dt> 
<dd>This is the size of the complete header. If this value is different from the length of the argument, the procedure croaks.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>A numeric code indicating what category of Mobipocket file this is.</dd> 
<dt>&quot;encoding&quot;</dt> 
<dd>A numeric code representing the encoding. Expected values are '1252' (for Windows-1252) and '65001 (for UTF-8). <p>The procedure carps a warning if an unexpected value is encountered.</p> </dd> 
<dt>&quot;uniqueid&quot;</dt> 
<dd>This is thought to be a unique ID for the book, but its actual use is unknown. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;version&quot;</dt> 
<dd>This is thought to be the Mobipocket format version. A second version code shows up again later as &quot;version2&quot; which is usually the same on unprotected books but different on DRMd books. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;reserved&quot;</dt> 
<dd>40 bytes of reserved data. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;indxrecord&quot;</dt> 
<dd>This is thought to be the record offset to the first 'INDX' record, so named for its first four letters. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;titleoffset&quot;</dt> 
<dd>Offset in record 0 (not from start of file) of the full title of the book.</dd> 
<dt>&quot;titlelength&quot;</dt> 
<dd>Length in bytes of the full title of the book</dd> 
<dt>&quot;languageunknown&quot;</dt> 
<dd>16 bits of unknown data thought to be related to the book language. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;language&quot;</dt> 
<dd>A pseudo-IANA language code string representing the main book language (i.e. the value of &lt;dc:language&gt;). See %mobilangcodes for an exact map of raw values to this string and notes on non-compliant results.</dd> 
<dt>&quot;dilanguageunknown&quot;</dt> 
<dd>16 bits of unknown data thought to be related to the dictionary input language. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;dilanguage&quot;</dt> 
<dd>A pseudo-IANA language code string for the DictionaryInLanguage element. See %mobilangcodes for an exact map of raw values to this string and notes on non-compliant results.</dd> 
<dt>&quot;dolanguageunknown&quot;</dt> 
<dd>16 bits of unknown data thought to be related to the dictionary output language. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;dolanguage&quot;</dt> 
<dd>A pseudo-IANA language code string for the DictionaryOutLanguage element. See %mobilangcodes for an exact map of raw values to this string and notes on non-compliant results.</dd> 
<dt>&quot;version2&quot;</dt> 
<dd>This is another Mobipocket format version related to DRM. If no DRM is present, it should be the same as &quot;version&quot;. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;firstimagerecord&quot;</dt> 
<dd>This is thought to be an index to the first record containing image data. If there are no images in the book, this value will be 4294967295 (0xffffffff) <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;huffrecord&quot;</dt> 
<dd>This is thought to be the record offset to the 'HUFF' record, used in HUFF/CDIC decompression. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;huffreccnt&quot;</dt> 
<dd>This is thought to be the number of HUFF and CDIC records, starting at &quot;huffrecord&quot;. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;datprecord&quot;</dt> 
<dd>This is thought to be the record offset to the first 'DATP' record, so named for its first four letters. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;datpreccnt&quot;</dt> 
<dd>This is thought to be the number of 'DATP' records present. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;exthflags&quot;</dt> 
<dd>A 32-bit bitfield related to the Mobipocket EXTH data. If bit 6 (0x40) is set, then there is at least one EXTH record.</dd> 
<dt>&quot;unknown116&quot;</dt> 
<dd>36 bytes of unknown data at offset 116. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;drmoffset&quot;</dt> 
<dd>A number thought to be the byte offset inside of the record 0 data in which DRM data can be found. If present and no DRM is set, contains either the value 0xFFFFFFFF (normal books) or 0x00000000 (samples). This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;drmcount&quot;</dt> 
<dd>A number thought to be related to DRM. <p>This value will be undefined if the header data was not long enough to contain it.</p> <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;drmsize&quot;</dt> 
<dd>A number thought to be the size of the data in bytes after &quot;drmoffset&quot; containing DRM keys. <p>This value will be undefined if the header data was not long enough to contain it.</p> <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;drmflags&quot;</dt> 
<dd>A number thought to be related to DRM. <p>This value will be undefined if the header data was not long enough to contain it.</p> <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown168&quot;</dt> 
<dd>32 bits of unknown data at offset 168, usually zeroes. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown172&quot;</dt> 
<dd>32 bits of unknown data at offset 172, usually zeroes. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown176&quot;</dt> 
<dd>16 bits of unknown data at offset 176. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;lastimagerecord&quot;</dt> 
<dd>This is thought to be an index to the last record containing image data. If there are no images in the book, this value will be 65535 (0xffff). <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown180&quot;</dt> 
<dd>32 bits of unknown data at offset 180. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;fcisrecord&quot;</dt> 
<dd>This is thought to be an index to a 'FCIS' record, so named because those are always the first four characters when the record data is decompressed using <b>uncompress_palmdoc()</b>. <p>This value will be undefined if the header data was not long enough to contain it.</p> <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown188&quot;</dt> 
<dd>32 bits of unknown data at offset 188. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;flisrecord&quot;</dt> 
<dd>This is thought to be an index to a 'FLIS' record, so named because those are always the first four characters when the record data is decompressed using <b>uncompress_palmdoc()</b>. <p>This value will be undefined if the header data was not long enough to contain it.</p> <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown196&quot;</dt> 
<dd>32 bits of unknown data at offset 180. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;unknown200&quot;</dt> 
<dd>Unknown data of unknown length running to the end of the header. This value will be undefined if the header data was not long enough to contain it. <p>Use with caution. This key may be renamed in the future if more information is found.</p> </dd> 
<dt>&quot;extradataflags&quot;</dt> 
<dd>Two bytes sometimes found inside of &quot;unknown200&quot;, used to determine if extra data has been appended to each text record that should not be used in decompression.</dd>
</dl> <h3>&quot;parse_mobi_language($languagecode, $regioncode)&quot;</h3>
<p>Takes the integer values $languagecode and $regioncode unpacked from the Mobipocket header and returns a language string mostly (but not entirely) conformant to the IANA language subtag registry codes.</p>
<p>Croaks if $languagecode is not provided. If $regioncode is not provided or not recognized, it is disregarded and the base language string (with no region or script) is returned.</p>
<p>If $languagecode is not provided, the sub croaks. If it isn't recognized, a warning is carped and the sub returns undef. Note that 0,0 is a recognized code returning an empty string.</p>
<p>See %mobilanguagecodes for an exact map of values. Note that the bottom two bits of the region code appear to be unused (i.e. the values are all multiples of 4).</p> <h3>pid_append_checksum($pid)</h3>
<p>Computes the Mobipocket PID checksum used as the final two bytes of the PID and appends them to $pid, returning the merged string.</p>
<p>Used by &quot;pid_is_valid($pid)&quot;.</p> <h3>pid_is_valid($pid)</h3>
<p>Returns 1 if the PID is a valid Mobipocket/Kindle PID and 0 otherwise.</p>
<p>This is determined by first ensuring that $pid is exactly ten bytes long, and then stripping the final two bytes normally used as a checksum and recomputing them, returning 1 only if they are recomputed correctly.</p> <h3>pukall_cipher_1(%args)</h3>
<p>This is a COMPLETELY UNTESTED implementation of the Pukall Cipher 1 algorithm used for encryption and decryption in Mobipocket files. It is a 128-bit stream cipher. For more information and alternate implementations, see &lt;http://membres.lycos.fr/pc1/&gt;.</p>
<p>Use at your own risk. Bug reports appreciated.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;key&quot; <p>16-byte encryption key. This must be provided, and must be exactly 16 bytes, or the procedure will croak.</p> </li> <li>&quot;input&quot; <p>Input data to be either encrypted or decrypted. If this is not provided, the procedure croaks.</p> </li> <li>&quot;encrypt&quot; (optional) <p>If set to true, the cipher will be used to encrypt the input data. If not set, or set to false, the cipher will be used to decrypt the input data.</p> </li>
</ul> <h3>record_extradata_size(%args)</h3>
<p>This checks the end of a text record for extra data that should not be made part of decompression and returns the total size of all data fields.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;dataref&quot; <p>A reference to the record data</p> </li> <li>&quot;extradataflags&quot; <p>16 bits worth of flags indicating which extra data fields are present.</p> </li>
</ul> <h3>system_mobidedrm(%args)</h3>
<p>Runs python on a copy of &quot;MobiDeDrm.py&quot; if it is available (not included with this distribution) to downconvert a Mobipocket file.</p>
<p>Returns the output filename on success, or undef otherwise.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;infile&quot; <p>The input filename. If not specified or invalid, the procedure returns undef.</p> </li> <li>&quot;outfile&quot; <p>The output filename. If not specified, the program will use a name based on the input file, appending '-nodrm' to the basename and keeping the extension. In the special case of Mobipocket files ending in '-sm', the '-sm' portion of the basename is simply removed, and nothing else is appended.</p> </li> <li>&quot;pid&quot; <p>The PID to use to decrypt the file. If not specified or invalid, the procedure returns undef.</p> </li>
</ul> <h3>system_mobigen(%args)</h3>
<p>Runs &quot;mobigen&quot; to convert OPF, HTML, or ePub input into a Mobipocket .prc/.mobi book. The procedure <b>find_mobigen()</b> is called to locate the executable.</p>
<p>Returns the return value from mobigen, or undef if no filename was specified or the file did not exist. Also returns undef if mobigen could not be found.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;infile&quot; <p>The input filename. If not specified or invalid, the procedure returns undef.</p> </li> <li>&quot;outfile&quot; <p>The output filename. The mobigen executable will choose its own filename for direct output, but if this argument is specified, the output file will be renamed to the specified filename instead.</p> <p>If not specified, the default output will be left in place.</p> </li> <li>&quot;dir&quot; <p>The directory in which to place the output file. The mobigen executable itself will always place its output into the current working directory, but if this argument is specified, the output file will be moved into the specified directory, creating that directory if necessary.</p> </li> <li>&quot;compression&quot; <p>Compression level from 0-2, where 0 is no compression, 1 is PalmDoc compression, and 2 is HUFF/CDIC compression. If not specified, defaults to 1 (PalmDoc compression).</p> </li>
</ul> <h3>uncompress_dictionaryhuffman(%args)</h3>
<p>Uncompresses text compressed with the DictionaryHuffman compression scheme.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;data&quot; <p>A scalar containing the compressed data to uncompress.</p> </li> <li>&quot;huff&quot; <p>A hashref pointing to the HUFF record data</p> </li> <li>&quot;cdics&quot; <p>An arrayref pointing to the CDIC record data</p> </li> <li>&quot;depth&quot; <p>The current depth of the huffman tree, currently only used in debugging.</p> </li>
</ul> <h3>unpack_mobi_language($data)</h3>
<p>Takes as an argument 4 bytes of data. If less data is provided, the sub croaks. If more, a debug warning is provided, but the sub continues.</p>
<p>In scalar context returns a language string mostly (but not entirely) conformant to the IANA language subtag registry codes.</p>
<p>In list context, returns the language string, an unknown code integer, a region code integer, and a language code integer, with the last three being directly unpacked values.</p>
<p>See %mobilangcodes for an exact map of values. Note that the bottom two bits of the region code appear to be unused (i.e. the values are all multiples of 4). The unknown code integer appears to be unused, and is generally zero.</p>
<p>The original implementation by Mobipocket may have been via Microsoft's .NET CultureInfo class. See: &lt;http://msdn.microsoft.com/en-us/library/system.globalization.cultureinfo(VS.71).aspx&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Unpacking DRM-protected text isn't supported. Although infrastructure may be added later to make use of external helpers and plugins, direct DRM support will never be added to the main code for legal reasons.</li> <li>Repacking a .prc without fully extracting to OPF and completely converting back isn't supported. This will have to be implemented before an interface to perform minor metadata alterations can be implemented.</li> <li>Mobipocket HUFF/CDIC decoding (used mostly on dictionaries) isn't well documented.</li> <li>Not all Mobipocket data is understood, so a conversion from OPF to Mobipocket .prc back to OPF will not result in all data being retained. Patches welcome.</li> <li>Mobipocket INDX, DATP, FCIS, and FLIS records are not understood and are completely ignored</li> <li>Mobipocket EXTH subjectcode records may not end up attached to the correct subject element if the number of subject records differs from the number of subjectcode records. This is because the Mobipocket format leaves the EXTH subjectcode records completely unlinked from the subject records, and there is no way to detect if a subject with no associated subjectcode comes before a subject with an associated subjectcode. <p>Fortunately, this should rarely be a problem with real data, as Mobipocket Creator only allows a single subject to be set, and the only other way to have a subjectcode attached to a subject is to manually edit the OPF file and insert an additional dc:Subject element with a BASICCode attribute.</p> <p>Mobipocket has indicated that they may move data currently in their custom elements and attributes to the standard &lt;meta&gt; elements in a future release, so this problem may become moot then.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2</p>
