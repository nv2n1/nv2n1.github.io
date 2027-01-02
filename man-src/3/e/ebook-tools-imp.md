---
title: "EBook::Tools::IMP(3)"
name: "ebook-tools-imp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-imp/"
description: "EBook::Tools::IMP – Object class for manipulating the SoftBook/GEB/REB/eBookWise \".IMP\" and \".RES\" e-book formats"
---

<p>EBook::Tools::IMP – Object class for manipulating the SoftBook/GEB/REB/eBookWise &quot;.IMP&quot; and &quot;.RES&quot; e-book formats</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::IMP qw(:all)
 my $imp = EBook::Tools::IMP-&gt;new();
 $imp-&gt;load('myfile.imp');</code></pre><h2>CONSTRUCTOR AND INITIALIZATION</h2> <h3>new($filename)</h3>
<p>Instantiates a new EBook::Tools::IMP object. If $filename is specified, it will also immediately initialize itself via the &quot;load&quot; method.</p> <h3>load($filename)</h3>
<p>Loads a .imp file, parsing it into the various object attributes. Returns 1 on success, or undef on failure.</p> <h3>load_resdir($dirname)</h3>
<p>Loads a &quot;.RES&quot; resource directory, parsing it into the object attributes. Returns 1 on success, or undef on failure.</p> <h3>author()</h3>
<p>Returns the full name of the author of the book.</p>
<p>Author information can either be found entirely in the &quot;$self-&gt;{firstname}&quot; attribute or split up into &quot;$self-&gt;{firstname}&quot;, &quot;$self-&gt;{middlename}&quot;, and &quot;$self-&gt;{lastname}&quot;. If the last name is found separately, the full name is returned in the format &quot;Last, First Middle&quot;. Otherwise, the full name is returned in the format &quot;First Middle&quot;.</p> <h3>bookproplength()</h3>
<p>Returns the total length in bytes of the book properties data, including the trailing null used to pack the C-style strings, but excluding any ETI server data appended to the end of the standard book properties.</p> <h3>filecount()</h3>
<p>Returns the number of resource files as stored in &quot;$self-&gt;{filecount}&quot;. Note that this does NOT recompute that value from the actual number of resources in &quot;$self-&gt;{resources}&quot;. To do that, use &quot;<b>create_toc_from_resources()</b>&quot;.</p> <h3>&quot;find_image_type($id,@excluded)&quot;</h3>
<p>Goes through all stored images searching for one with the specified id value, returning the first image type found or undef if there were no matches or if no image id was specified. If the optional argument @excluded is specified, any types in the list will be skipped during the search.</p>
<p>Expected types are 'png', 'jpg', 'gif', and 'pic', searched for in that order.</p>
<p>This can be used to attempt to locate an alternate image for an undisplayable PICT image.</p> <h3>find_resource_by_name($name)</h3>
<p>Takes as a single argument a resource name and if a resource with that name exists in &quot;$self-&gt;{resources}&quot; returns the resource type used as the hash key.</p>
<p>Returns undef if no match was found or a name was not specified.</p> <h3>&quot;image($type,$id)&quot;</h3>
<p>Returns the image data stored in the resource of the specified type (specifically, stored in &quot;$self-&gt;{$type}-&gt;{$id}-&gt;{data}&quot; as parsed from the JPEG resource) corresponding to the 16-bit identifier provided as $id.</p>
<p>Valid values for $type are 'gif','jpg', and 'png'.</p>
<p>Carps a warning and returns undef if $type is not provided or is not valid, or if $id is not provided.</p> <h3>&quot;image_hashref($type,$id)&quot;</h3>
<p>Returns the raw object hashref used to store parsed image data for the specified type, as stored in &quot;$self-&gt;{$type}&quot;. Valid types are 'gif', 'jpg', and 'png'.</p>
<p>Carps a warning and returns undef if $type is not provided or is not valid.</p>
<p>If $id is not specified, the keys of the returned hash are the image IDs for the specified image type, and the values are hashrefs pointing to hashes containing the following keys:</p>
<ul> <li>&quot;unknown&quot; <p>A 16-bit integer only available on EBW 1150 resources. Use with caution. This key may be renamed if more information is found.</p> </li> <li>&quot;length&quot; <p>The length of the actual image data</p> </li> <li>&quot;offset&quot; <p>The byte offset inside of the raw resource data in which the JPEG image data can be found.</p> </li> <li>&quot;const0&quot; <p>An unknown value, but it appears to always be zero. Use with caution. This key may be renamed if more information is found.</p> </li>
</ul>
<p>If the optional argument $id is specified, only the hash for that specific ID is returned, rather than the entire hash of hashrefs.</p> <h3>image_ids($type)</h3>
<p>Returns a list of the 16-bit integer IDs of the the specified type of image data stored in the associated resource (specifically, stored in &quot;$self-&gt;{$type}&quot; as parsed from the JPEG resource).</p>
<p>Valid types are 'gif', 'jpg', and 'png'. The method will carp a warning and return undef if another type is specified, or no type is specified.</p> <h3>is_1150()</h3>
<p>Returns 1 if &quot;$self-&gt;{device} == 2&quot;, returns 0 if it is some other value, and undef it is undefined. This has value because resources packed for a EBW 1150 or GEB 1150 are in a different format than resources packed for other IMP readers.</p> <h3>offsetelement($offset)</h3>
<p>Returns the text of the element corresponding to the given text offset as stored in &quot;$self-&gt;{offsetelements}&quot;, or undef if no such element exists.</p> <h3>pack_imp_book_properties()</h3>
<p>Packs object attributes into the 7 null-terminated strings that constitute the book properties section of the header. Returns that string.</p>
<p>Note that this does NOT pack the ETI server data appended to this section in encrypted books downloaded directly from the ETI servers, even if that data was found when the .imp file was loaded. This is because the extra data can confuse the GEBLibrarian application, and is not needed to read the book. The &quot;<b>bookproplength()</b>&quot; and &quot;<b>pack_imp_header()</b>&quot; methods also assume that this data will not be present.</p> <h3>pack_imp_header()</h3>
<p>Packs object attributes into the 48-byte string representing the IMP header. Returns that string on success, carps a warning and returns undef if a required attribute did not contain valid data.</p>
<p>Note that in the case of an encrypted e-book with ETI server data in it, this header will not be identical to the original -- the resdiroffset value is recalculated for the position with the ETI server data stripped. See &quot;<b>bookproplength()</b>&quot; and &quot;<b>pack_imp_book_properties()</b>&quot;.</p> <h3>pack_imp_resource(%args)</h3>
<p>Packs the specified resource stored in &quot;$self-&gt;{resources}&quot; into a a data string suitable for writing into a .imp file, with a header format determined by &quot;$self-&gt;{version}&quot;.</p>
<p>Returns a reference to that string if the resource was found, or undef it was not.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;name&quot; <p>Select the resource by resource name.</p> <p>If both this and &quot;type&quot; are specified, the type is checked first and the name is only used if the type lookup fails.</p> </li> <li>&quot;type&quot; <p>Select the resource by resource type. This is faster than selecting by name (since resources are stored in a hash keyed by type) and is recommended for most use.</p> <p>If both this and &quot;name&quot; are specified, the type is checked first and the name is only used if the type lookup fails.</p> </li>
</ul> <h3>pack_imp_rsrc_inf()</h3>
<p>Packs object attributes into the data string that would be the content of the RSRC.INF file. Returns that string.</p> <h3>pack_imp_toc()</h3>
<p>Packs the &quot;$self-&gt;{toc}&quot; object attribute into a data string suitable for writing into a .imp file. The format is determined by &quot;$self-&gt;{version}&quot;.</p>
<p>Returns that string, or undef if valid version or TOC data is not found.</p> <h3>resdirbase()</h3>
<p>In scalar context, this returns the basename of &quot;$self-&gt;{resdirname}&quot;. In list context, it actually returns the basename, directory, and extension as per &quot;fileparse&quot; from File::Basename.</p> <h3>resdirlength()</h3>
<p>Returns the length of the .RES directory name as stored in &quot;$self-&gt;{resdirlength}&quot;. Note that this does NOT recompute the length from the actual name stored in &quot;$self-&gt;{resdirname}&quot; -- for that, use &quot;<b>set_resdirlength()</b>&quot;.</p> <h3>resdirname()</h3>
<p>Returns the .RES directory name stored in &quot;$self-&gt;{resdirname}&quot;.</p> <h3>resource($type)</h3>
<p>Returns a hashref containing the resource data for the specified resource type, as stored in &quot;$self-&gt;{resources}-&gt;{$type}&quot;.</p>
<p>Returns undef if $type is not specified, or if the specified type is not found.</p> <h3>resources()</h3>
<p>Returns a hashref of hashrefs containing all of the resource data keyed by type, as stored in &quot;$self-&gt;{resources}&quot;.</p> <h3>text()</h3>
<p>Returns the uncompressed text originally stored in the DATA.FRK (' ') resource. This will only work if the text was unencrypted.</p> <h3>title()</h3>
<p>Returns the book title as stored in &quot;$self-&gt;{title}&quot;.</p> <h3>tocentry($index)</h3>
<p>Takes as a single argument an integer index to the table of contents data stored in &quot;$self-&gt;{toc}&quot;. Returns the hashref corresponding to that TOC entry, if it exists, or undef otherwise.</p> <h3>version()</h3>
<p>Returns the version of the IMP format used to determine TOC and resource metadata size as stored in &quot;$self-&gt;{version}&quot;. Expected values are 1 (10-byte metadata) and 2 (20-byte metadata).</p> <h3>write_images(%args)</h3>
<p>Writes the images, if any, to the specified output directory. Filenames are in the format &quot;JPEG_XXXX.jpg&quot; or &quot;PNG_XXXX.png&quot; where &quot;XXXX&quot; is the image ID for that image type formatted as four hexadecimal characters.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;dir&quot; <p>The output directory in which to write the file. This will be created if it does not exist. Defaults to the basename of the stored resource directory (see also &quot;<b>resdirname()</b>&quot;).</p> </dd>
</dl> <h3>write_imp($filename)</h3>
<p>Takes as a sole argument the name of a file to write to, and writes a .imp file to that filename using the object attribute data.</p>
<p>Returns 1 on success, or undef if required data (including the filename) was invalid or missing, or the file could not be written.</p> <h3>write_resdir()</h3>
<p>Writes a &quot;.RES&quot; resource directory from the object attribute data, using &quot;$self-&gt;{resdirname}&quot; as the directory name.</p> <h3>write_text(%args)</h3>
<p>Writes the uncompressed text, if any, to the specified output directory and file.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;dir&quot; <p>The output directory in which to write the file. This will be created if it does not exist. Defaults to the basename of the stored resource directory (see also &quot;<b>resdirname()</b>&quot;).</p> </li> <li>&quot;filename&quot; <p>The filename of the output file to write. If not specified, a warning will be carped and the method will return undef.</p> </li>
</ul> <h3>create_toc_from_resources()</h3>
<p>Creates appropriate table of contents data from the metadata in &quot;$self-&gt;{resources}&quot;, in the format specified by &quot;$self-&gt;{version}&quot;. This will also set &quot;$self-&gt;{filecount}&quot; to match the actual number of resources.</p>
<p>Returns the number of resources found.</p> <h3>parse_eti_server_data($data)</h3>
<p>Parses ETI server data, as potentially found appended to the end of .imp book properties or a RSRC.INF resource file on encrypted books downloaded directly from ETI servers.</p>
<p>Takes as a single argument a string containing just the extra appended data, and stores the parsed values in &quot;$self-&gt;{etiserverdata}&quot; as a hash. Note that parsing requires knowledge of the length of the book properties at the time this data was inserted; if the book properties have not been properly parsed or have been modified, the resulting behaviour of this method is not defined.</p>
<p>Returns the number of bytes handled, zero if no data was provided.</p>
<p>The data has the following format and keys:</p>
<ul> <li>[0-3 bytes]: padding data to make sure the following data is 4-byte aligned, stored in key &quot;pad&quot;.</li> <li>[4 bytes, big-endian unsigned long int]: unknown value, usually = 2, stored in key &quot;unknown1&quot;</li> <li>[4 bytes, big-endian unsigned long int]: issue number for periodicals (always 0xffffffff for books), stored in key &quot;issuenumber&quot;.</li> <li>[variable-length null-terminated string]: content feed for periodicals, null string for books, stored in key &quot;contentfeed&quot;.</li> <li>[variable-length null-terminated string]: source string in the format 'SOURCE_ID:SOURCE_TYPE:None', where &quot;SOURCE_ID&quot; is usually '3' and &quot;SOURCE_TYPE&quot; is usually 'B'.</li> <li>[4 bytes, big-endian unsigned long int]: unknown value, stored in key &quot;unknown2&quot;. This value may not be present at all.</li>
</ul> <h3>parse_imp_book_properties($propdata)</h3>
<p>Takes as a single argument a string containing the book properties data. Sets the object variables from its contents, which should be seven null-terminated strings in the following order:</p>
<ul> <li>Identifier</li> <li>Category</li> <li>Subcategory</li> <li>Title</li> <li>Last Name</li> <li>Middle Name</li> <li>First Name</li>
</ul>
<p>Note that the entire name is frequently placed into the &quot;First Name&quot; component, and the &quot;Last Name&quot; and &quot;Middle Name&quot; components are left blank.</p>
<p>In addition, ETI server data may be appended to this data on encrypted books downloaded from ETI servers. If present, that data will be stored in the hash &quot;$self-&gt;{etiserverdata}&quot;. See &quot;parse_eti_server_data($data)&quot; for details.</p>
<p>A warning will be carped if the length of the parsed properties (including the C null string terminators) is not equal to the length of the data passed.</p> <h3>parse_imp_header()</h3>
<p>Parses the first 48 bytes of a .IMP file, setting object variables. The method croaks if it receives any more or less than 48 bytes.</p>
<p><i>Header Format</i></p>
<ul> <li>Offset 0x00 [2 bytes, big-endian unsigned short int] <p>Version. Expected values are 1 or 2; the version affects the format of the table of contents header. If this isn't 1 or 2, the method carps a warning and returns undef.</p> </li> <li>Offset 0x02 [8 bytes] <p>Identifier. This is always 'BOOKDOUG', and the method carps a warning and returns undef if it isn't.</p> </li> <li>Offset 0x0A [8 bytes] <p>Unknown data, stored in &quot;$self-&gt;{unknown0x0a}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li> <li>Offset 0x12 [2 bytes, big-endian unsigned short int] <p>Number of included files, stored in &quot;$self-&gt;{filecount}&quot;.</p> </li> <li>Offset 0x14 [2 bytes, big-endian unsigned short int] <p>Length in bytes of the .RES directory name, stored in &quot;$self-&gt;{resdirlength}&quot;.</p> </li> <li>Offset 0x16 [2 bytes, big-endian unsigned short int] <p>Offset from the point after this value to the .RES directory name, which also marks the end of the book properties, stored in &quot;$self-&gt;{resdiroffset}&quot;. Note that this is NOT the length of the book properties. To get the length of the book properties, subtract 24 from this value (the number of bytes remaining in the header after this point). It is also NOT the offset from the beginning of the file to the .RES directory name -- to find that, add 24 to this value (the number of bytes already parsed).</p> </li> <li>Offset 0x18 [4 bytes, big-endian unsigned long int?] <p>Unknown value, stored in &quot;$self-&gt;{unknown0x18}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li> <li>Offset 0x1C [4 bytes, big-endian unsigned long int?] <p>Unknown value, stored in &quot;$self-&gt;{unknown0x1c}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li> <li>Offset 0x20 [4 bytes, big-endian unsigned long int] <p>Compression type, stored in &quot;$self-&gt;{compression}&quot;. Expected values are 0 (no compression) and 1 (LZSS compression).</p> </li> <li>Offset 0x24 [4 bytes, big-endian unsigned long int] <p>Encryption type, stored in &quot;$self-&gt;{encryption}&quot;. Expected values are 0 (no encryption) and 2 (DES encryption).</p> </li> <li>Offset 0x28 [2 bytes, big-ending unsigned short int] <p>Unknown value, stored in &quot;$self-&gt;{unknown0x28}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li> <li>Offset 0x2A [1 byte] <p>Unknown value, stored in &quot;$self-&gt;{unknown0x2A}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li> <li>Offset 0x2B [2 nybbles (1 byte)] <p>The upper nybble at this position is the IMP reader device for which the e-book was designed, stored in &quot;$self-&gt;{device}&quot;. Expected values are 0 (Softbook 200/250e), 1 (REB 1200/GEB 2150), and 2 (EBW 1150/GEB1150).</p> <p>The lower nybble marks the possible zoom states, stored in &quot;$self-&gt;{zoomstates}&quot;. Expected values are 0 (both zooms), 1 (small zoom), and 2 (large zoom)</p> </li> <li>Offset 0x2C [4 bytes, big-endian unsigned long int] <p>Unknown value, stored in &quot;$self-&gt;{unknown0x2c}&quot;. Use with caution -- this value may be renamed if more information is obtained.</p> </li>
</ul> <h3>parse_resource_cm()</h3>
<p>Parses the &quot;!!cm&quot; resource loaded into &quot;$self-&gt;{resources}&quot;, if present, extracting the LZSS uncompression parameters into &quot;$self-&gt;{lzssoffsetbits}&quot; and &quot;$self-&gt;{lzsslengthbits}&quot;.</p>
<p>Returns 1 on success, or undef if no &quot;!!cm&quot; resource has been loaded yet or the resource data is invalid.</p> <h3>parse_resource_images()</h3>
<p>Parses the image data resources loaded into &quot;$self-&gt;{resources}&quot;, if present, placing the image data and metadata of each image found into &quot;$self-&gt;{jpg}&quot; and &quot;$self-&gt;{png}&quot;, keyed by 16-bit image resource ID.</p>
<p>Returns the total number of images found and parsed.</p>
<p>This method is called automatically by &quot;<b>load()</b>&quot; and &quot;<b>load_resdir()</b>&quot;.</p>
<p>See also accessor methods &quot;image(%args)&quot; and &quot;image_hashrefs(%args)&quot;.</p> <h3>parse_resource_imrn()</h3>
<p>Parses the index of text offsets to all images as stored in &quot;$self-&gt;{resources}-&gt;{'ImRn'}&quot;, if present, storing them in &quot;$self-&gt;{imrn}&quot; as a hash of hashrefs indexed by its 32-bit integer offset to the 0x0F control code in the uncompressed text stored in the DATA.FRK resource.</p>
<p>Returns the total number of offsets found and parsed.</p>
<p>The hash keys of each offset hash are:</p>
<ul> <li>&quot;width&quot; <p>Image display width in pixels.</p> </li> <li>&quot;height&quot; <p>Image display height in pixels.</p> </li> <li>&quot;id&quot; <p>A 16-bit integer value used to uniquely identify the image inside a particular resource type.</p> </li> <li>&quot;restype&quot; <p>The four-letter resource type string.</p> </li> <li>&quot;constF1&quot; <p>A 32-bit value of unknown purpose which should always be 0xFFFFFFFF.</p> </li> <li>&quot;constF2&quot; <p>A second 32-bit value of unknown purpose which should always be 0xFFFFFFFF.</p> </li> <li>&quot;const0&quot; <p>A 32-bit integer value of unknown purpose which should always be 0x00000000.</p> </li> <li>&quot;constB&quot; <p>A 16-bit integer value of unknown purpose which could be 0xFFFA, 0xFFFB, 0xFFFC, or 0xFFFE.</p> </li> <li>&quot;unknown16&quot; <p>A 16-bit integer value of unknown purpose found only in 1150 resources.</p> </li> <li>&quot;unknown32&quot; <p>A 32-bit integer value of unknown purpose.</p> </li>
</ul>
<p>This method is called automatically by &quot;<b>load()</b>&quot; and &quot;<b>load_resdir()</b>&quot;.</p> <h3>parse_text()</h3>
<p>Parses the ' ' (DATA.FRK) resource loaded into &quot;$self-&gt;{resources}&quot;, if present, extracting the text into &quot;$self-&gt;{text}&quot;, uncompressing it if necessary. LZSS uncompression will use the &quot;$self-&gt;{lzsslengthbits}&quot; and &quot;$self-&gt;{lzssoffsetbits}&quot; attributes if present, and default to 3 length bits and 14 offset bits otherwise.</p>
<p>HTML headers and footers are then applied, and control codes replaced with appropriate tags.</p>
<p>Returns the length of the raw uncompressed text before any HTML modification was done, or undef if no text resource was found or the text was encrypted.</p> <h3>parse_imp_toc_v1($tocdata)</h3>
<p>Takes as a single argument a string containing the table of contents data, and parses it into object attributes following the version 1 format (10 bytes per entry).</p>
<p><i>Format</i></p>
<ul> <li>Offset 0x00 [4 bytes, text] <p>Resource name. Stored in hash key &quot;name&quot;. In the case of the 'DATA.FRK' text resource, this will be four spaces (' ').</p> </li> <li>Offset 0x04 [2 bytes, big-endian unsigned short int] <p>Unknown, but always zero or one. Stored in hash key &quot;unknown1&quot;.</p> </li> <li>Offset 0x08 [4 bytes, big-endian unsigned long int] <p>Size of the resource data in bytes. Stored in hash key &quot;size&quot;.</p> </li>
</ul> <h3>parse_imp_toc_v2($tocdata)</h3>
<p>Takes as a single argument a string containing the table of contents data, and parses it into object attributes following the version 2 format (20 bytes per entry).</p>
<p><i>Format</i></p>
<ul> <li>Offset 0x00 [4 bytes, text] <p>Resource name. Stored in &quot;name&quot;. In the case of the 'DATA.FRK' text resource, this will be four spaces (' ').</p> </li> <li>Offset 0x04 [4 bytes, big-endian unsigned long int] <p>Unknown, but always zero. Stored in &quot;unknown1&quot;.</p> </li> <li>Offset 0x08 [4 bytes, big-endian unsigned long int] <p>Size of the resource data in bytes. Stored in &quot;size&quot;.</p> </li> <li>Offset 0x0C [4 bytes, text] <p>Resource type. Stored in &quot;type&quot;, and used as the key for the stored resource hash.</p> </li> <li>Offset 0x10 [4 bytes, big-endian unsigned long int] <p>Unknown, but always either zero or one. Stored in &quot;unknown2&quot;.</p> </li>
</ul> <h3>set_book_properties(%args)</h3>
<p>Sets the specified book properties. Returns 1 on success, or undef if no properties were specified.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;identifier&quot; <p>The book identifier, as might be provided as an OPF &quot;&lt;dc:identifier&gt;&quot; element.</p> </li> <li>&quot;category&quot; <p>The main book category, as might be provided as an OPF &quot;&lt;dc:subject&gt;&quot; element.</p> </li> <li>&quot;subcategory&quot; <p>The subcategory, generally a set of search arguments for the ETI website.</p> </li> <li>&quot;title&quot; <p>The book title, as might be provided as an OPF &quot;&lt;dc:title&gt;&quot; element.</p> </li> <li>&quot;lastname&quot; <p>The primary author's last name, but see the entry for &quot;firstname&quot; before deciding how to handle name storage.</p> </li> <li>&quot;middlename&quot; <p>The primary author's middle name, but see the entry for &quot;firstname&quot; before deciding how to handle name storage.</p> </li> <li>&quot;firstname&quot; <p>The primary author's first name, but this field is also used by a great many .imp books to store the entire name in &quot;First Last&quot; format. If this field is to be used this way, &quot;lastname&quot; and &quot;middlename&quot; must be blank.</p> </li>
</ul>
<p><i>Example</i></p>

