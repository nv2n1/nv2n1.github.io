---
title: "MongoDB::GridFSBucket::UploadStream(3)"
name: "mongodb-gridfsbucket-uploadstream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-gridfsbucket-uploadstream/"
description: "MongoDB::GridFSBucket::UploadStream – File handle abstraction for uploading"
---

<p>MongoDB::GridFSBucket::UploadStream – File handle abstraction for uploading</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    # OO API
    $stream  = $bucket-&gt;open_upload_stream("foo.txt");
    $stream-&gt;print( $data );
    $stream-&gt;close;
    $id = $stream-&gt;id;
    # Tied handle API
    $fh = $stream-&gt;fh
    print {$fh} $data;
    close $fh;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a file abstraction for uploading. You can stream data to an object of this class via methods or via a tied-handle interface.</p>
<p>Writes are buffered and sent in chunk-size units. When &quot;close&quot; is called, all data will be flushed to the GridFS Bucket and the newly created file will be visible.</p> <h2>ATTRIBUTES</h2> <h3>chunk_size_bytes</h3>
<p>The number of bytes per chunk. Defaults to the &quot;chunk_size_bytes&quot; of the originating bucket object.</p>
<p>This will be stored in the &quot;chunkSize&quot; field of the file document on a successful upload.</p> <h3>filename</h3>
<p>The filename to store the file under. Note that filenames are NOT necessarily unique.</p>
<p>This will be stored in the &quot;filename&quot; field of the file document on a successful upload.</p> <h3>metadata</h3>
<p>An optional hashref for storing arbitrary metadata about the file.</p>
<p>If defined, this will be stored in the &quot;metadata&quot; field of the file document on a successful upload.</p> <h3>content_type (DEPRECATED)</h3>
<p>An optional MIME type. This field should only be used for backwards compatibility with older GridFS implementations. New applications should store the content type in the metadata hash if needed.</p>
<p>If defined, this will be stored in the &quot;contentType&quot; field of the file document on a successful upload.</p> <h3>aliases (DEPRECATED)</h3>
<p>An optional array of aliases. This field should only be used for backwards compatibility with older GridFS implementations. New applications should store aliases in the metadata hash if needed.</p>
<p>If defined, this will be stored in the &quot;aliases&quot; field of the file document on a successful upload.</p> <h2>METHODS</h2> <h3>id</h3>
<pre>    $id = $stream-&gt;id;
</pre>
<p>The id of the file created by the stream. It will be stored in the &quot;_id&quot; field of the file document on a successful upload. Some upload methods require specifying an id at upload time. Defaults to a newly-generated BSON::OID or BSON codec specific equivalent.</p> <h3>fh</h3>
<pre>    my $fh = $stream-&gt;fh;
    print $fh, 'test data...';
    close $fh
</pre>
<p>Returns a new file handle tied to this instance of UploadStream that can be operated on with the built-in functions &quot;print&quot;, &quot;printf&quot;, &quot;syswrite&quot;, &quot;fileno&quot; and &quot;close&quot;.</p>
<p><b>Important notes</b>:</p>
<p>Allowing one of these tied filehandles to fall out of scope will NOT cause close to be called. This is due to the way tied file handles are implemented in Perl. For close to be called implicitly, all tied filehandles and the original object must go out of scope.</p>
<p>Each file handle retrieved this way is tied back to the same object, so calling close on multiple tied file handles and/or the original object will have the same effect as calling close on the original object multiple times.</p> <h3>abort</h3>
<pre>    $stream-&gt;abort;
</pre>
<p>Aborts the upload by deleting any chunks already uploaded to the database and closing the stream.</p> <h3>close</h3>
<pre>    $file_doc = $stream-&gt;close;
</pre>
<p>Closes the stream and flushes any remaining data to the database. Once this is done a file document is created in the GridFS bucket, making the uploaded file visible in subsequent queries or downloads.</p>
<p>On success, the file document hash reference is returned as a convenience.</p>
<p><b>Important notes:</b></p>
<ul> <li>Calling close will also cause any tied file handles created for the stream to also close.</li> <li>&quot;close&quot; will be automatically called when a stream object is destroyed. When called this way, any errors thrown will not halt execution.</li> <li>Calling &quot;close&quot; repeatedly will warn.</li>
</ul> <h3>fileno</h3>
<pre>    if ( $stream-&gt;fileno ) { ... }
</pre>
<p>Works like the builtin &quot;fileno&quot;, but it returns -1 if the stream is open and undef if closed.</p> <h3>print</h3>
<pre>    $stream-&gt;print(@data);
</pre>
<p>Works like the builtin &quot;print&quot;.</p> <h3>printf</h3>
<pre>    $stream-&gt;printf($format, @data);
</pre>
<p>Works like the builtin &quot;printf&quot;.</p> <h3>syswrite</h3>
<pre>    $stream-&gt;syswrite($buffer);
    $stream-&gt;syswrite($buffer, $length);
    $stream-&gt;syswrite($buffer, $length, $offset);
</pre>
<p>Works like the builtin &quot;syswrite&quot;.</p> <h2>CAVEATS</h2> <h3>Character encodings</h3>
<p>All the writer methods (e.g. &quot;print&quot;, &quot;printf&quot;, etc.) send a binary representation of the string input provided (or generated in the case of &quot;printf&quot;). Unless you explicitly encode it to bytes, this will be the <b>internal</b> representation of the string in the Perl interpreter. If you have ASCII characters, it will already be bytes. If you have any characters above 0xff, it will be UTF-8 encoded codepoints. If you have characters between 0x80 and 0xff and not higher, you might have either bytes or UTF-8 internally.</p>
<p><b>You are strongly encouraged to do your own character encoding with</b> <b>the Encode module or equivalent and upload only bytes to GridFS</b>.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
