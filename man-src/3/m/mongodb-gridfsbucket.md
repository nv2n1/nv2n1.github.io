---
title: "MongoDB::GridFSBucket(3)"
name: "mongodb-gridfsbucket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-gridfsbucket/"
description: "MongoDB::GridFSBucket – A file storage abstraction"
---

<p>MongoDB::GridFSBucket – A file storage abstraction</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    $bucket = $database-&gt;gfs;
    # upload a file
    $stream  = $bucket-&gt;open_upload_stream("foo.txt");
    $stream-&gt;print( $data );
    $stream-&gt;close;
    # find and download a file
    $result  = $bucket-&gt;find({filename =&gt; "foo.txt"});
    $file_id = $result-&gt;next-&gt;{_id};
    $stream  = $bucket-&gt;open_download_stream($file_id)
    $data    = do { local $/; $stream-&gt;readline() };</code></pre><h2>DESCRIPTION</h2>
<p>This class models a GridFS file store in a MongoDB database and provides an API for interacting with it.</p>
<p>Generally, you never construct one of these directly with &quot;new&quot;. Instead, you call &quot;gfs&quot; (short for &quot;get_gridfsbucket&quot;) on a MongoDB::Database object.</p> <h2>USAGE</h2> <h3>Data model</h3>
<p>A GridFS file is represented in MongoDB as a &quot;file document&quot; with information like the file's name, length, and any user-supplied metadata. The actual contents are stored as a number of &quot;chunks&quot; of binary data. (Think of the file document as a directory entry and the chunks like blocks on disk.)</p>
<p>Valid file documents typically include the following fields:</p>
<ul> <li>_id – a unique ID for this document, typically a BSON ObjectId.</li> <li>length – the length of this stored file, in bytes</li> <li>chunkSize – the size, in bytes, of each full data chunk of this file. This value is configurable per file.</li> <li>uploadDate – the date and time this file was added to GridFS, stored as a BSON datetime value.</li> <li>filename – the name of this stored file; the combination of filename and uploadDate (millisecond resolution) must be unique</li> <li>metadata – any additional application data the user wishes to store (optional)</li> <li>md5 – DEPRECATED a hash of the contents of the stored file (store this in &quot;metadata&quot; if you need it) (optional)</li> <li>contentType – DEPRECATED (store this in &quot;metadata&quot; if you need it) (optional)</li> <li>aliases – DEPRECATED (store this in &quot;metadata&quot; if you need it) (optional)</li>
</ul>
<p>The &quot;find&quot; method searches file documents using these fields. Given the &quot;_id&quot; from a document, a file can be downloaded using the download methods.</p> <h3>API Overview</h3>
<p>In addition to general methods like &quot;find&quot;, &quot;delete&quot; and &quot;drop&quot;, there are two ways to go about uploading and downloading:</p>
<ul> <li>filehandle-like: you get an object that you can read/write from similar to a filehandle. You can even get a tied filehandle that you can hand off to other code that requires an actual Perl handle.</li> <li>streaming: you provide a file handle to read from (upload) or print to (download) and data is streamed to (upload) or from (download) GridFS until EOF.</li>
</ul> <h3>Error handling</h3>
<p>Unless otherwise explicitly documented, all methods throw exceptions if an error occurs. The error types are documented in MongoDB::Error.</p> <h2>ATTRIBUTES</h2> <h3>database</h3>
<p>The MongoDB::Database containing the GridFS bucket collections.</p> <h3>bucket_name</h3>
<p>The name of the GridFS bucket. Defaults to 'fs'. The underlying collections that are used to implement a GridFS bucket get this string as a prefix (e.g &quot;fs.chunks&quot;).</p> <h3>chunk_size_bytes</h3>
<p>The number of bytes per chunk. Defaults to 261120 (255kb).</p> <h3>write_concern</h3>
<p>A MongoDB::WriteConcern object. It may be initialized with a hash reference that will be coerced into a new MongoDB::WriteConcern object. By default it will be inherited from a MongoDB::Database object.</p> <h3>read_concern</h3>
<p>A MongoDB::ReadConcern object. May be initialized with a hash reference or a string that will be coerced into the level of read concern.</p>
<p>By default it will be inherited from a MongoDB::Database object.</p> <h3>read_preference</h3>
<p>A MongoDB::ReadPreference object. It may be initialized with a string corresponding to one of the valid read preference modes or a hash reference that will be coerced into a new MongoDB::ReadPreference object. By default it will be inherited from a MongoDB::Database object.</p>
<p><b>Note:</b> Because many GridFS operations require multiple independent reads from separate collections, use with secondaries is <b>strongly discouraged</b> because reads could go to different secondaries, resulting in inconsistent data if all file and chunk documents have not replicated to all secondaries.</p> <h3>bson_codec</h3>
<p>An object that provides the &quot;encode_one&quot; and &quot;decode_one&quot; methods, such as from BSON. It may be initialized with a hash reference that will be coerced into a new BSON object. By default it will be inherited from a MongoDB::Database object.</p> <h3>max_time_ms</h3>
<p>Specifies the maximum amount of time in milliseconds that the server should use for working on a query. By default it will be inherited from a MongoDB::Database object.</p>
<p><b>Note</b>: this will only be used for server versions 2.6 or greater, as that was when the $maxTimeMS meta-operator was introduced.</p> <h3>disable_md5</h3>
<p>When true, files will not include the deprecated &quot;md5&quot; field in the file document. Defaults to false.</p> <h2>METHODS</h2> <h3>find</h3>
<pre>    $result = $bucket-&gt;find($filter);
    $result = $bucket-&gt;find($filter, $options);
    $file_doc = $result-&gt;next;
