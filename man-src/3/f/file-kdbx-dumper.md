---
title: "File::KDBX::Dumper(3)"
name: "file-kdbx-dumper"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-dumper/"
description: "File::KDBX::Dumper – Write KDBX files"
---

<p>File::KDBX::Dumper – Write KDBX files</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>ATTRIBUTES</h2> <h3>kdbx</h3>
<pre>    $kdbx = $dumper-&gt;kdbx;
    $dumper-&gt;kdbx($kdbx);
</pre>
<p>Get or set the File::KDBX instance with the data to be dumped.</p> <h3>format</h3>
<p>Get the file format used for writing the database. Normally the format is auto-detected from the database, which is the safest choice. Possible formats:</p>
<ul> <li>&quot;V3&quot;</li> <li>&quot;V4&quot;</li> <li>&quot;KDB&quot;</li> <li>&quot;XML&quot; (only used if explicitly set)</li> <li>&quot;Raw&quot; (only used if explicitly set)</li>
</ul>
<p><b>WARNING:</b> There is a potential for data loss if you explicitly use a format that doesn't support the features used by the KDBX database being written.</p>
<p>The most common reason to explicitly specify the file format is to save a database as an unencrypted XML file:</p>

<pre>    $kdbx-&gt;dump_file('database.xml', format =&gt; 'XML');
</pre> <h3>inner_format</h3>
<p>Get the format of the data inside the KDBX envelope. This only applies to &quot;V3&quot; and &quot;V4&quot; formats. Possible formats:</p>
<ul> <li>&quot;XML&quot; - Write the database groups and entries as XML (default)</li> <li>&quot;Raw&quot; - Write &quot;raw&quot; in File::KDBX instead of the actual database contents</li>
</ul> <h3>allow_upgrade</h3>
<pre>    $bool = $dumper-&gt;allow_upgrade;
</pre>
<p>Whether or not to allow implicitly upgrading a database to a newer version. When enabled, in order to avoid potential data loss, the database can be upgraded as-needed in cases where the database file format version is too low to support new features being used.</p>
<p>The default is to allow upgrading.</p> <h3>randomize_seeds</h3>
<pre>    $bool = $dumper-&gt;randomize_seeds;
</pre>
<p>Whether or not to randomize seeds in a database before writing. The default is to randomize seeds, and there's not often a good reason not to do so. If disabled, the seeds associated with the KDBX database will be used as they are.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $dumper = File::KDBX::Dumper-&gt;new(%attributes);
</pre>
<p>Construct a new File::KDBX::Dumper.</p> <h3>init</h3>
<pre>    $dumper = $dumper-&gt;init(%attributes);
</pre>
<p>Initialize a File::KDBX::Dumper with a new set of attributes.</p>
<p>This is called by &quot;new&quot;.</p> <h3>reset</h3>
<pre>    $dumper = $dumper-&gt;reset;
</pre>
<p>Set a File::KDBX::Dumper to a blank state, ready to dump another KDBX file.</p> <h3>dump</h3>
<pre>    $dumper-&gt;dump(\$string, %options);
    $dumper-&gt;dump(\$string, $key, %options);
    $dumper-&gt;dump(*IO, %options);
    $dumper-&gt;dump(*IO, $key, %options);
    $dumper-&gt;dump($filepath, %options);
    $dumper-&gt;dump($filepath, $key, %options);
</pre>
<p>Dump a KDBX file.</p>
<p>The $key is either a File::KDBX::Key or a primitive castable to a Key object. Available options:</p>
<ul> <li>&quot;kdbx&quot; - Database to dump (default: value of &quot;kdbx&quot;)</li> <li>&quot;key&quot; - Alternative way to specify $key (default: value of &quot;File::KDBX/key&quot;)</li>
</ul>
<p>Other options are supported depending on the first argument. See &quot;dump_string&quot;, &quot;dump_file&quot; and &quot;dump_handle&quot;.</p> <h3>dump_string</h3>
<pre>    $dumper-&gt;dump_string(\$string, %options);
    $dumper-&gt;dump_string(\$string, $key, %options);
    \$string = $dumper-&gt;dump_string(%options);
    \$string = $dumper-&gt;dump_string($key, %options);
</pre>
<p>Dump a KDBX file to a string / memory buffer. Available options:</p>
<ul> <li>&quot;kdbx&quot; - Database to dump (default: value of &quot;kdbx&quot;)</li> <li>&quot;key&quot; - Alternative way to specify $key (default: value of &quot;File::KDBX/key&quot;)</li>
</ul> <h3>dump_file</h3>
<pre>    $dumper-&gt;dump_file($filepath, %options);
    $dumper-&gt;dump_file($filepath, $key, %options);
</pre>
<p>Dump a KDBX file to a filesystem. Available options:</p>
<ul> <li>&quot;kdbx&quot; - Database to dump (default: value of &quot;kdbx&quot;)</li> <li>&quot;key&quot; - Alternative way to specify $key (default: value of &quot;File::KDBX/key&quot;)</li> <li>&quot;mode&quot; - File mode / permissions (see &quot;chmod LIST&quot; in perlfunc</li> <li>&quot;uid&quot; - User ID (see &quot;chown LIST&quot; in perlfunc)</li> <li>&quot;gid&quot; - Group ID (see &quot;chown LIST&quot; in perlfunc)</li> <li>&quot;atomic&quot; - Write to the filepath atomically (default: true)</li>
</ul> <h3>dump_handle</h3>
<pre>    $dumper-&gt;dump_handle($fh, %options);
    $dumper-&gt;dump_handle(*IO, $key, %options);
    $dumper-&gt;dump_handle($fh, %options);
    $dumper-&gt;dump_handle(*IO, $key, %options);
</pre>
<p>Dump a KDBX file to an output stream / file handle. Available options:</p>
<ul> <li>&quot;kdbx&quot; - Database to dump (default: value of &quot;kdbx&quot;)</li> <li>&quot;key&quot; - Alternative way to specify $key (default: value of &quot;File::KDBX/key&quot;)</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
