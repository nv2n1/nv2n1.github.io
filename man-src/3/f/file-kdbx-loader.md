---
title: "File::KDBX::Loader(3)"
name: "file-kdbx-loader"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-loader/"
description: "File::KDBX::Loader – Load KDBX files"
---

<p>File::KDBX::Loader – Load KDBX files</p> <h2>VERSION</h2>
<p>version 0.906</p>  <h2>ATTRIBUTES</h2> <h3>kdbx</h3>
<pre>    $kdbx = $loader-&gt;kdbx;
    $loader-&gt;kdbx($kdbx);
</pre>
<p>Get or set the File::KDBX instance for storing the loaded data into.</p> <h3>format</h3>
<p>Get the file format used for reading the database. Normally the format is auto-detected from the data stream. This auto-detection works well, so there's not really a good reason to explicitly specify the format. Possible formats:</p>
<ul> <li>&quot;V3&quot;</li> <li>&quot;V4&quot;</li> <li>&quot;KDB&quot;</li> <li>&quot;XML&quot;</li> <li>&quot;Raw&quot;</li>
</ul> <h3>inner_format</h3>
<p>Get the format of the data inside the KDBX envelope. This only applies to &quot;V3&quot; and &quot;V4&quot; formats. Possible formats:</p>
<ul> <li>&quot;XML&quot; - Read the database groups and entries as XML (default)</li> <li>&quot;Raw&quot; - Read and store the result in &quot;raw&quot; in File::KDBX without parsing</li>
</ul> <h2>METHODS</h2> <h3>new</h3>
<pre>    $loader = File::KDBX::Loader-&gt;new(%attributes);
</pre>
<p>Construct a new File::KDBX::Loader.</p> <h3>init</h3>
<pre>    $loader = $loader-&gt;init(%attributes);
</pre>
<p>Initialize a File::KDBX::Loader with a new set of attributes.</p>
<p>This is called by &quot;new&quot;.</p> <h3>reset</h3>
<pre>    $loader = $loader-&gt;reset;
</pre>
<p>Set a File::KDBX::Loader to a blank state, ready to load another KDBX file.</p> <h3>load</h3>
<pre>    $kdbx = File::KDBX::Loader-&gt;load(\$string, %options);
    $kdbx = File::KDBX::Loader-&gt;load(\$string, $key);
    $kdbx = File::KDBX::Loader-&gt;load(*IO, %options);
    $kdbx = File::KDBX::Loader-&gt;load(*IO, $key);
    $kdbx = File::KDBX::Loader-&gt;load($filepath, %options);
    $kdbx = File::KDBX::Loader-&gt;load($filepath, $key);
</pre>
<p>Load a KDBX file. This works as an instance or a class method. The $key is either a File::KDBX::Key or a primitive castable to a Key object. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;key&quot; - Alternative way to specify $key</dd>
</dl> <h3>load_string</h3>
<pre>    $kdbx = File::KDBX::Loader-&gt;load_string($string, %options);
    $kdbx = File::KDBX::Loader-&gt;load_string($string, $key);
    $kdbx = File::KDBX::Loader-&gt;load_string(\$string, %options);
    $kdbx = File::KDBX::Loader-&gt;load_string(\$string, $key);
</pre>
<p>Load a KDBX file from a string / memory buffer. This works as an instance or class method. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;key&quot; - Alternative way to specify $key</dd>
</dl> <h3>load_file</h3>
<pre>    $kdbx = File::KDBX::Loader-&gt;load_file($filepath, %options);
    $kdbx = File::KDBX::Loader-&gt;load_file($filepath, $key);
</pre>
<p>Read a KDBX file from a filesystem. This works as an instance or class method. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;key&quot; - Alternative way to specify $key</dd>
</dl> <h3>load_handle</h3>
<pre>    $kdbx = File::KDBX::Loader-&gt;load_handle($fh, %options);
    $kdbx = File::KDBX::Loader-&gt;load_handle($fh, $key);
    $kdbx = File::KDBX::Loader-&gt;load_handle(*IO, %options);
    $kdbx = File::KDBX::Loader-&gt;load_handle(*IO, $key);
</pre>
<p>Read a KDBX file from an input stream / file handle. This works as an instance or class method. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;key&quot; - Alternative way to specify $key</dd>
</dl> <h3>read_magic_numbers</h3>
<pre>    $magic = File::KDBX::Loader-&gt;read_magic_numbers($fh);
    ($sig1, $sig2, $version, $magic) = File::KDBX::Loader-&gt;read_magic_numbers($fh);
    $magic = $loader-&gt;read_magic_numbers($fh);
    ($sig1, $sig2, $version, $magic) = $loader-&gt;read_magic_numbers($fh);
</pre>
<p>Read exactly 12 bytes from an IO handle and parse them into the three magic numbers that begin a KDBX file. This is a quick way to determine if a file is actually a KDBX file.</p>
<p>$sig1 should always be &quot;KDBX_SIG1&quot; if reading an actual KDB or KDBX file.</p>
<p>$sig2 should be &quot;KDBX_SIG2_1&quot; for KeePass 1 files and &quot;KDBX_SIG2_2&quot; for KeePass 2 files.</p>
<p>$version is the file version (e.g. 0x00040001).</p>
<p>$magic is the raw 12 bytes read from the IO handle.</p>
<p>If called on an instance, the &quot;sig1&quot;, &quot;sig2&quot; and &quot;version&quot; attributes will be set in the &quot;kdbx&quot; and the instance will be blessed into the correct loader subclass.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
