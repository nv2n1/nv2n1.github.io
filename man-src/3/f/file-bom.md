---
title: "File::BOM(3)"
name: "file-bom"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-bom/"
description: "File::BOM – Utilities for handling Byte Order Marks"
---

<p>File::BOM – Utilities for handling Byte Order Marks</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::BOM qw( :all )</code></pre><h3>high-level functions</h3><pre><code>    # read a file with encoding from the BOM:
    open_bom(FH, $file)
    open_bom(FH, $file, ':utf8') # the same but with a default encoding
    # get encoding too
    $encoding = open_bom(FH, $file, ':utf8');
    # open a potentially unseekable file:
    ($encoding, $spillage) = open_bom(FH, $file, ':utf8');
    # change encoding of an open handle according to BOM
    $encoding = defuse(*HANDLE);
    ($encoding, $spillage) = defuse(*HANDLE);
    # Decode a string according to leading BOM:
    $unicode = decode_from_bom($string_with_bom);
    
    # Decode a string and get the encoding:
    ($unicode, $encoding) = decode_from_bom($string_with_bom)</code></pre><h3>PerlIO::via interface</h3><pre><code>    # Read the Right Thing from a unicode file with BOM:
    open(HANDLE, '&lt;:via(File::BOM)', $filename)
    # Writing little-endian UTF-16 file with BOM:
    open(HANDLE, '&gt;:encoding(UTF-16LE):via(File::BOM)', $filename)</code></pre><h3>lower-level functions</h3><pre><code>    # read BOM encoding from a filehandle:
    $encoding = get_encoding_from_filehandle(FH)
    # Get encoding even if FH is unseekable:
    ($encoding, $spillage) = get_encoding_from_filehandle(FH);
    # Get encoding from a known unseekable handle:
    ($encdoing, $spillage) = get_encoding_from_stream(FH);
    # get encoding and BOM length from BOM at start of string:
    ($encoding, $offset) = get_encoding_from_bom($string);</code></pre><h3>variables</h3><pre><code>    # print a BOM for a known encoding
    print FH $enc2bom{$encoding};
    # get an encoding from a known BOM
    $enc = $bom2enc{$bom}</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for handling unicode byte order marks, which are to be found at the beginning of some files and streams.</p>
<p>For details about what a byte order mark is, see &lt;http://www.unicode.org/unicode/faq/utf_bom.html#BOM&gt;</p>
<p>The intention of File::BOM is for files with BOMs to be readable as seamlessly as possible, regardless of the encoding used. To that end, several different interfaces are available, as shown in the synopsis above.</p> <h2>EXPORTS</h2>
<p>Nothing by default.</p> <h3>symbols</h3>
<ul> <li><b>open_bom()</b></li> <li><b>defuse()</b></li> <li><b>decode_from_bom()</b></li> <li><b>get_encoding_from_filehandle()</b></li> <li><b>get_encoding_from_stream()</b></li> <li><b>get_encoding_from_bom()</b></li> <li>%bom2enc</li> <li>%enc2bom</li>
</ul> <h3>tags</h3>
<ul> <li>:all <p>All of the above</p> </li> <li>:subs <p>subroutines only</p> </li> <li>:vars <p>just %bom2enc and %enc2bom</p> </li>
</ul> <h2>VARIABLES</h2> <h3>%bom2enc</h3>
<p>Maps Byte Order marks to their encodings.</p>
<p>The keys of this hash are strings which represent the BOMs, the values are their encodings, in a format which is understood by Encode</p>
<p>The encodings represented in this hash are: UTF-8, UTF-16BE, UTF-16LE, UTF-32BE and UTF-32LE</p> <h3>%enc2bom</h3>
<p>A reverse-lookup hash for bom2enc, with a few aliases used in Encode, namely utf8, iso-10646-1 and UCS-2.</p>
<p>Note that UTF-16, UTF-32 and UCS-4 are not included in this hash. Mainly because Encode::encode automatically puts BOMs on output. See Encode::Unicode</p> <h2>FUNCTIONS</h2> <h3>open_bom</h3>
<pre>    $encoding = open_bom(HANDLE, $filename, $default_mode)
    ($encoding, $spill) = open_bom(HANDLE, $filename, $default_mode)
</pre>
<p>opens HANDLE for reading on $filename, setting the mode to the appropriate encoding for the BOM stored in the file.</p>
<p>On failure, a fatal error is raised, see the DIAGNOSTICS section for details on how to catch these. This is in order to allow the return value(s) to be used for other purposes.</p>
<p>If the file doesn't contain a BOM, $default_mode is used instead. Hence:</p>

