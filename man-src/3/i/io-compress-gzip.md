---
title: "IO::Compress::Gzip(3)"
name: "io-compress-gzip"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-compress-gzip/"
description: "IO::Compress::Gzip – Write RFC 1952 files/buffers"
---

<p>IO::Compress::Gzip – Write RFC 1952 files/buffers</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Compress::Gzip qw(gzip $GzipError) ;
    my $status = gzip $input =&gt; $output [,OPTS]
        or die "gzip failed: $GzipError\n";
    my $z = IO::Compress::Gzip-&gt;new( $output [,OPTS] )
        or die "gzip failed: $GzipError\n";
    $z-&gt;print($string);
    $z-&gt;printf($format, $string);
    $z-&gt;write($string);
    $z-&gt;syswrite($string [, $length, $offset]);
    $z-&gt;flush();
    $z-&gt;tell();
    $z-&gt;eof();
    $z-&gt;seek($position, $whence);
    $z-&gt;binmode();
    $z-&gt;fileno();
    $z-&gt;opened();
    $z-&gt;autoflush();
    $z-&gt;input_line_number();
    $z-&gt;newStream( [OPTS] );
    $z-&gt;deflateParams();
    $z-&gt;close() ;
    $GzipError ;
    # IO::File mode
    print $z $string;
    printf $z $format, $string;
    tell $z
    eof $z
    seek $z, $position, $whence
    binmode $z
    fileno $z
    close $z ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface that allows writing compressed data to files or buffer as defined in RFC 1952.</p>
<p>All the gzip headers defined in RFC 1952 can be created using this module.</p>
<p>For reading RFC 1952 files/buffers, see the companion module IO::Uncompress::Gunzip.</p> <h2>Functional Interface</h2>
<p>A top-level function, &quot;gzip&quot;, is provided to carry out &quot;one-shot&quot; compression between buffers and/or files. For finer control over the compression process, see the &quot;OO Interface&quot; section.</p>

<pre>    use IO::Compress::Gzip qw(gzip $GzipError) ;
    gzip $input_filename_or_reference =&gt; $output_filename_or_reference [,OPTS]
        or die &quot;gzip failed: $GzipError\n&quot;;
