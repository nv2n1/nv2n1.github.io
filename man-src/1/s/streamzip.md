---

title: "streamzip(1)"
name: "streamzip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-streamzip/"
description: "streamzip – create a zip file from stdin"
---

<p>streamzip – create a zip file from stdin</p> <h2>SYNOPSIS</h2>
<pre><code>    producer | streamzip [opts] | consumer
    producer | streamzip [opts] -zipfile=output.zip</code></pre><h2>DESCRIPTION</h2>
<p>This program will read data from &quot;stdin&quot;, compress it into a zip container and, by default, write a <i>streamed</i> zip file to &quot;stdout&quot;. No temporary files are created.</p>
<p>The zip container written to &quot;stdout&quot; is, by necessity, written in streaming format. Most programs that read Zip files can cope with a streamed zip file, but if interoperability is important, and your workflow allows you to write the zip file directly to disk you can create a non-streamed zip file using the &quot;zipfile&quot; option.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-zip64</dt> 
<dd>Create a Zip64-compliant zip container. Use this option if the input is greater than 4Gig. <p>Default is disabled.</p> </dd> 
<dt>-zipfile=F</dt> 
<dd>Write zip container to the filename &quot;F&quot;. <p>Use the &quot;Stream&quot; option to force the creation of a streamed zip file.</p> </dd> 
<dt>-member-name=M</dt> 
<dd>This option is used to name the &quot;file&quot; in the zip container. <p>Default is '-'.</p> </dd> 
<dt>-stream</dt> 
<dd>Ignored when writing to &quot;stdout&quot;. <p>If the &quot;zipfile&quot; option is specified, including this option will trigger the creation of a streamed zip file.</p> <p>Default: Always enabled when writing to &quot;stdout&quot;, otherwise disabled.</p> </dd> 
<dt>-method=M</dt> 
<dd>Compress using method &quot;M&quot;. <p>Valid method names are</p>  <pre>    * store    Store without compression
    * deflate  Use Deflate compression [Default]
    * bzip2    Use Bzip2 compression
    * lzma     Use LZMA compression
    * xz       Use xz compression
    * zstd     Use Zstandard compression
    </pre> <p>Note that Lzma compress needs &quot;IO::Compress::Lzma&quot; to be installed.</p> <p>Note that Zstd compress needs &quot;IO::Compress::Zstd&quot; to be installed.</p> <p>Default is &quot;deflate&quot;.</p> </dd> 
<dt>-0, -1, -2, -3, -4, -5, -6, -7, -8, -9</dt> 
<dd>Sets the compression level for &quot;deflate&quot;. Ignored for all other compression methods. <p>-0 means no compression and -9 for maximum compression.</p> <p>Default is 6</p> </dd> 
<dt>-version</dt> 
<dd>Display version number</dd> 
<dt>-help</dt> 
<dd>Display help</dd>
</dl> <h3>Examples</h3>
<p>Create a zip file bt reading daa from stdin</p>

<pre>    $ echo Lorem ipsum dolor sit | perl ./bin/streamzip &gt;abcd.zip
</pre>
<p>Check the contents of &quot;abcd,zip&quot; with the standard &quot;unzip&quot; utility</p>

<pre>    Archive:  abcd.zip
      Length      Date    Time    Name
    ---------  ---------- -----   ----
           22  2021-01-08 19:45   -
    ---------                     -------
           22                     1 file
</pre>
<p>Notice how the &quot;Name&quot; is set to &quot;-&quot;. That is the default for a few zip utilities where the member name is not given.</p>
<p>If you want to explicitly name the file, use the &quot;-member-name&quot; option as follows</p>

<pre>    $ echo Lorem ipsum dolor sit | perl ./bin/streamzip -member-name latin &gt;abcd.zip
    $ unzip -l abcd.zip
    Archive:  abcd.zip
      Length      Date    Time    Name
    ---------  ---------- -----   ----
           22  2021-01-08 19:47   latin
    ---------                     -------
           22                     1 file
</pre> <h3>When to write a Streamed Zip File</h3>
<p>A Streamed Zip File is useful in situations where you cannot seek backwards/forwards in the file.</p>
<p>A good examples is when you are serving dynamic content from a Web Server straight into a socket without needing to create a temporary zip file in the filesystem.</p>
<p>Similarly if your workflow uses a Linux pipelined commands.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/IO-Compress/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=IO-Compress&gt;.</p> <h2>AUTHOR</h2>
<p>Paul Marquess <i>pmqs@cpan.org</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2019-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
