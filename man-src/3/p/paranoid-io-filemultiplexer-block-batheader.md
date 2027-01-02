---
title: "Paranoid::IO::FileMultiplexer::Block::BATHeader(3)"
name: "paranoid-io-filemultiplexer-block-batheader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-filemultiplexer-block-batheader/"
description: "Paranoid::IO::FileMultiplexer::Block::BATHeader – BAT Header Block"
---

<p>Paranoid::IO::FileMultiplexer::Block::BATHeader – BAT Header Block</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/FileMultiplexer/Block/BATHeader.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Paranoid::IO::FileMultiplexer::Block::BATHeader-&gt;new($file,
        $blockNo, $blockSize, $strmName, $sequenceNo);
    $max  = $obj-&gt;maxData;
    $seq  = $obj-&gt;sequence;
    @data = $obj-&gt;dataBlocks;
    $rv   = $obj-&gt;full;
    $rv = $obj-&gt;writeSig;
    $rv = $obj-&gt;readSig;
    $rv = $obj-&gt;writeData;
    $rv = $obj-&gt;readData;
    $rv = $obj-&gt;addData($bn);</code></pre><h2>DESCRIPTION</h2>
<p>This class is not meant to be used directly, but as part of the Paranoid::IO::FileMultiplexer functionality. This provides functionality necessary for manipulation of the stream header block.</p>
<p>This module does presume that whatever file it is being used on has already been opened in the appropriate mode, and that the Paranoid::IO flock stack has been enabled. For the purposes of Paranoid::IO::FileMultiplexer, this is done in that class.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $obj = Paranoid::IO::FileMultiplexer::Block::BATHeader-&gt;new($file,
        $blockNo, $blockSize, $strmName, $sequenceNo);
</pre>
<p>This creates a new instance of a BAT header block object. It requires the filename in order to retrieve the cached file handle from Paranoid::IO, the block number of the block, the size of the block, the name of the stream, and the block sequence number.</p>
<p><b>NOTE:</b> creating an object does not automatically create the file and/or write a signature. That must be done using the methods below.</p> <h3>maxData</h3>
<pre>    $max = $obj-&gt;maxData;
</pre>
<p>This method returns the maximum number of data blocks that can be tracked in a single BAT block.</p> <h3>sequence</h3>
<pre>    $seq = $obj-&gt;sequence;
</pre>
<p>This method returns the sequence number of the BAT. In essence, this is the ordinal index of the BAT in a stream's array of BATs.</p> <h3>dataBlocks</h3>
<pre>    @data = $obj-&gt;dataBlocks;
</pre>
<p>This method returns the list of data blocks being tracked by this BAT.</p> <h3>full</h3>
<pre>    $rv   = $obj-&gt;full;
</pre>
<p>This method returns a boolean value denoting whether this BAT's array of data blocks is at maximum capacity or not.</p> <h3>writeSig</h3>
<pre>    $rv = $obj-&gt;writeSig;
</pre>
<p>This method writes the BAT header signature to disk, returning a boolean value denoting its success. Note that the signature contains the file format, stream name, and the BAT sequence number. This does not include the allocated data block numbers.</p> <h3>readSig</h3>
<pre>    $rv = $obj-&gt;readSig;
</pre>
<p>This method reads the BAT header signature from disk and performs basic validation that the information in it is acceptable. It validates that the stream name and sequence number matches what is expected and the block format is correct.</p>
<p>If the method call was successful it will update the cached values in the object. Note that this is only the signature values, not the data block numbers.</p> <h3>writeData</h3>
<pre>    $rv = $obj-&gt;writeData;
</pre>
<p>This method writes the data block numbers to the header block, and returns a boolean denoting success.</p> <h3>readData</h3>
<pre>    $rv = $obj-&gt;readData;
</pre>
<p>This method reads the data block numbers from the file, and returns a boolean value denoting success. If the read is successful, this will update the cached data blocks in the object.</p> <h3>addData</h3>
<pre>    $rv = $obj-&gt;addData($bn);
</pre>
<p>This method does some basic validation of the requested BAT, and if it passes, updates the data block number list on the disk.</p> <h2>DEPENDENCIES</h2>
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
<dd>Paranoid::IOFileMultiplexer::Block</dd>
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