</pre>
<p>Executes a query on the file documents collection with a filter expression and returns a MongoDB::QueryResult object. It takes an optional hashref of options identical to &quot;find&quot; in MongoDB::Collection.</p> <h3>find_one</h3>
<pre>    $file_doc = $bucket-&gt;find_one($filter, $projection);
    $file_doc = $bucket-&gt;find_one($filter, $projection, $options);
</pre>
<p>Executes a query on the file documents collection with a filter expression and returns the first document found, or &quot;undef&quot; if no document is found.</p>
<p>See &quot;find_one&quot; in MongoDB::Collection for details about the $projection and optional $options fields.</p> <h3>find_id</h3>
<pre>    $file_doc = $bucket-&gt;find_id( $id );
    $file_doc = $bucket-&gt;find_id( $id, $projection );
    $file_doc = $bucket-&gt;find_id( $id, $projection, $options );
</pre>
<p>Executes a query with a filter expression of &quot;{ _id =&gt; $id }&quot; and returns a single document or &quot;undef&quot; if no document is found.</p>
<p>See &quot;find_one&quot; in MongoDB::Collection for details about the $projection and optional $options fields.</p> <h3>open_download_stream</h3>
<pre>    $stream = $bucket-&gt;open_download_stream($id);
    $line = $stream-&gt;readline;
</pre>
<p>Returns a new MongoDB::GridFSBucket::DownloadStream that can be used to download the file with the file document &quot;_id&quot; matching $id. This throws a MongoDB::GridFSError if no such file exists.</p> <h3>open_upload_stream</h3>
<pre>    $stream = $bucket-&gt;open_upload_stream($filename);
    $stream = $bucket-&gt;open_upload_stream($filename, $options);
    $stream-&gt;print('data');
    $stream-&gt;close;
    $file_id = $stream-&gt;id
</pre>
<p>Returns a new MongoDB::GridFSBucket::UploadStream that can be used to upload a new file to a GridFS bucket.</p>
<p>This method requires a filename to store in the &quot;filename&quot; field of the file document. <b>Note</b>: the filename is an arbitrary string; the method does not read from this filename locally.</p>
<p>You can provide an optional hash reference of options that are passed to the MongoDB::GridFSBucket::UploadStream constructor:</p>
<ul> <li>&quot;chunk_size_bytes&quot; – the number of bytes per chunk. Defaults to the &quot;chunk_size_bytes&quot; of the bucket object.</li> <li>&quot;metadata&quot; – a hash reference for storing arbitrary metadata about the file.</li>
</ul> <h3>open_upload_stream_with_id</h3>
<pre>    $stream = $bucket-&gt;open_upload_stream_with_id($id, $filename);
    $stream = $bucket-&gt;open_upload_stream_with_id($id, $filename, $options);
    $stream-&gt;print('data');
    $stream-&gt;close;
</pre>
<p>Returns a new MongoDB::GridFSBucket::UploadStream that can be used to upload a new file to a GridFS bucket.</p>
<p>This method uses $id as the _id of the file being created, which must be unique.</p>
<p>This method requires a filename to store in the &quot;filename&quot; field of the file document. <b>Note</b>: the filename is an arbitrary string; the method does not read from this filename locally.</p>
<p>You can provide an optional hash reference of options, just like &quot;open_upload_stream&quot;.</p> <h3>download_to_stream</h3>
<pre>    $bucket-&gt;download_to_stream($id, $out_fh);
</pre>
<p>Downloads the file matching $id and writes it to the file handle $out_fh. This throws a MongoDB::GridFSError if no such file exists.</p> <h3>upload_from_stream</h3>
<pre>    $file_id = $bucket-&gt;upload_from_stream($filename, $in_fh);
    $file_id = $bucket-&gt;upload_from_stream($filename, $in_fh, $options);
</pre>
<p>Reads from a filehandle and uploads its contents to GridFS. It returns the &quot;_id&quot; field stored in the file document.</p>
<p>This method requires a filename to store in the &quot;filename&quot; field of the file document. <b>Note</b>: the filename is an arbitrary string; the method does not read from this filename locally.</p>
<p>You can provide an optional hash reference of options, just like &quot;open_upload_stream&quot;.</p> <h3>upload_from_stream_with_id</h3>
<pre>    $bucket-&gt;upload_from_stream_with_id($id, $filename, $in_fh);
    $bucket-&gt;upload_from_stream_with_id($id, $filename, $in_fh, $options);
</pre>
<p>Reads from a filehandle and uploads its contents to GridFS.</p>
<p>This method uses $id as the _id of the file being created, which must be unique.</p>
<p>This method requires a filename to store in the &quot;filename&quot; field of the file document. <b>Note</b>: the filename is an arbitrary string; the method does not read from this filename locally.</p>
<p>You can provide an optional hash reference of options, just like &quot;open_upload_stream&quot;.</p>
<p>Unlike &quot;open_upload_stream&quot;, this method returns nothing.</p> <h3>delete</h3>
<pre>    $bucket-&gt;delete($id);
</pre>
<p>Deletes the file matching $id from the bucket. This throws a MongoDB::GridFSError if no such file exists.</p> <h3>drop</h3>
<pre>    $bucket-&gt;drop;
</pre>
<p>Drops the underlying files documents and chunks collections for this bucket.</p> <h2>SEE ALSO</h2>
<p>Core documentation on GridFS: &lt;http://dochub.mongodb.org/core/gridfs&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
