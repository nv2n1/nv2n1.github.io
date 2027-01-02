---
title: "File::KDBX::Key::File(3)"
name: "file-kdbx-key-file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-key-file/"
description: "File::KDBX::Key::File – A file key"
---

<p>File::KDBX::Key::File – A file key</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Constants qw(:key_file);
    use File::KDBX::Key::File;
    ### Create a key file:
    my $key = File::KDBX::Key::File-&gt;new(
        filepath    =&gt; 'path/to/file.keyx',
        type        =&gt; KEY_FILE_TYPE_XML,   # optional
        version     =&gt; 2,                   # optional
        raw_key     =&gt; $raw_key,            # optional - leave undefined to generate a random key
    );
    $key-&gt;save;
    ### Use a key file:
    my $key2 = File::KDBX::Key::File-&gt;new('path/to/file.keyx');
    # OR
    my $key2 = File::KDBX::Key::File-&gt;new(\$secret);
    # OR
    my $key2 = File::KDBX::Key::File-&gt;new($fh); # or *IO</code></pre><h2>DESCRIPTION</h2>
<p>A file key (or &quot;key file&quot;) is the type of key where the secret is a file. The secret is either the file contents or is generated based on the file contents. In order to lock and unlock a KDBX database with a key file, the same file must be presented. The database cannot be opened without the file.</p>
<p>Inherets methods and attributes from File::KDBX::Key.</p>
<p>There are multiple types of key files supported. See &quot;type&quot;. This module can read and write key files.</p> <h2>ATTRIBUTES</h2> <h3>type</h3>
<pre>    $type = $key-&gt;type;
</pre>
<p>Get the type of key file. Can be one of from &quot;:key_file&quot; in File::KDBX::Constants:</p>
<ul> <li>&quot;KEY_FILE_TYPE_BINARY&quot;</li> <li>&quot;KEY_FILE_TYPE_HEX&quot;</li> <li>&quot;KEY_FILE_TYPE_XML&quot;</li> <li>&quot;KEY_FILE_TYPE_HASHED&quot;</li>
</ul> <h3>version</h3>
<pre>    $version = $key-&gt;version;
</pre>
<p>Get the file version. Only applies to XML key files.</p> <h3>filepath</h3>
<pre>    $filepath = $key-&gt;filepath;
</pre>
<p>Get the filepath to the key file, if known.</p> <h2>METHODS</h2> <h3>load</h3>
<pre>    $key = $key-&gt;load($filepath);
    $key = $key-&gt;load(\$string);
    $key = $key-&gt;load($fh);
    $key = $key-&gt;load(*IO);
</pre>
<p>Load a key file.</p> <h3>reload</h3>
<pre>    $key-&gt;reload;
</pre>
<p>Re-read the key file, if possible, and update the raw key if the key changed.</p> <h3>save</h3>
<pre>    $key-&gt;save;
    $key-&gt;save(%options);
</pre>
<p>Write a key file. Available options:</p>
<ul> <li>&quot;type&quot; - Type of key file (default: value of &quot;type&quot;, or &quot;KEY_FILE_TYPE_XML&quot;)</li> <li>&quot;verson&quot; - Version of key file (default: value of &quot;version&quot;, or 2)</li> <li>&quot;filepath&quot; - Where to save the file (default: value of &quot;filepath&quot;)</li> <li>&quot;fh&quot; - IO handle to write to (overrides &quot;filepath&quot;, one of which must be defined)</li> <li>&quot;raw_key&quot; - Raw key (default: value of &quot;raw_key&quot;)</li> <li>&quot;atomic&quot; - Write to the filepath atomically (default: true)</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