</pre>
<p>The functional interface needs Perl5.005 or better.</p> <h3>gzip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</h3>
<p>&quot;gzip&quot; expects at least two parameters, $input_filename_or_reference and $output_filename_or_reference and zero or more optional parameters (see &quot;Optional Parameters&quot;)</p>
<p><i>The </i><i>$input_filename_or_reference</i><i> parameter</i></p>
<p>The parameter, $input_filename_or_reference, is used to define the source of the uncompressed data.</p>
<p>It can take one of the following forms:</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $input_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for reading and the input data will be read from it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $input_filename_or_reference parameter is a filehandle, the input data will be read from it. The string '-' can be used as an alias for standard input.</dd> 
<dt>A scalar reference</dt> 
<dd>If $input_filename_or_reference is a scalar reference, the input data will be read from $$input_filename_or_reference.</dd> 
<dt>An array reference</dt> 
<dd>If $input_filename_or_reference is an array reference, each element in the array must be a filename. <p>The input data will be read from each file in turn.</p> <p>The complete array will be walked to ensure that it only contains valid filenames before any data is compressed.</p> </dd> 
<dt>An Input FileGlob string</dt> 
<dd>If $input_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;gzip&quot; will assume that it is an <i>input fileglob string</i>. The input is the list of files that match the fileglob. <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $input_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p>
<p>In addition, if $input_filename_or_reference is a simple filename, the default values for the &quot;Name&quot; and &quot;Time&quot; options will be sourced from that file.</p>
<p>If you do not want to use these defaults they can be overridden by explicitly setting the &quot;Name&quot; and &quot;Time&quot; options or by setting the &quot;Minimal&quot; parameter.</p>
<p><i>The </i><i>$output_filename_or_reference</i><i> parameter</i></p>
<p>The parameter $output_filename_or_reference is used to control the destination of the compressed data. This parameter can take one of these forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $output_filename_or_reference parameter is a simple scalar, it is assumed to be a filename. This file will be opened for writing and the compressed data will be written to it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $output_filename_or_reference parameter is a filehandle, the compressed data will be written to it. The string '-' can be used as an alias for standard output.</dd> 
<dt>A scalar reference</dt> 
<dd>If $output_filename_or_reference is a scalar reference, the compressed data will be stored in $$output_filename_or_reference.</dd> 
<dt>An Array Reference</dt> 
<dd>If $output_filename_or_reference is an array reference, the compressed data will be pushed onto the array.</dd> 
<dt>An Output FileGlob</dt> 
<dd>If $output_filename_or_reference is a string that is delimited by the characters &quot;&lt;&quot; and &quot;&gt;&quot; &quot;gzip&quot; will assume that it is an <i>output fileglob string</i>. The output is the list of files that match the fileglob. <p>When $output_filename_or_reference is an fileglob string, $input_filename_or_reference must also be a fileglob string. Anything else is an error.</p> <p>See File::GlobMapper for more details.</p> </dd>
</dl>
<p>If the $output_filename_or_reference parameter is any other type, &quot;undef&quot; will be returned.</p> <h3>Notes</h3>
<p>When $input_filename_or_reference maps to multiple files/buffers and $output_filename_or_reference is a single file/buffer the input files/buffers will be stored in $output_filename_or_reference as a concatenated series of compressed data streams.</p> <h3>Optional Parameters</h3>
<p>The optional parameters for the one-shot function &quot;gzip&quot; are (for the most part) identical to those used with the OO interface defined in the &quot;Constructor Options&quot; section. The exceptions are listed below</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option applies to any input or output data streams to &quot;gzip&quot; that are filehandles. <p>If &quot;AutoClose&quot; is specified, and the value is true, it will result in all input and/or output filehandles being closed once &quot;gzip&quot; has completed.</p> <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;BinModeIn =&gt; 0|1&quot;</dt> 
<dd>This option is now a no-op. All files will be read in binmode.</dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>The behaviour of this option is dependent on the type of output data stream.</dd>
</dl> <ul> <li>A Buffer <p>If &quot;Append&quot; is enabled, all compressed data will be append to the end of the output buffer. Otherwise the output buffer will be cleared before any compressed data is written to it.</p> </li> <li>A Filename <p>If &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any compressed data is written to it.</p> </li> <li>A Filehandle <p>If &quot;Append&quot; is enabled, the filehandle will be positioned to the end of the file via a call to &quot;seek&quot; before any compressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>When &quot;Append&quot; is specified, and set to true, it will <i>append</i> all compressed data to the output data stream.</p>
<p>So when the output is a filehandle it will carry out a seek to the eof before writing any compressed data. If the output is a filename, it will be opened for appending. If the output is a buffer, all compressed data will be appended to the existing buffer.</p>
<p>Conversely when &quot;Append&quot; is not specified, or it is present and is set to false, it will operate as follows.</p>
<p>When the output is a filename, it will truncate the contents of the file before writing any compressed data. If the output is a filehandle its position will not be changed. If the output is a buffer, it will be wiped before any compressed data is output.</p>
<p>Defaults to 0.</p> <h3>Oneshot Examples</h3>
<p>Here are a few example that show the capabilities of the module.</p>
<p><i>Streaming</i></p>
<p>This very simple command line example demonstrates the streaming capabilities of the module. The code reads data from STDIN, compresses it, and writes the compressed data to STDOUT.</p>

<pre>    $ echo hello world | perl -MIO::Compress::Gzip=gzip -e 'gzip \*STDIN =&gt; \*STDOUT' &gt;output.gz
</pre>
<p>The special filename &quot;-&quot; can be used as a standin for both &quot;\*STDIN&quot; and &quot;\*STDOUT&quot;, so the above can be rewritten as</p>

