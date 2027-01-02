---
title: "Paranoid::IO::FileMultiplexer::Block::FileHeader(3)"
name: "paranoid-io-filemultiplexer-block-fileheader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-filemultiplexer-block-fileheader/"
description: "Paranoid::IO::FileMultiplexer::Block::FileHeader – File Header Block"
---

<p>Paranoid::IO::FileMultiplexer::Block::FileHeader – File Header Block</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/FileMultiplexer/Block/FileHeader.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Paranoid::IO::FileMultiplexer::Block::FileHeader-&gt;new(
            $filename, $bsize);
    $count   = $obj-&gt;blocks;
    $version = $obj-&gt;version;
    %streams = $obj-&gt;streams;
    $max     = $obj-&gt;maxStreams;
    %model   = $obj-&gt;model;
    $rv = $obj-&gt;writeSig;
    $rv = $obj-&gt;readSig;
    $rv = $obj-&gt;writeBlocks;
    $count = $obj-&gt;readBlocks;
    $rv = $obj-&gt;incrBlocks;
    $rv = $obj-&gt;validateBlocks;
    $rv = $obj-&gt;writeStreams;
    $rv = $obj-&gt;readStreams;
    $rv = $obj-&gt;addStream($sname, $bn);</code></pre><h2>DESCRIPTION</h2>
<p>This class is not meant to be used directly, but as part of the Paranoid::IO::FileMultiplexer functionality. This provides functionality necessary for manipulation of the file header block.</p>
<p>This module does presume that whatever file it is being used on has already been opened in the appropriate mode, and that the Paranoid::IO flock stack has been enabled. For the purposes of Paranoid::IO::FileMultiplexer, this is done in that class.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $obj =
        Paranoid::IO::FileMultiplexer::Block::FileHeader-&gt;new($file, $blockSize);
</pre>
<p>This creates a new instance of a file header block object. It requires the filename in order to retrieve the cached file handle from Paranoid::IO, and the size of the block. This always writes to the first block of the file.</p>
<p><b>NOTE:</b> creating an object does not automatically create the file and/or write a signature. That must be done using the methods below.</p> <h3>blocks</h3>
<pre>    $count = $obj-&gt;blocks;
</pre>
<p>This method returns the value of the blocks field in the file header. This is the total number of blocks allocated in the file to date. Note that this is only the cached value stored in the object. Other methods are provided for writing and reading the value from the file.</p> <h3>version</h3>
<pre>    $ver = $obj-&gt;version;
</pre>
<p>This method returns the file format version as a string.</p> <h3>streams</h3>
<pre>    %streams = $obj-&gt;streams;
</pre>
<p>This method returns a hash of streams allocated in the file, in the format of <i>stream name</i> =&gt; <i>block number</i>.</p> <h3>maxStreams</h3>
<pre>    $max = $obj-&gt;maxStreams;
</pre>
<p>This method returns the maximum number of streams supported by this file header.</p> <h3>model</h3>
<pre>    $stats = $obj-&gt;model;
</pre>
<p>This method returns a hash with some basic statistical information on the file, in both raw and human-friendly values. The information provided is as follows:</p>

<pre>    Key             Description
    ---------------------------------------------------------------
    intSize         Size of Perl's native integers in bits
    curFileSize     Current file size in bytes
    curFSHuman      Current file size expressed w/unit suffixes
    curStreams      Current number of streams allocated
    maxFileSize     Maximum file size supported with Perl
    maxFSHuman      Maximum file size expressed w/unit suffixes
    maxStreams      Maximum number of streams that can be allocated
    maxStreamSize   Maximum stream size
    maxSSHuman      Maximum stream size expressed w/unit suffixes
</pre> <h3>writeSig</h3>
<pre>    $rv = $obj-&gt;writeSig;
</pre>
<p>This method writes the file header signature to disk, returning a boolean value denoting its success. Note that the signature contains the file format, version, block size, and number of allocated blocks, but not the list of allocated streams.</p> <h3>readSig</h3>
<pre>    $rv = $obj-&gt;readSig;
</pre>
<p>This method reads the file header signature from disk and performs basic validation that the information in it is acceptable. It validates that the file size matches the block size * block count, that the block size is an acceptable value, and the file format and version are supported.</p>
<p>If the method call was successful it will update the cached values in the object. Note that this is only the signature values, not the stream index records.</p> <h3>writeBlocks</h3>
<pre>    $rv = $obj-&gt;writeBlocks($count);
</pre>
<p>This method writes the passed block count value to disk, and returns a boolean value denoting success.</p> <h3>readBlocks</h3>
<pre>    $count = $obj-&gt;readBlocks;
</pre>
<p>This method reads the block count field from disk and returns it. If there are any errors reading or extracting the value, it will return undef.</p> <h3>incrBlocks</h3>
<pre>    $rv = $obj-&gt;incrBlocks;
</pre>
<p>This method calls writeBlocks with a value of one greater that what's currently cached.</p> <h3>validateBlocks</h3>
<pre>    $rv = $obj-&gt;validateBlocks;
</pre>
<p>This method compares the cached block count value to what's actually written in the file. This is useful for determining whether an external process has potentially modified the file.</p> <h3>writeStreams</h3>
<pre>    $rv = $obj-&gt;writeStreams;
</pre>
<p>This method writes the stream index records to the header block, and returns a boolean denoting success.</p> <h3>readStreams</h3>
<pre>    $rv = $obj-&gt;readStreams;
</pre>
<p>This method reads the stream index records from the file, and returns a boolean value denoting success. If the read is successful, this will update the cached streams information in the object.</p> <h3>addStream</h3>
<pre>    $rv = $obj-&gt;addStream($sname, $bn);
</pre>
<p>This method does some basic validation of the requested stream, and if it passes, updates the stream indices on the disk.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Data</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block::BATHeader</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::FileMultiplexer::Block::StreamHeader</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2021, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2021, Paranoid Inc. (www.paranoid.com)</p>