<pre>    open_bom(FH, 'my_file.txt', ':utf8')
</pre>
<p>Opens my_file.txt for reading in an appropriate encoding found from the BOM in that file, or as a UTF-8 file if none is found.</p>
<p>In the absence of a $default_mode argument, the following 2 calls should be equivalent:</p>

<pre>    open_bom(FH, 'no_bom.txt');
    open(FH, '&lt;', 'no_bom.txt');
</pre>
<p>If an undefined value is passed as the handle, a symbol will be generated for it like <b>open()</b> does:</p>

<pre>    # create filehandle on the fly
    $enc = open_bom(my $fh, $filename, ':utf8');
    $line = &lt;$fh&gt;;
</pre>
<p>The filehandle will be cued up to read after the BOM. Unseekable files (e.g. fifos) will cause croaking, unless called in list context to catch spillage from the handle. Any spillage will be automatically decoded from the encoding, if found.</p>

<pre>    e.g.
    # croak if my_socket is unseekable
    open_bom(FH, 'my_socket');
    # keep spillage if my_socket is unseekable
    ($encoding, $spillage) = open_bom(FH, 'my_socket');
    # discard any spillage from open_bom
    ($encoding) = open_bom(FH, 'my_socket');
</pre> <h3>defuse</h3>
<pre>    $enc = defuse(FH);
    ($enc, $spill) = defuse(FH);
</pre>
<p>FH should be a filehandle opened for reading, it will have the relevant encoding layer pushed onto it be binmode if a BOM is found. Spillage should be Unicode, not bytes.</p>
<p>Any uncaptured spillage will be silently lost. If the handle is unseekable, use list context to avoid data loss.</p>
<p>If no BOM is found, the mode will be unaffected.</p> <h3>decode_from_bom</h3>
<pre>    $unicode_string = decode_from_bom($string, $default, $check)
    ($unicode_string, $encoding) = decode_from_bom($string, $default, $check)
</pre>
<p>Reads a BOM from the beginning of $string, decodes $string (minus the BOM) and returns it to you as a perl unicode string.</p>
<p>if $string doesn't have a BOM, $default is used instead.</p>
<p>$check, if supplied, is passed to Encode::decode as the third argument.</p>
<p>If there's no BOM and no default, the original string is returned and encoding is ''.</p>
<p>See Encode</p> <h3>get_encoding_from_filehandle</h3>
<pre>    $encoding = get_encoding_from_filehandle(HANDLE)
    ($encoding, $spillage) = get_encoding_from_filehandle(HANDLE)
</pre>
<p>Returns the encoding found in the given filehandle.</p>
<p>The handle should be opened in a non-unicode way (e.g. mode '&lt;:bytes') so that the BOM can be read in its natural state.</p>
<p>After calling, the handle will be set to read at a point after the BOM (or at the beginning of the file if no BOM was found)</p>
<p>If called in scalar context, unseekable handles cause a <b>croak()</b>.</p>
<p>If called in list context, unseekable handles will be read byte-by-byte and any spillage will be returned. See <b>get_encoding_from_stream()</b></p> <h3>get_encoding_from_stream</h3>
<pre>    ($encoding, $spillage) = get_encoding_from_stream(*FH);
</pre>
<p>Read a BOM from an unrewindable source. This means reading the stream one byte at a time until either a BOM is found or every possible BOM is ruled out. Any non-BOM bytes read from the handle will be returned in $spillage.</p>
<p>If a BOM is found and the spillage contains a partial character (judging by the expected character width for the encoding) more bytes will be read from the handle to ensure that a complete character is returned.</p>
<p>Spillage is always in bytes, not characters.</p>
<p>This function is less efficient than get_encoding_from_filehandle, but should work just as well on a seekable handle as on an unseekable one.</p> <h3>get_encoding_from_bom</h3>
<pre>    ($encoding, $offset) = get_encoding_from_bom($string)
</pre>
<p>Returns the encoding and length in bytes of the BOM in $string.</p>
<p>If there is no BOM, an empty string is returned and $offset is zero.</p>
<p>To get the data from the string, the following should work:</p>

<pre>    use Encode;
    my($encoding, $offset) = get_encoding_from_bom($string);
    if ($encoding) {
        $string = decode($encoding, substr($string, $offset))
    }
</pre> <h2>PerlIO::via interface</h2>
<p>File::BOM can be used as a PerlIO::via interface.</p>

<pre>    open(HANDLE, '&lt;:via(File::BOM)', 'my_file.txt');
    open(HANDLE, '&gt;:encoding(UTF-16LE):via(File::BOM)', 'out_file.txt');
    print &quot;foo\n&quot;; # BOM is written to file here
