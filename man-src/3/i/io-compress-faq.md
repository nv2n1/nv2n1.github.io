---
title: "IO::Compress::FAQ(3)"
name: "io-compress-faq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-compress-faq/"
description: "IO::Compress::FAQ – Frequently Asked Questions about IO::Compress"
---

<p>IO::Compress::FAQ -- Frequently Asked Questions about IO::Compress</p> <h2>DESCRIPTION</h2>
<p>Common questions answered.</p> <h2>GENERAL</h2> <h3>Compatibility with Unix compress/uncompress.</h3>
<p>Although &quot;Compress::Zlib&quot; has a pair of functions called &quot;compress&quot; and &quot;uncompress&quot;, they are <i>not</i> related to the Unix programs of the same name. The &quot;Compress::Zlib&quot; module is not compatible with Unix &quot;compress&quot;.</p>
<p>If you have the &quot;uncompress&quot; program available, you can use this to read compressed files</p>

<pre>    open F, &quot;uncompress -c $filename |&quot;;
    while (&lt;F&gt;)
    {
        ...
</pre>
<p>Alternatively, if you have the &quot;gunzip&quot; program available, you can use this to read compressed files</p>

<pre>    open F, &quot;gunzip -c $filename |&quot;;
    while (&lt;F&gt;)
    {
        ...
</pre>
<p>and this to write compress files, if you have the &quot;compress&quot; program available</p>

<pre>    open F, &quot;| compress -c $filename &quot;;
    print F &quot;data&quot;;
    ...
    close F ;
</pre> <h3>Accessing .tar.Z files</h3>
<p>The &quot;Archive::Tar&quot; module can optionally use &quot;Compress::Zlib&quot; (via the &quot;IO::Zlib&quot; module) to access tar files that have been compressed with &quot;gzip&quot;. Unfortunately tar files compressed with the Unix &quot;compress&quot; utility cannot be read by &quot;Compress::Zlib&quot; and so cannot be directly accessed by &quot;Archive::Tar&quot;.</p>
<p>If the &quot;uncompress&quot; or &quot;gunzip&quot; programs are available, you can use one of these workarounds to read &quot;.tar.Z&quot; files from &quot;Archive::Tar&quot;</p>
<p>Firstly with &quot;uncompress&quot;</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    open F, &quot;uncompress -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
</pre>
<p>and this with &quot;gunzip&quot;</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    open F, &quot;gunzip -c $filename |&quot;;
    my $tar = Archive::Tar-&gt;new(*F);
    ...
</pre>
<p>Similarly, if the &quot;compress&quot; program is available, you can use this to write a &quot;.tar.Z&quot; file</p>

<pre>    use strict;
    use warnings;
    use Archive::Tar;
    use IO::File;
    my $fh = IO::File-&gt;new( &quot;| compress -c &gt;$filename&quot; );
    my $tar = Archive::Tar-&gt;new();
    ...
    $tar-&gt;write($fh);
    $fh-&gt;close ;
</pre> <h3>How do I recompress using a different compression?</h3>
<p>This is easier that you might expect if you realise that all the &quot;IO::Compress::*&quot; objects are derived from &quot;IO::File&quot; and that all the &quot;IO::Uncompress::*&quot; modules can read from an &quot;IO::File&quot; filehandle.</p>
<p>So, for example, say you have a file compressed with gzip that you want to recompress with bzip2. Here is all that is needed to carry out the recompression.</p>

<pre>    use IO::Uncompress::Gunzip ':all';
    use IO::Compress::Bzip2 ':all';
    my $gzipFile = &quot;somefile.gz&quot;;
    my $bzipFile = &quot;somefile.bz2&quot;;
    my $gunzip = IO::Uncompress::Gunzip-&gt;new( $gzipFile )
        or die &quot;Cannot gunzip $gzipFile: $GunzipError\n&quot; ;
    bzip2 $gunzip =&gt; $bzipFile
        or die &quot;Cannot bzip2 to $bzipFile: $Bzip2Error\n&quot; ;
</pre>
<p>Note, there is a limitation of this technique. Some compression file formats store extra information along with the compressed data payload. For example, gzip can optionally store the original filename and Zip stores a lot of information about the original file. If the original compressed file contains any of this extra information, it will not be transferred to the new compressed file using the technique above.</p> <h2>ZIP</h2> <h3>What Compression Types do IO::Compress::Zip &amp; IO::Uncompress::Unzip support?</h3>
<p>The following compression formats are supported by &quot;IO::Compress::Zip&quot; and &quot;IO::Uncompress::Unzip&quot;</p>
<ul> <li>Store (method 0) <p>No compression at all.</p> </li> <li>Deflate (method 8) <p>This is the default compression used when creating a zip file with &quot;IO::Compress::Zip&quot;.</p> </li> <li>Bzip2 (method 12) <p>Only supported if the &quot;IO-Compress-Bzip2&quot; module is installed.</p> </li> <li>Lzma (method 14) <p>Only supported if the &quot;IO-Compress-Lzma&quot; module is installed.</p> </li>
</ul> <h3>Can I Read/Write Zip files larger the 4 Gig?</h3>
<p>Yes, both the &quot;IO-Compress-Zip&quot; and &quot;IO-Uncompress-Unzip&quot; modules support the zip feature called <i>Zip64</i>. That allows them to read/write files/buffers larger than 4Gig.</p>
<p>If you are creating a Zip file using the one-shot interface, and any of the input files is greater than 4Gig, a zip64 complaint zip file will be created.</p>

<pre>    zip &quot;really-large-file&quot; =&gt; &quot;my.zip&quot;;
</pre>
<p>Similarly with the one-shot interface, if the input is a buffer larger than 4 Gig, a zip64 complaint zip file will be created.</p>

<pre>    zip \$really_large_buffer =&gt; &quot;my.zip&quot;;
</pre>
<p>The one-shot interface allows you to force the creation of a zip64 zip file by including the &quot;Zip64&quot; option.</p>

<pre>    zip $filehandle =&gt; &quot;my.zip&quot;, Zip64 =&gt; 1;
</pre>
<p>If you want to create a zip64 zip file with the OO interface you must specify the &quot;Zip64&quot; option.</p>

<pre>    my $zip = IO::Compress::Zip-&gt;new( &quot;whatever&quot;, Zip64 =&gt; 1 );
</pre>
<p>When uncompressing with &quot;IO-Uncompress-Unzip&quot;, it will automatically detect if the zip file is zip64.</p>
<p>If you intend to manipulate the Zip64 zip files created with &quot;IO-Compress-Zip&quot; using an external zip/unzip, make sure that it supports Zip64.</p>
<p>In particular, if you are using Info-Zip you need to have zip version 3.x or better to update a Zip64 archive and unzip version 6.x to read a zip64 archive.</p> <h3>Can I write more that 64K entries is a Zip files?</h3>
<p>Yes. Zip64 allows this. See previous question.</p> <h3>Zip Resources</h3>
<p>The primary reference for zip files is the &quot;appnote&quot; document available at &lt;http://www.pkware.com/documents/casestudies/APPNOTE.TXT&gt;</p>
<p>If you need to investigate the extra fields that are used in zip files the &quot;appnote&quot; document covers a lot of them. The Info-ZIP zip distribution, available at &lt;https://infozip.sourceforge.net/&gt;, contains additional extra field definitions. Look for the file &quot;extrafld.txt&quot;.</p> <h2>GZIP</h2> <h3>Gzip Resources</h3>
<p>The primary reference for gzip files is RFC 1952 &lt;https://datatracker.ietf.org/doc/html/rfc1952&gt;</p>
<p>The primary site for gzip is &lt;http://www.gzip.org&gt;.</p> <h3>Dealing with concatenated gzip files</h3>
<p>If the gunzip program encounters a file containing multiple gzip files concatenated together it will automatically uncompress them all. The example below illustrates this behaviour</p>

<pre>    $ echo abc | gzip -c &gt;x.gz
    $ echo def | gzip -c &gt;&gt;x.gz
    $ gunzip -c x.gz
    abc
    def
</pre>
<p>By default &quot;IO::Uncompress::Gunzip&quot; will <i>not</i> behave like the gunzip program. It will only uncompress the first gzip data stream in the file, as shown below</p>

<pre>    $ perl -MIO::Uncompress::Gunzip=:all -e 'gunzip &quot;x.gz&quot; =&gt; \*STDOUT'
    abc
</pre>
<p>To force &quot;IO::Uncompress::Gunzip&quot; to uncompress all the gzip data streams, include the &quot;MultiStream&quot; option, as shown below</p>

<pre>    $ perl -MIO::Uncompress::Gunzip=:all -e 'gunzip &quot;x.gz&quot; =&gt; \*STDOUT, MultiStream =&gt; 1'
    abc
    def
</pre> <h3>Reading bgzip files with IO::Uncompress::Gunzip</h3>
<p>A &quot;bgzip&quot; file consists of a series of valid gzip-compliant data streams concatenated together. To read a file created by &quot;bgzip&quot; with &quot;IO::Uncompress::Gunzip&quot; use the &quot;MultiStream&quot; option as shown in the previous section.</p>
<p>See the section titled &quot;The BGZF compression format&quot; in &lt;http://samtools.github.io/hts-specs/SAMv1.pdf&gt; for a definition of &quot;bgzip&quot;.</p> <h2>ZLIB</h2> <h3>Zlib Resources</h3>
<p>The primary site for the <i>zlib</i> compression library is &lt;http://www.zlib.org&gt;.</p> <h2>Bzip2</h2> <h3>Bzip2 Resources</h3>
<p>The primary site for bzip2 is &lt;http://www.bzip.org&gt;.</p> <h3>Dealing with Concatenated bzip2 files</h3>
<p>If the bunzip2 program encounters a file containing multiple bzip2 files concatenated together it will automatically uncompress them all. The example below illustrates this behaviour</p>

<pre>    $ echo abc | bzip2 -c &gt;x.bz2
    $ echo def | bzip2 -c &gt;&gt;x.bz2
    $ bunzip2 -c x.bz2
    abc
    def
</pre>
<p>By default &quot;IO::Uncompress::Bunzip2&quot; will <i>not</i> behave like the bunzip2 program. It will only uncompress the first bunzip2 data stream in the file, as shown below</p>

<pre>    $ perl -MIO::Uncompress::Bunzip2=:all -e 'bunzip2 &quot;x.bz2&quot; =&gt; \*STDOUT'
    abc
</pre>
<p>To force &quot;IO::Uncompress::Bunzip2&quot; to uncompress all the bzip2 data streams, include the &quot;MultiStream&quot; option, as shown below</p>

<pre>    $ perl -MIO::Uncompress::Bunzip2=:all -e 'bunzip2 &quot;x.bz2&quot; =&gt; \*STDOUT, MultiStream =&gt; 1'
    abc
    def
</pre> <h3>Interoperating with Pbzip2</h3>
<p>Pbzip2 (&lt;http://compression.ca/pbzip2/&gt;) is a parallel implementation of bzip2. The output from pbzip2 consists of a series of concatenated bzip2 data streams.</p>
<p>By default &quot;IO::Uncompress::Bzip2&quot; will only uncompress the first bzip2 data stream in a pbzip2 file. To uncompress the complete pbzip2 file you must include the &quot;MultiStream&quot; option, like this.</p>

<pre>    bunzip2 $input =&gt; \$output, MultiStream =&gt; 1
        or die &quot;bunzip2 failed: $Bunzip2Error\n&quot;;
</pre> <h2>HTTP &amp; NETWORK</h2> <h3>Apache::GZip Revisited</h3>
<p>Below is a mod_perl Apache compression module, called &quot;Apache::GZip&quot;, taken from &lt;http://perl.apache.org/docs/tutorials/tips/mod_perl_tricks/mod_perl_tricks.html#On_the_Fly_Compression&gt;</p>

<pre>  package Apache::GZip;
  #File: Apache::GZip.pm
  use strict vars;
  use Apache::Constants ':common';
  use Compress::Zlib;
  use IO::File;
  use constant GZIP_MAGIC =&gt; 0x1f8b;
  use constant OS_MAGIC =&gt; 0x03;
  sub handler {
      my $r = shift;
      my ($fh,$gz);
      my $file = $r-&gt;filename;
      return DECLINED unless $fh=IO::File-&gt;new($file);
      $r-&gt;header_out('Content-Encoding'=&gt;'gzip');
      $r-&gt;send_http_header;
      return OK if $r-&gt;header_only;
      tie *STDOUT,'Apache::GZip',$r;
      print($_) while &lt;$fh&gt;;
      untie *STDOUT;
      return OK;
  }
  sub TIEHANDLE {
      my($class,$r) = @_;
      # initialize a deflation stream
      my $d = deflateInit(-WindowBits=&gt;-MAX_WBITS()) || return undef;
      # gzip header -- don't ask how I found out
      $r-&gt;print(pack(&quot;nccVcc&quot;,GZIP_MAGIC,Z_DEFLATED,0,time(),0,OS_MAGIC));
      return bless { r   =&gt; $r,
                     crc =&gt;  crc32(undef),
                     d   =&gt; $d,
                     l   =&gt;  0
                   },$class;
  }
  sub PRINT {
      my $self = shift;
      foreach (@_) {
        # deflate the data
        my $data = $self-&gt;{d}-&gt;deflate($_);
        $self-&gt;{r}-&gt;print($data);
        # keep track of its length and crc
        $self-&gt;{l} += length($_);
        $self-&gt;{crc} = crc32($_,$self-&gt;{crc});
      }
  }
  sub DESTROY {
     my $self = shift;
     # flush the output buffers
     my $data = $self-&gt;{d}-&gt;flush;
     $self-&gt;{r}-&gt;print($data);
     # print the CRC and the total length (uncompressed)
     $self-&gt;{r}-&gt;print(pack(&quot;LL&quot;,@{$self}{qw/crc l/}));
  }
  1;
</pre>
<p>Here's the Apache configuration entry you'll need to make use of it. Once set it will result in everything in the /compressed directory will be compressed automagically.</p>

<pre>  &lt;Location /compressed&gt;
     SetHandler  perl-script
     PerlHandler Apache::GZip
  &lt;/Location&gt;
</pre>
<p>Although at first sight there seems to be quite a lot going on in &quot;Apache::GZip&quot;, you could sum up what the code was doing as follows -- read the contents of the file in &quot;$r-&gt;filename&quot;, compress it and write the compressed data to standard output. That's all.</p>
<p>This code has to jump through a few hoops to achieve this because</p>
<dl> 
<dt>1.</dt> 
<dd>The gzip support in &quot;Compress::Zlib&quot; version 1.x can only work with a real filesystem filehandle. The filehandles used by Apache modules are not associated with the filesystem.</dd> 
<dt>2.</dt> 
<dd>That means all the gzip support has to be done by hand - in this case by creating a tied filehandle to deal with creating the gzip header and trailer.</dd>
</dl>
<p>&quot;IO::Compress::Gzip&quot; doesn't have that filehandle limitation (this was one of the reasons for writing it in the first place). So if &quot;IO::Compress::Gzip&quot; is used instead of &quot;Compress::Zlib&quot; the whole tied filehandle code can be removed. Here is the rewritten code.</p>

<pre>  package Apache::GZip;
  use strict vars;
  use Apache::Constants ':common';
  use IO::Compress::Gzip;
  use IO::File;
  sub handler {
      my $r = shift;
      my ($fh,$gz);
      my $file = $r-&gt;filename;
      return DECLINED unless $fh=IO::File-&gt;new($file);
      $r-&gt;header_out('Content-Encoding'=&gt;'gzip');
      $r-&gt;send_http_header;
      return OK if $r-&gt;header_only;
      my $gz = IO::Compress::Gzip-&gt;new( '-', Minimal =&gt; 1 )
          or return DECLINED ;
      print $gz $_ while &lt;$fh&gt;;
      return OK;
  }
</pre>
<p>or even more succinctly, like this, using a one-shot gzip</p>

<pre>  package Apache::GZip;
  use strict vars;
  use Apache::Constants ':common';
  use IO::Compress::Gzip qw(gzip);
  sub handler {
      my $r = shift;
      $r-&gt;header_out('Content-Encoding'=&gt;'gzip');
      $r-&gt;send_http_header;
      return OK if $r-&gt;header_only;
      gzip $r-&gt;filename =&gt; '-', Minimal =&gt; 1
        or return DECLINED ;
      return OK;
  }
  1;
</pre>
<p>The use of one-shot &quot;gzip&quot; above just reads from &quot;$r-&gt;filename&quot; and writes the compressed data to standard output.</p>
<p>Note the use of the &quot;Minimal&quot; option in the code above. When using gzip for Content-Encoding you should <i>always</i> use this option. In the example above it will prevent the filename being included in the gzip header and make the size of the gzip data stream a slight bit smaller.</p> <h3>Compressed files and Net::FTP</h3>
<p>The &quot;Net::FTP&quot; module provides two low-level methods called &quot;stor&quot; and &quot;retr&quot; that both return filehandles. These filehandles can used with the &quot;IO::Compress/Uncompress&quot; modules to compress or uncompress files read from or written to an FTP Server on the fly, without having to create a temporary file.</p>
<p>Firstly, here is code that uses &quot;retr&quot; to uncompressed a file as it is read from the FTP Server.</p>

<pre>    use Net::FTP;
    use IO::Uncompress::Gunzip qw(:all);
    my $ftp = Net::FTP-&gt;new( ... )
    my $retr_fh = $ftp-&gt;retr($compressed_filename);
    gunzip $retr_fh =&gt; $outFilename, AutoClose =&gt; 1
        or die &quot;Cannot uncompress '$compressed_file': $GunzipError\n&quot;;
</pre>
<p>and this to compress a file as it is written to the FTP Server</p>

<pre>    use Net::FTP;
    use IO::Compress::Gzip qw(:all);
    my $stor_fh = $ftp-&gt;stor($filename);
    gzip &quot;filename&quot; =&gt; $stor_fh, AutoClose =&gt; 1
        or die &quot;Cannot compress '$filename': $GzipError\n&quot;;
</pre> <h2>MISC</h2> <h3>Using &quot;InputLength&quot; to uncompress data embedded in a larger file/buffer.</h3>
<p>A fairly common use-case is where compressed data is embedded in a larger file/buffer and you want to read both.</p>
<p>As an example consider the structure of a zip file. This is a well-defined file format that mixes both compressed and uncompressed sections of data in a single file.</p>
<p>For the purposes of this discussion you can think of a zip file as sequence of compressed data streams, each of which is prefixed by an uncompressed local header. The local header contains information about the compressed data stream, including the name of the compressed file and, in particular, the length of the compressed data stream.</p>
<p>To illustrate how to use &quot;InputLength&quot; here is a script that walks a zip file and prints out how many lines are in each compressed file (if you intend write code to walking through a zip file for real see &quot;Walking through a zip file&quot; in IO::Uncompress::Unzip ). Also, although this example uses the zlib-based compression, the technique can be used by the other &quot;IO::Uncompress::*&quot; modules.</p>

<pre>    use strict;
    use warnings;
    use IO::File;
    use IO::Uncompress::RawInflate qw(:all);
    use constant ZIP_LOCAL_HDR_SIG  =&gt; 0x04034b50;
    use constant ZIP_LOCAL_HDR_LENGTH =&gt; 30;
    my $file = $ARGV[0] ;
    my $fh = IO::File-&gt;new( &quot;&lt;$file&quot; )
                or die &quot;Cannot open '$file': $!\n&quot;;
    while (1)
    {
        my $sig;
        my $buffer;
        my $x ;
        ($x = $fh-&gt;read($buffer, ZIP_LOCAL_HDR_LENGTH)) == ZIP_LOCAL_HDR_LENGTH
            or die &quot;Truncated file: $!\n&quot;;
        my $signature = unpack (&quot;V&quot;, substr($buffer, 0, 4));
        last unless $signature == ZIP_LOCAL_HDR_SIG;
        # Read Local Header
        my $gpFlag             = unpack (&quot;v&quot;, substr($buffer, 6, 2));
        my $compressedMethod   = unpack (&quot;v&quot;, substr($buffer, 8, 2));
        my $compressedLength   = unpack (&quot;V&quot;, substr($buffer, 18, 4));
        my $uncompressedLength = unpack (&quot;V&quot;, substr($buffer, 22, 4));
        my $filename_length    = unpack (&quot;v&quot;, substr($buffer, 26, 2));
        my $extra_length       = unpack (&quot;v&quot;, substr($buffer, 28, 2));
        my $filename ;
        $fh-&gt;read($filename, $filename_length) == $filename_length
            or die &quot;Truncated file\n&quot;;
        $fh-&gt;read($buffer, $extra_length) == $extra_length
            or die &quot;Truncated file\n&quot;;
        if ($compressedMethod != 8 &amp;&amp; $compressedMethod != 0)
        {
            warn &quot;Skipping file '$filename' - not deflated $compressedMethod\n&quot;;
            $fh-&gt;read($buffer, $compressedLength) == $compressedLength
                or die &quot;Truncated file\n&quot;;
            next;
        }
        if ($compressedMethod == 0 &amp;&amp; $gpFlag &amp; 8 == 8)
        {
            die &quot;Streamed Stored not supported for '$filename'\n&quot;;
        }
        next if $compressedLength == 0;
        # Done reading the Local Header
        my $inf = IO::Uncompress::RawInflate-&gt;new( $fh,
                            Transparent =&gt; 1,
                            InputLength =&gt; $compressedLength )
          or die &quot;Cannot uncompress $file [$filename]: $RawInflateError\n&quot;  ;
        my $line_count = 0;
        while (&lt;$inf&gt;)
        {
            ++ $line_count;
        }
        print &quot;$filename: $line_count\n&quot;;
    }
</pre>
<p>The majority of the code above is concerned with reading the zip local header data. The code that I want to focus on is at the bottom.</p>

<pre>    while (1) {
        # read local zip header data
        # get $filename
        # get $compressedLength
        my $inf = IO::Uncompress::RawInflate-&gt;new( $fh,
                            Transparent =&gt; 1,
                            InputLength =&gt; $compressedLength )
          or die &quot;Cannot uncompress $file [$filename]: $RawInflateError\n&quot;  ;
        my $line_count = 0;
        while (&lt;$inf&gt;)
        {
            ++ $line_count;
        }
        print &quot;$filename: $line_count\n&quot;;
    }
</pre>
<p>The call to &quot;IO::Uncompress::RawInflate&quot; creates a new filehandle $inf that can be used to read from the parent filehandle $fh, uncompressing it as it goes. The use of the &quot;InputLength&quot; option will guarantee that <i>at most</i> $compressedLength bytes of compressed data will be read from the $fh filehandle (The only exception is for an error case like a truncated file or a corrupt data stream).</p>
<p>This means that once RawInflate is finished $fh will be left at the byte directly after the compressed data stream.</p>
<p>Now consider what the code looks like without &quot;InputLength&quot;</p>

<pre>    while (1) {
        # read local zip header data
        # get $filename
        # get $compressedLength
        # read all the compressed data into $data
        read($fh, $data, $compressedLength);
        my $inf = IO::Uncompress::RawInflate-&gt;new( \$data,
                            Transparent =&gt; 1 )
          or die &quot;Cannot uncompress $file [$filename]: $RawInflateError\n&quot;  ;
        my $line_count = 0;
        while (&lt;$inf&gt;)
        {
            ++ $line_count;
        }
        print &quot;$filename: $line_count\n&quot;;
    }
</pre>
<p>The difference here is the addition of the temporary variable $data. This is used to store a copy of the compressed data while it is being uncompressed.</p>
<p>If you know that $compressedLength isn't that big then using temporary storage won't be a problem. But if $compressedLength is very large or you are writing an application that other people will use, and so have no idea how big $compressedLength will be, it could be an issue.</p>
<p>Using &quot;InputLength&quot; avoids the use of temporary storage and means the application can cope with large compressed data streams.</p>
<p>One final point -- obviously &quot;InputLength&quot; can only be used whenever you know the length of the compressed data beforehand, like here with a zip file.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs//issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=&gt;.</p> <h2>SEE ALSO</h2>
<p>Compress::Zlib, IO::Compress::Gzip, IO::Uncompress::Gunzip, IO::Compress::Deflate, IO::Uncompress::Inflate, IO::Compress::RawDeflate, IO::Uncompress::RawInflate, IO::Compress::Bzip2, IO::Uncompress::Bunzip2, IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz, IO::Uncompress::UnXz, IO::Compress::Lzip, IO::Uncompress::UnLzip, IO::Compress::Lzop, IO::Uncompress::UnLzop, IO::Compress::Lzf, IO::Uncompress::UnLzf, IO::Compress::Zstd, IO::Uncompress::UnZstd, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress</p>
<p>IO::Compress::FAQ</p>
<p>File::GlobMapper, Archive::Zip, Archive::Tar, IO::Zlib</p> <h2>AUTHOR</h2>
<p>This module was written by Paul Marquess, &quot;pmqs@cpan.org&quot;.</p> <h2>MODIFICATION HISTORY</h2>
<p>See the Changes file.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
