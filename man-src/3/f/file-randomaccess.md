---
title: "File::RandomAccess(3)"
name: "file-randomaccess"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-randomaccess/"
description: "File::RandomAccess – Random access reads of sequential file or scalar"
---

<p>File::RandomAccess – Random access reads of sequential file or scalar</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::RandomAccess;
    $raf = File::RandomAccess-&gt;new(\*FILE, $disableSeekTest);
    $raf = File::RandomAccess-&gt;new(\$data);
    $err = $raf-&gt;Seek($pos);
    $num = $raf-&gt;Read($buff, $bytes);</code></pre><h2>DESCRIPTION</h2>
<p>Allows random access to sequential file by buffering the file if necessary. Also allows access to data in memory to be accessed as if it were a file.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Creates a new RandomAccess object given a file reference or reference to data in memory.  <pre>    # Read from open file or pipe
    $raf = File::RandomAccess-&gt;new(\*FILE);
    # Read from data in memory
    $raf = File::RandomAccess-&gt;new(\$data);
    </pre> </dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object or RandomAccess class name. <p>1) File reference or scalar reference.</p> <p>2) Flag set if file is already random access (disables automatic SeekTest).</p> </dd> 
<dt>Returns:</dt> 
<dd>Reference to RandomAccess object.</dd>
</dl> 
<dl> 
<dt><b>SeekTest</b></dt> 
<dd>Performs test <b>seek()</b> on file to determine if buffering is necessary. If the <b>seek()</b> fails, then the file is buffered to allow random access. <b>SeekTest</b>() is automatically called from <b>new</b> unless specified.  <pre>    $result = $raf-&gt;SeekTest();
    </pre> </dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object.</dd> 
<dt>Returns:</dt> 
<dd>1 if seek test passed (ie. no buffering required).</dd> 
<dt>Notes:</dt> 
<dd>Must be called before any other i/o.</dd>
</dl> 
<dl> 
<dt><b>Tell</b></dt> 
<dd>Get current position in file  <pre>    $pos = $raf-&gt;Tell();
    </pre> </dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object.</dd> 
<dt>Returns:</dt> 
<dd>Current position in file</dd>
</dl> 
<dl> 
<dt><b>Seek</b></dt> 
<dd>Seek to specified position in file. When buffered, this doesn't quite behave like <b>seek()</b> since it returns success even if you seek outside the limits of the file.  <pre>    $success = $raf-&gt;Seek($pos, 0);
    </pre> </dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object. <p>1) Position.</p> <p>2) Whence (0=from start, 1=from cur pos, 2=from end).</p> </dd> 
<dt>Returns:</dt> 
<dd>1 on success, 0 otherwise</dd>
</dl> 
<dl> 
<dt><b>Read</b></dt> 
<dd>Read data from the file.  <pre>    $num = $raf-&gt;Read($buff, 1024);
    </pre> </dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object. <p>1) Buffer.</p> <p>2) Number of bytes to read.</p> </dd> 
<dt>Returns:</dt> 
<dd>Number of bytes actually read.</dd>
</dl> 
<dl> 
<dt><b>ReadLine</b></dt> 
<dd>Read a line from file (end of line is $/).</dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object. <p>1) Buffer.</p> </dd> 
<dt>Returns:</dt> 
<dd>Number of bytes read.</dd>
</dl> 
<dl> 
<dt><b>Slurp</b></dt> 
<dd>Read whole file into buffer, without changing read pointer.</dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object.</dd> 
<dt>Returns:</dt> 
<dd>Nothing.</dd>
</dl> 
<dl> 
<dt><b>BinMode</b></dt> 
<dd>Set binary mode for file.</dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object.</dd> 
<dt>Returns:</dt> 
<dd>Nothing.</dd>
</dl> 
<dl> 
<dt><b>Close</b></dt> 
<dd>Close the file and free the buffer.</dd>
</dl> <dl> 
<dt>Inputs:</dt> 
<dd>0) Reference to RandomAccess object.</dd> 
<dt>Returns:</dt> 
<dd>Nothing.</dd>
</dl>  <h2>OPTIONS</h2>
<dl> 
<dt><b>NoBuffer</b></dt> 
<dd>Avoid buffering sequential files.  <pre>    $raf-&gt;{NoBuffer} = 1;
    </pre> <p>When this option is set, old data is purged from the internal buffer before a read operation on a sequential file. In this mode, memory requirements may be significantly reduced when reading sequential files, but seeking backward is limited to within the size of the internal buffer (which will be at least as large as the last returned data block), and seeking relative to the end of file is not allowed.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