</pre>
<p>This method is less prone to errors on non-seekable files as spillage is incorporated into an internal buffer, but it doesn't give you any information about the encoding being used, or indeed whether or not a BOM was present.</p>
<p>There are a few known problems with this interface, especially surrounding <b>seek()</b> and <b>tell()</b>, please see the BUGS section for more details about this.</p> <h3>Reading</h3>
<p>The via(File::BOM) layer must be added before the handle is read from, otherwise any BOM will be missed. If there is no BOM, no decoding will be done.</p>
<p>Because of a limitation in PerlIO::via, <b>read()</b> always works on bytes, not characters. BOM decoding will still be done but output will be bytes of UTF-8.</p>

<pre>    open(BOM, '&lt;:via(File::BOM)', $file);
    $bytes_read = read(BOM, $buffer, $length);
    $unicode = decode('UTF-8', $buffer, Encode::FB_QUIET);
    # Now $unicode is valid unicode and $buffer contains any left-over bytes
</pre> <h3>Writing</h3>
<p>Add the via(File::BOM) layer on top of a unicode encoding layer to print a BOM at the start of the output file. This needs to be done before any data is written. The BOM is written as part of the first print command on the handle, so if you don't print anything to the handle, you won't get a BOM.</p>
<p>There is a &quot;Wide character in print&quot; warning generated when the via(File::BOM) layer doesn't receive utf8 on writing. This glitch was resolved in perl version 5.8.7, but if your perl version is older than that, you'll need to make sure that the via(File::BOM) layer receives utf8 like this:</p>

<pre>    # This works OK
    open(FH, '&gt;:encoding(UTF-16LE):via(File::BOM):utf8', $filename)
    # This generates warnings with older perls
    open(FH, '&gt;:encoding(UTF-16LE):via(File::BOM)', $filename)
</pre> <h3>Seeking</h3>
<p>Seeking with SEEK_SET results in an offset equal to the length of any detected BOM being applied to the position parameter. Thus:</p>

<pre>    # Seek to end of BOM (not start of file!)
    seek(FILE_BOM_HANDLE, 0, SEEK_SET)
</pre> <h3>Telling</h3>
<p>In order to work correctly with <b>seek()</b>, <b>tell()</b> also returns a postion adjusted by the length of the BOM.</p> <h2>SEE ALSO</h2>
<ul> <li>Encode</li> <li>Encode::Unicode</li> <li>&lt;http://www.unicode.org/unicode/faq/utf_bom.html#BOM&gt;</li>
</ul> <h2>DIAGNOSTICS</h2>
<p>The following exceptions are raised via <b>croak()</b></p>
<ul> <li>Couldn't read '&lt;filename&gt;': $! <p><b>open_bom()</b> couldn't open the given file for reading</p> </li> <li>Couldn't set binmode of handle opened on '&lt;filename&gt;' to '&lt;mode&gt;': $! <p><b>open_bom()</b> couldn't set the binmode of the handle</p> </li> <li>No string <p>decode_from_bom called on an undefined value</p> </li> <li>Unseekable handle: $! <p><b>get_encoding_from_filehandle()</b> or <b>open_bom()</b> called on an unseekable file or handle in scalar context.</p> </li> <li>Couldn't read from handle: $! <p><b>_get_encoding_seekable()</b> couldn't read the handle. This function is called from <b>get_encoding_from_filehandle()</b>, <b>defuse()</b> and <b>open_bom()</b></p> </li> <li>Couldn't reset read position: $! <p>_get_encoding_seekable couldn't seek to the position after the BOM.</p> </li> <li>Couldn't read byte: $! <p>get_encoding_from_stream couldn't read from the handle. This function is called from <b>get_encoding_from_filehandle()</b> and <b>open_bom()</b> when the handle or file is unseekable.</p> </li>
</ul> <h2>BUGS</h2>
<p>Older versions of PerlIO::via have a few problems with writing, see above.</p>
<p>The current version of PerlIO::via has limitations with regard to seek and tell, currently only line-wise seek and tell are supported by this module. If <b>read()</b> is used to read partial lines, <b>tell()</b> will still give the position of the end of the last line read.</p>
<p>Under windows, <b>tell()</b> seems to return erroneously when reading files with unix line endings.</p>
<p>Under windows, warnings may be generated when using the PerlIO::via interface to read UTF-16LE and UTF-32LE encoded files. This seems to be a bug in the relevant encoding(...) layers.</p> <h2>AUTHOR</h2>
<p>Matt Lawrence &lt;mattlaw@cpan.org&gt;</p>
<p>With thanks to Mark Fowler and Steve Purkis for additional tests and advice.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Matt Lawrence, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