<pre> $imp-&gt;set_book_properties(title =&gt; 'My Best Book',
                           category =&gt; 'Fiction',
                           firstname =&gt; 'John Q. Public');
</pre> <h2>PROCEDURES</h2>
<p>All procedures are exportable, but none are exported by default.</p> <h3>detect_resource_type(\$data)</h3>
<p>Takes as a sole argument a reference to the data component of a resource. Returns a 4-byte string containing the resource type if detected successfully, or undef otherwise.</p>
<p>Detection will not work on the &quot;DATA.FRK&quot; (' ') resource. That one must be detected separately by name/type.</p> <h3>parse_imp_resource_v1()</h3>
<p>Takes as a sole argument a string containing the data (including the 10-byte header) of a version 1 IMP resource.</p>
<p>Returns a hashref containing that data separated into the following keys:</p>
<ul> <li>&quot;name&quot; <p>The four-letter name of the resource.</p> </li> <li>&quot;type&quot; <p>The four-letter type of the resource. This is detected from the data, and is not part of the v1 header.</p> </li> <li>&quot;unknown1&quot; <p>A 16-bit unsigned int of unknown purpose. Expected values are 0 or 1.</p> <p>Use with caution. This key may be renamed later if more information is found.</p> </li> <li>&quot;size&quot; <p>The expected size in bytes of the actual resource data. A warning will be carped if this does not match the actual size of the data following the header.</p> </li> <li>&quot;data&quot; <p>The actual resource data.</p> </li>
</ul> <h3>parse_imp_resource_v2()</h3>
<p>Takes as a sole argument a string containing the data (including the 20-byte header) of a version 2 IMP resource.</p>
<p>Returns a hashref containing that data separated into the following keys:</p>
<ul> <li>&quot;name&quot; <p>The four-letter name of the resource.</p> </li> <li>&quot;unknown1&quot; <p>A 32-bit unsigned int of unknown purpose. Expected values are 0 or 1.</p> <p>Use with caution. This key may be renamed later if more information is found.</p> </li> <li>&quot;size&quot; <p>The expected size in bytes of the actual resource data. A warning will be carped if this does not match the actual size of the data following the header.</p> </li> <li>&quot;type&quot; <p>The four-letter type of the resource.</p> </li> <li>&quot;unknown2&quot; <p>A 32-bit unsigned int of unknown purpose. Expected values are 0 or 1.</p> <p>Use with caution. This key may be renamed later if more information is found.</p> </li> <li>&quot;data&quot; <p>The actual resource data.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Not finished. Do not try to use yet.</li> <li>MacPaint PICT images are not well-supported. If present in the book, they will be saved, but a warning will be carped about invalid image data.</li> <li>Support for v1 files is completely untested and implemented with some guesswork. Bug reports welcome.</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>THANKS</h2>
<p>Thanks are due to Nick Rapallo &lt;nrapallo@yahoo.ca&gt; for invaluable assistance in understanding the .IMP format and testing this code.</p>
<p>Thanks are also due to Jeffrey Kraus-yao &lt;krausyaoj@ameritech.net&gt; for his work reverse-engineering the .IMP format to begin with, and the documentation at &lt;http://krausyaoj.tripod.com/reb1200.htm&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2.</p>