<pre>    $ echo hello world | perl -MIO::Compress::Gzip=gzip -e 'gzip &quot;-&quot; =&gt; &quot;-&quot;' &gt;output.gz
</pre>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.gz&quot;.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    my $input = &quot;file1.txt&quot;;
    gzip $input =&gt; &quot;$input.gz&quot;
        or die &quot;gzip failed: $GzipError\n&quot;;
</pre>
<p><i>Reading from a Filehandle and writing to an in-memory buffer</i></p>
<p>To read from an existing Perl filehandle, $input, and write the compressed data to a buffer, $buffer.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    use IO::File ;
    my $input = IO::File-&gt;new( &quot;&lt;file1.txt&quot; )
        or die &quot;Cannot open 'file1.txt': $!\n&quot; ;
    my $buffer ;
    gzip $input =&gt; \$buffer
        or die &quot;gzip failed: $GzipError\n&quot;;
</pre>
<p><i>Compressing multiple files</i></p>
<p>To compress all files in the directory &quot;/my/home&quot; that match &quot;*.txt&quot; and store the compressed data in the same directory</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    gzip '&lt;/my/home/*.txt&gt;' =&gt; '&lt;*.gz&gt;'
        or die &quot;gzip failed: $GzipError\n&quot;;
</pre>
<p>and if you want to compress each file one at a time, this will do the trick</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    for my $input ( glob &quot;/my/home/*.txt&quot; )
    {
        my $output = &quot;$input.gz&quot; ;
        gzip $input =&gt; $output
            or die &quot;Error compressing '$input': $GzipError\n&quot;;
    }
</pre> <h2>OO Interface</h2> <h3>Constructor</h3>
<p>The format of the constructor for &quot;IO::Compress::Gzip&quot; is shown below</p>

<pre>    my $z = IO::Compress::Gzip-&gt;new( $output [,OPTS] )
        or die &quot;IO::Compress::Gzip failed: $GzipError\n&quot;;
</pre>
<p>The constructor takes one mandatory parameter, $output, defined below and zero or more &quot;OPTS&quot;, defined in &quot;Constructor Options&quot;.</p>
<p>It returns an &quot;IO::Compress::Gzip&quot; object on success and &quot;undef&quot; on failure. The variable $GzipError will contain an error message on failure.</p>
<p>If you are running Perl 5.005 or better the object, $z, returned from IO::Compress::Gzip can be used exactly like an IO::File filehandle. This means that all normal output file operations can be carried out with $z. For example, to write to a compressed file/buffer you can use either of these forms</p>

<pre>    $z-&gt;print(&quot;hello world\n&quot;);
    print $z &quot;hello world\n&quot;;
</pre>
<p>Below is a simple exaple of using the OO interface to create an output file &quot;myfile.gz&quot; and write some data to it.</p>

<pre>    my $filename = &quot;myfile.gz&quot;;
    my $z = IO::Compress::Gzip-&gt;new($filename)
        or die &quot;IO::Compress::Gzip failed: $GzipError\n&quot;;
    $z-&gt;print(&quot;abcde&quot;);
    $z-&gt;close();
</pre>
<p>See the &quot;Examples&quot; for more.</p>
<p>The mandatory parameter $output is used to control the destination of the compressed data. This parameter can take one of these forms.</p>
<dl> 
<dt>A filename</dt> 
<dd>If the $output parameter is a simple scalar, it is assumed to be a filename. This file will be opened for writing and the compressed data will be written to it.</dd> 
<dt>A filehandle</dt> 
<dd>If the $output parameter is a filehandle, the compressed data will be written to it. The string '-' can be used as an alias for standard output.</dd> 
<dt>A scalar reference</dt> 
<dd>If $output is a scalar reference, the compressed data will be stored in $$output.</dd>
</dl>
<p>If the $output parameter is any other type, &quot;IO::Compress::Gzip&quot;::new will return undef.</p> <h3>Constructor Options</h3>
<p>&quot;OPTS&quot; is any combination of zero or more the following options:</p>
<dl> 
<dt>&quot;AutoClose =&gt; 0|1&quot;</dt> 
<dd>This option is only valid when the $output parameter is a filehandle. If specified, and the value is true, it will result in the $output being closed once either the &quot;close&quot; method is called or the &quot;IO::Compress::Gzip&quot; object is destroyed. <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Append =&gt; 0|1&quot;</dt> 
<dd>Opens $output in append mode. <p>The behaviour of this option is dependent on the type of $output.</p> </dd>
</dl> <ul> <li>A Buffer <p>If $output is a buffer and &quot;Append&quot; is enabled, all compressed data will be append to the end of $output. Otherwise $output will be cleared before any data is written to it.</p> </li> <li>A Filename <p>If $output is a filename and &quot;Append&quot; is enabled, the file will be opened in append mode. Otherwise the contents of the file, if any, will be truncated before any compressed data is written to it.</p> </li> <li>A Filehandle <p>If $output is a filehandle, the file pointer will be positioned to the end of the file via a call to &quot;seek&quot; before any compressed data is written to it. Otherwise the file pointer will not be moved.</p> </li>
</ul> <p>This parameter defaults to 0.</p> <dl> 
<dt>&quot;Merge =&gt; 0|1&quot;</dt> 
<dd>This option is used to compress input data and append it to an existing compressed data stream in $output. The end result is a single compressed data stream stored in $output. <p>It is a fatal error to attempt to use this option when $output is not an RFC 1952 data stream.</p> <p>There are a number of other limitations with the &quot;Merge&quot; option:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>This module needs to have been built with zlib 1.2.1 or better to work. A fatal error will be thrown if &quot;Merge&quot; is used with an older version of zlib.</dd> 
<dt>2.</dt> 
<dd>If $output is a file or a filehandle, it must be seekable.</dd>
</dl> <p>This parameter defaults to 0.</p> <dl> 
<dt>-Level</dt> 
<dd>Defines the compression level used by zlib. The value should either be a number between 0 and 9 (0 means no compression and 9 is maximum compression), or one of the symbolic constants defined below.  <pre>   Z_NO_COMPRESSION
   Z_BEST_SPEED
   Z_BEST_COMPRESSION
   Z_DEFAULT_COMPRESSION
    </pre> <p>The default is Z_DEFAULT_COMPRESSION.</p> <p>Note, these constants are not imported by &quot;IO::Compress::Gzip&quot; by default.</p>  <pre>    use IO::Compress::Gzip qw(:strategy);
    use IO::Compress::Gzip qw(:constants);
    use IO::Compress::Gzip qw(:all);
    </pre> </dd> 
<dt>-Strategy</dt> 
<dd>Defines the strategy used to tune the compression. Use one of the symbolic constants defined below.  <pre>   Z_FILTERED
   Z_HUFFMAN_ONLY
   Z_RLE
   Z_FIXED
   Z_DEFAULT_STRATEGY
    </pre> <p>The default is Z_DEFAULT_STRATEGY.</p> </dd> 
<dt>&quot;Minimal =&gt; 0|1&quot;</dt> 
<dd>If specified, this option will force the creation of the smallest possible compliant gzip header (which is exactly 10 bytes long) as defined in RFC 1952. <p>See the section titled &quot;Compliance&quot; in RFC 1952 for a definition of the values used for the fields in the gzip header.</p> <p>All other parameters that control the content of the gzip header will be ignored if this parameter is set to 1.</p> <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;Comment =&gt; $comment&quot;</dt> 
<dd>Stores the contents of $comment in the COMMENT field in the gzip header. By default, no comment field is written to the gzip file. <p>If the &quot;-Strict&quot; option is enabled, the comment can only consist of ISO 8859-1 characters plus line feed.</p> <p>If the &quot;-Strict&quot; option is disabled, the comment field can contain any character except NULL. If any null characters are present, the field will be truncated at the first NULL.</p> </dd> 
<dt>&quot;Name =&gt; $string&quot;</dt> 
<dd>Stores the contents of $string in the gzip NAME header field. If &quot;Name&quot; is not specified, no gzip NAME field will be created. <p>If the &quot;-Strict&quot; option is enabled, $string can only consist of ISO 8859-1 characters.</p> <p>If &quot;-Strict&quot; is disabled, then $string can contain any character except NULL. If any null characters are present, the field will be truncated at the first NULL.</p> </dd> 
<dt>&quot;Time =&gt; $number&quot;</dt> 
<dd>Sets the MTIME field in the gzip header to $number. <p>This field defaults to the time the &quot;IO::Compress::Gzip&quot; object was created if this option is not specified.</p> </dd> 
<dt>&quot;TextFlag =&gt; 0|1&quot;</dt> 
<dd>This parameter controls the setting of the FLG.FTEXT bit in the gzip header. It is used to signal that the data stored in the gzip file/buffer is probably text. <p>The default is 0.</p> </dd> 
<dt>&quot;HeaderCRC =&gt; 0|1&quot;</dt> 
<dd>When true this parameter will set the FLG.FHCRC bit to 1 in the gzip header and set the CRC16 header field to the CRC of the complete gzip header except the CRC16 field itself. <p><b>Note</b> that gzip files created with the &quot;HeaderCRC&quot; flag set to 1 cannot be read by most, if not all, of the standard gunzip utilities, most notably gzip version 1.2.4. You should therefore avoid using this option if you want to maximize the portability of your gzip files.</p> <p>This parameter defaults to 0.</p> </dd> 
<dt>&quot;OS_Code =&gt; $value&quot;</dt> 
<dd>Stores $value in the gzip OS header field. A number between 0 and 255 is valid. <p>If not specified, this parameter defaults to the OS code of the Operating System this module was built on. The value 3 is used as a catch-all for all Unix variants and unknown Operating Systems.</p> </dd> 
<dt>&quot;ExtraField =&gt; $data&quot;</dt> 
<dd>This parameter allows additional metadata to be stored in the ExtraField in the gzip header. An RFC 1952 compliant ExtraField consists of zero or more subfields. Each subfield consists of a two byte header followed by the subfield data. <p>The list of subfields can be supplied in any of the following formats</p>  <pre>    -ExtraField =&gt; [$id1, $data1,
                    $id2, $data2,
                     ...
                   ]
    -ExtraField =&gt; [ [$id1 =&gt; $data1],
                     [$id2 =&gt; $data2],
                     ...
                   ]
    -ExtraField =&gt; { $id1 =&gt; $data1,
                     $id2 =&gt; $data2,
                     ...
                   }
    </pre> <p>Where $id1, $id2 are two byte subfield ID's. The second byte of the ID cannot be 0, unless the &quot;Strict&quot; option has been disabled.</p> <p>If you use the hash syntax, you have no control over the order in which the ExtraSubFields are stored, plus you cannot have SubFields with duplicate ID.</p> <p>Alternatively the list of subfields can by supplied as a scalar, thus</p>  <pre>    -ExtraField =&gt; $rawdata
    </pre> <p>If you use the raw format, and the &quot;Strict&quot; option is enabled, &quot;IO::Compress::Gzip&quot; will check that $rawdata consists of zero or more conformant sub-fields. When &quot;Strict&quot; is disabled, $rawdata can consist of any arbitrary byte stream.</p> <p>The maximum size of the Extra Field 65535 bytes.</p> </dd> 
<dt>&quot;ExtraFlags =&gt; $value&quot;</dt> 
<dd>Sets the XFL byte in the gzip header to $value. <p>If this option is not present, the value stored in XFL field will be determined by the setting of the &quot;Level&quot; option.</p> <p>If &quot;Level =&gt; Z_BEST_SPEED&quot; has been specified then XFL is set to 2. If &quot;Level =&gt; Z_BEST_COMPRESSION&quot; has been specified then XFL is set to 4. Otherwise XFL is set to 0.</p> </dd> 
<dt>&quot;Strict =&gt; 0|1&quot;</dt> 
<dd>&quot;Strict&quot; will optionally police the values supplied with other options to ensure they are compliant with RFC1952. <p>This option is enabled by default.</p> <p>If &quot;Strict&quot; is enabled the following behaviour will be policed:</p> </dd>
</dl> <ul> <li>The value supplied with the &quot;Name&quot; option can only contain ISO 8859-1 characters.</li> <li>The value supplied with the &quot;Comment&quot; option can only contain ISO 8859-1 characters plus line-feed.</li> <li>The values supplied with the &quot;-Name&quot; and &quot;-Comment&quot; options cannot contain multiple embedded nulls.</li> <li>If an &quot;ExtraField&quot; option is specified and it is a simple scalar, it must conform to the sub-field structure as defined in RFC 1952.</li> <li>If an &quot;ExtraField&quot; option is specified the second byte of the ID will be checked in each subfield to ensure that it does not contain the reserved value 0x00.</li>
</ul> <p>When &quot;Strict&quot; is disabled the following behaviour will be policed:</p>
<ul> <li>The value supplied with &quot;-Name&quot; option can contain any character except NULL.</li> <li>The value supplied with &quot;-Comment&quot; option can contain any character except NULL.</li> <li>The values supplied with the &quot;-Name&quot; and &quot;-Comment&quot; options can contain multiple embedded nulls. The string written to the gzip header will consist of the characters up to, but not including, the first embedded NULL.</li> <li>If an &quot;ExtraField&quot; option is specified and it is a simple scalar, the structure will not be checked. The only error is if the length is too big.</li> <li>The ID header in an &quot;ExtraField&quot; sub-field can consist of any two bytes.</li>
</ul>  <h3>Examples</h3>
<p><i>Streaming</i></p>
<p>This very simple command line example demonstrates the streaming capabilities of the module. The code reads data from STDIN or all the files given on the commandline, compresses it, and writes the compressed data to STDOUT.</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    my $z = IO::Compress::Gzip-&gt;new(&quot;-&quot;, Stream =&gt; 1)
        or die &quot;IO::Compress::Gzip failed: $GzipError\n&quot;;
    while (&lt;&gt;) {
        $z-&gt;print(&quot;abcde&quot;);
    }
    $z-&gt;close();
</pre>
<p>Note the use of &quot;-&quot; to means &quot;STDOUT&quot;. Alternatively you can use &quot;\*STDOUT&quot;.</p>
<p><i>Compressing a file from the filesystem</i></p>
<p>To read the contents of the file &quot;file1.txt&quot; and write the compressed data to the file &quot;file1.txt.gz&quot; there are a few options</p>
<p>Start by creating the compression object and opening the input file</p>

<pre>    use strict ;
    use warnings ;
    use IO::Compress::Gzip qw(gzip $GzipError) ;
    my $input = &quot;file1.txt&quot;;
    my $z = IO::Compress::Gzip-&gt;new(&quot;file1.txt.gz&quot;)
        or die &quot;IO::Compress::Gzip failed: $GzipError\n&quot;;
    # open the input file
    open my $fh, &quot;&lt;&quot;, &quot;file1.txt&quot;
        or die &quot;Cannot open file1.txt: $!\n&quot;;
    # loop through the input file &amp; write to the compressed file
    while (&lt;$fh&gt;) {
        $z-&gt;print($_);
    }
    # not forgetting to close the compressed file
    $z-&gt;close();
</pre> <h2>Methods</h2> <h3>print</h3>
<p>Usage is</p>

<pre>    $z-&gt;print($data)
    print $z $data
</pre>
<p>Compresses and outputs the contents of the $data parameter. This has the same behaviour as the &quot;print&quot; built-in.</p>
<p>Returns true if successful.</p> <h3>printf</h3>
<p>Usage is</p>

<pre>    $z-&gt;printf($format, $data)
    printf $z $format, $data
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns true if successful.</p> <h3>syswrite</h3>
<p>Usage is</p>

<pre>    $z-&gt;syswrite $data
    $z-&gt;syswrite $data, $length
    $z-&gt;syswrite $data, $length, $offset
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns the number of uncompressed bytes written, or &quot;undef&quot; if unsuccessful.</p> <h3>write</h3>
<p>Usage is</p>

<pre>    $z-&gt;write $data
    $z-&gt;write $data, $length
    $z-&gt;write $data, $length, $offset
</pre>
<p>Compresses and outputs the contents of the $data parameter.</p>
<p>Returns the number of uncompressed bytes written, or &quot;undef&quot; if unsuccessful.</p> <h3>flush</h3>
<p>Usage is</p>

<pre>    $z-&gt;flush;
    $z-&gt;flush($flush_type);
</pre>
<p>Flushes any pending compressed data to the output file/buffer.</p>
<p>This method takes an optional parameter, $flush_type, that controls how the flushing will be carried out. By default the $flush_type used is &quot;Z_FINISH&quot;. Other valid values for $flush_type are &quot;Z_NO_FLUSH&quot;, &quot;Z_SYNC_FLUSH&quot;, &quot;Z_FULL_FLUSH&quot; and &quot;Z_BLOCK&quot;. It is strongly recommended that you only set the &quot;flush_type&quot; parameter if you fully understand the implications of what it does - overuse of &quot;flush&quot; can seriously degrade the level of compression achieved. See the &quot;zlib&quot; documentation for details.</p>
<p>Returns true on success.</p> <h3>tell</h3>
<p>Usage is</p>

<pre>    $z-&gt;tell()
    tell $z
</pre>
<p>Returns the uncompressed file offset.</p> <h3>eof</h3>
<p>Usage is</p>

<pre>    $z-&gt;eof();
    eof($z);
</pre>
<p>Returns true if the &quot;close&quot; method has been called.</p> <h3>seek</h3>
<pre>    $z-&gt;seek($position, $whence);
    seek($z, $position, $whence);
</pre>
<p>Provides a sub-set of the &quot;seek&quot; functionality, with the restriction that it is only legal to seek forward in the output file/buffer. It is a fatal error to attempt to seek backward.</p>
<p>Empty parts of the file/buffer will have NULL (0x00) bytes written to them.</p>
<p>The $whence parameter takes one the usual values, namely SEEK_SET, SEEK_CUR or SEEK_END.</p>
<p>Returns 1 on success, 0 on failure.</p> <h3>binmode</h3>
<p>Usage is</p>

<pre>    $z-&gt;binmode
    binmode $z ;
</pre>
<p>This is a noop provided for completeness.</p> <h3>opened</h3>
<pre>    $z-&gt;opened()
</pre>
<p>Returns true if the object currently refers to a opened file/buffer.</p> <h3>autoflush</h3>
<pre>    my $prev = $z-&gt;autoflush()
    my $prev = $z-&gt;autoflush(EXPR)
</pre>
<p>If the $z object is associated with a file or a filehandle, this method returns the current autoflush setting for the underlying filehandle. If &quot;EXPR&quot; is present, and is non-zero, it will enable flushing after every write/print operation.</p>
<p>If $z is associated with a buffer, this method has no effect and always returns &quot;undef&quot;.</p>
<p><b>Note</b> that the special variable $| <b>cannot</b> be used to set or retrieve the autoflush setting.</p> <h3>input_line_number</h3>
<pre>    $z-&gt;input_line_number()
    $z-&gt;input_line_number(EXPR)
</pre>
<p>This method always returns &quot;undef&quot; when compressing.</p> <h3>fileno</h3>
<pre>    $z-&gt;fileno()
    fileno($z)
</pre>
<p>If the $z object is associated with a file or a filehandle, &quot;fileno&quot; will return the underlying file descriptor. Once the &quot;close&quot; method is called &quot;fileno&quot; will return &quot;undef&quot;.</p>
<p>If the $z object is associated with a buffer, this method will return &quot;undef&quot;.</p> <h3>close</h3>
<pre>    $z-&gt;close() ;
    close $z ;
</pre>
<p>Flushes any pending compressed data and then closes the output file/buffer.</p>
<p>For most versions of Perl this method will be automatically invoked if the IO::Compress::Gzip object is destroyed (either explicitly or by the variable with the reference to the object going out of scope). The exceptions are Perl versions 5.005 through 5.00504 and 5.8.0. In these cases, the &quot;close&quot; method will be called automatically, but not until global destruction of all live objects when the program is terminating.</p>
<p>Therefore, if you want your scripts to be able to run on all versions of Perl, you should call &quot;close&quot; explicitly and not rely on automatic closing.</p>
<p>Returns true on success, otherwise 0.</p>
<p>If the &quot;AutoClose&quot; option has been enabled when the IO::Compress::Gzip object was created, and the object is associated with a file, the underlying file will also be closed.</p> <h3>newStream([OPTS])</h3>
<p>Usage is</p>

<pre>    $z-&gt;newStream( [OPTS] )
</pre>
<p>Closes the current compressed data stream and starts a new one.</p>
<p>OPTS consists of any of the options that are available when creating the $z object.</p>
<p>See the &quot;Constructor Options&quot; section for more details.</p> <h3>deflateParams</h3>
<p>Usage is</p>

<pre>    $z-&gt;deflateParams
</pre>
<p>TODO</p> <h2>Importing</h2>
<p>A number of symbolic constants are required by some methods in &quot;IO::Compress::Gzip&quot;. None are imported by default.</p>
<dl> 
<dt>:all</dt> 
<dd>Imports &quot;gzip&quot;, $GzipError and all symbolic constants that can be used by &quot;IO::Compress::Gzip&quot;. Same as doing this  <pre>    use IO::Compress::Gzip qw(gzip $GzipError :constants) ;
    </pre> </dd> 
<dt>:constants</dt> 
<dd>Import all symbolic constants. Same as doing this  <pre>    use IO::Compress::Gzip qw(:flush :level :strategy) ;
    </pre> </dd> 
<dt>:flush</dt> 
<dd>These symbolic constants are used by the &quot;flush&quot; method.  <pre>    Z_NO_FLUSH
    Z_PARTIAL_FLUSH
    Z_SYNC_FLUSH
    Z_FULL_FLUSH
    Z_FINISH
    Z_BLOCK
    </pre> </dd> 
<dt>:level</dt> 
<dd>These symbolic constants are used by the &quot;Level&quot; option in the constructor.  <pre>    Z_NO_COMPRESSION
    Z_BEST_SPEED
    Z_BEST_COMPRESSION
    Z_DEFAULT_COMPRESSION
    </pre> </dd> 
<dt>:strategy</dt> 
<dd>These symbolic constants are used by the &quot;Strategy&quot; option in the constructor.  <pre>    Z_FILTERED
    Z_HUFFMAN_ONLY
    Z_RLE
    Z_FIXED
    Z_DEFAULT_STRATEGY
    </pre> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Apache::GZip Revisited</h3>
<p>See IO::Compress::FAQ</p> <h3>Working with Net::FTP</h3>
<p>See IO::Compress::FAQ</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/IO-Copress/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=IO-Copress&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p>
<p>For RFC 1950, 1951 and 1952 see &lt;https://datatracker.ietf.org/doc/html/rfc1950&gt;, &lt;https://datatracker.ietf.org/doc/html/rfc1951&gt; and &lt;https://datatracker.ietf.org/doc/html/rfc1952&gt;</p>
<p>The <i>zlib</i> compression library was written by Jean-loup Gailly &quot;gzip@prep.ai.mit.edu&quot; and Mark Adler &quot;madler@alumni.caltech.edu&quot;.</p>
<p>The primary site for the <i>zlib</i> compression library is &lt;http://www.zlib.org&gt;.</p>
<p>The primary site for the <i>zlib-ng</i> compression library is &lt;https://github.com/zlib-ng/zlib-ng&gt;.</p>
<p>The primary site for gzip is &lt;http://www.gzip.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
