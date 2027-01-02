---
title: "MongoDB::GridFSBucket::DownloadStream(3)"
name: "mongodb-gridfsbucket-downloadstream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-gridfsbucket-downloadstream/"
description: "MongoDB::GridFSBucket::DownloadStream – File handle abstraction for downloading"
---

<p>MongoDB::GridFSBucket::DownloadStream – File handle abstraction for downloading</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    # OO API
    $stream = $bucket-&gt;open_download_stream($file_id)
    while ( my $line = $stream-&gt;readline ) {
        ...
    }
    # Tied-handle API
    $fh = $stream-&gt;fh;
    while ( my $line = &lt;$fh&gt; ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a file abstraction for downloading. You can stream data from an object of this class using method calls or a tied-handle interface.</p> <h2>ATTRIBUTES</h2> <h3>file_doc</h3>
<p>The file document for the file to be downloaded.</p>
<p>Valid file documents typically include the following fields:</p>
<ul> <li>_id – a unique ID for this document, typically a BSON::OID object. Legacy GridFS files may store this value as a different type.</li> <li>length – the length of this stored file, in bytes</li> <li>chunkSize – the size, in bytes, of each full data chunk of this file.</li> <li>uploadDate – the date and time this file was added to GridFS, stored as a BSON datetime value and inflated per the bucket's bson_codec attribute.</li> <li>filename – the name of this stored file; this does not need to be unique</li> <li>metadata – any additional application-specific data</li> <li>md5 – DEPRECATED</li> <li>contentType – DEPRECATED</li> <li>aliases – DEPRECATED</li>
</ul> <h2>METHODS</h2> <h3>fh</h3>
<pre>    my $fh = $downloadstream-&gt;fh;
    while ( &lt;$fh&gt; ) {
        say($_);
    }
</pre>
<p>Returns a new Perl file handle tied to this instance of DownloadStream that can be operated on with the built-in functions &quot;read&quot;, &quot;readline&quot;, &quot;getc&quot;, &quot;eof&quot;, &quot;fileno&quot; and &quot;close&quot;.</p>
<p><b>Important notes</b>:</p>
<p>Allowing one of these tied filehandles to fall out of scope will NOT cause close to be called. This is due to the way tied file handles are implemented in Perl. For close to be called implicitly, all tied filehandles and the original object must go out of scope.</p>
<p>Each file handle retrieved this way is tied back to the same object, so calling close on multiple tied file handles and/or the original object will have the same effect as calling close on the original object multiple times.</p> <h3>close</h3>
<pre>    $stream-&gt;close
</pre>
<p>Works like the builtin &quot;close&quot;.</p>
<p><b>Important notes:</b></p>
<ul> <li>Calling close will also cause any tied file handles created for the stream to also close.</li> <li>&quot;close&quot; will be automatically called when a stream object is destroyed.</li> <li>Calling &quot;close&quot; repeatedly will warn.</li>
</ul> <h3>eof</h3>
<pre>    if ( $stream-&gt;eof() ) { ... }
</pre>
<p>Works like the builtin &quot;eof&quot;.</p> <h3>fileno</h3>
<pre>    if ( $stream-&gt;fileno() ) { ... }
</pre>
<p>Works like the builtin &quot;fileno&quot;, but it returns -1 if the stream is open and undef if closed.</p> <h3>getc</h3>
<pre>    $char = $stream-&gt;getc();
</pre>
<p>Works like the builtin &quot;getc&quot;.</p> <h3>read</h3>
<pre>    $data = $stream-&gt;read($buf, $length, $offset)
</pre>
<p>Works like the builtin &quot;read&quot;.</p> <h3>readline</h3>
<pre>    $line  = $stream-&gt;readline();
    @lines = $stream-&gt;readline();
</pre>
<p>Works like the builtin &quot;readline&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
