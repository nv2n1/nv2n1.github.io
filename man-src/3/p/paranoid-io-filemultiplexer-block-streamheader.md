---
title: "Paranoid::IO::FileMultiplexer::Block::StreamHeader(3)"
name: "paranoid-io-filemultiplexer-block-streamheader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-filemultiplexer-block-streamheader/"
description: "Paranoid::IO::FileMultiplexer::Block::StreamHeader – Stream Header Block"
---

<p>Paranoid::IO::FileMultiplexer::Block::StreamHeader – Stream Header Block</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/FileMultiplexer/Block/StreamHeader.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Paranoid::IO::FileMultiplexer::Block::StreamHeader-&gt;new($file,
            $blockNo, $blockSize, $strmName);
    $name   = $obj-&gt;streamName;
    $max    = $obj-&gt;maxBATs;
    $eos    = $obj-&gt;eos;
    @bats   = $obj-&gt;bats;
    $rv     = $obj-&gt;full;
    $rv     = $obj-&gt;writeSig;
    $rv     = $obj-&gt;readSig;
    $rv     = $obj-&gt;writeEOS($pos);
    $pos    = $obj-&gt;readEOS;
    $rv     = $obj-&gt;validateBlocks;
    $rv     = $obj-&gt;writeBATs;
    $rv     = $obj-&gt;readBATs;
    $rv     = $obj-&gt;addBAT($bn);</code></pre><h2>DESCRIPTION</h2>
<p>This class is not meant to be used directly, but as part of the Paranoid::IO::FileMultiplexer functionality. This provides functionality necessary for manipulation of the stream header block.</p>
<p>This module does presume that whatever file it is being used on has already been opened in the appropriate mode, and that the Paranoid::IO flock stack has been enabled. For the purposes of Paranoid::IO::FileMultiplexer, this is done in that class.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $obj = Paranoid::IO::FileMultiplexer::Block::StreamHeader-&gt;new($file,
            $blockNo, $blockSize, $strmName);
</pre>
<p>This creates a new instance of a stream header block object. It requires the filename in order to retrieve the cached file handle from Paranoid::IO, the block number of the block, the size of the block, and the name of the stream.</p>
<p><b>NOTE:</b> creating an object does not automatically create the file and/or write a signature. That must be done using the methods below.</p> <h3>streamName</h3>
<pre>    $name = $obj-&gt;streamName;
</pre>
<p>This method returns the stream name.</p> <h3>maxBATs</h3>
<pre>    $max = $obj-&gt;maxBATs;
</pre>
<p>This method returns the maximum number of BATs supported by the stream.</p> <h3>eos</h3>
<pre>    $eos = $obj-&gt;eos;
</pre>
<p>This method returns the current EOS of the stream. Note that this is just the last cached value, which may be out of sync with the contents of the file.</p> <h3>bats</h3>
<pre>    %bats = $obj-&gt;bats;
</pre>
<p>This method returns an array of BAT block numbers allocated to the stream.</p> <h3>full</h3>
<pre>    $rv     = $obj-&gt;full;
</pre>
<p>This method returns a boolean value denoting whether this streams's array of BAT blocks is at maximum capacity or not.</p> <h3>writeSig</h3>
<pre>    $rv = $obj-&gt;writeSig;
</pre>
<p>This method writes the stream header signature to disk, returning a boolean value denoting its success. Note that the signature contains the file format, stream name, and current EOS position. This does not include the allocated BAT block numbers.</p> <h3>readSig</h3>
<pre>    $rv = $obj-&gt;readSig;
</pre>
<p>This method reads the stream header signature from disk and performs basic validation that the information in it is acceptable. It validates that the stream name matches what is expected and the block format is correct.</p>
<p>If the method call was successful it will update the cached values in the object. Note that this is only the signature values, not the BAT block numbers.</p> <h3>writeEOS</h3>
<pre>    $rv = $obj-&gt;writeEOS($pos);
</pre>
<p>This method writes the passed stream EOS position to disk, and returns a boolean value denoting success.</p> <h3>readEOS</h3>
<pre>    $pos = $obj-&gt;readEOS;
</pre>
<p>This method reads the stream EOS postiong from disk and returns it. If there are any errors reading or extracting the value, it will return undef.</p> <h3>validateEOS</h3>
<pre>    $rv = $obj-&gt;validateEOS;
</pre>
<p>This method compares the cached EOS position to what's actually written in the file. This is useful for determining whether an external process has potentially modified the file.</p> <h3>writeBATs</h3>
<pre>    $rv = $obj-&gt;writeBATs;
</pre>
<p>This method writes the BAT block numbers to the header block, and returns a boolean denoting success.</p> <h3>readBATs</h3>
<pre>    $rv = $obj-&gt;readBATs;
</pre>
<p>This method reads the BAT block numbers from the file, and returns a boolean value denoting success. If the read is successful, this will update the cached BATs in the object.</p> <h3>addBAT</h3>
<pre>    $rv = $obj-&gt;addBAT($bn);
</pre>
<p>This method does some basic validation of the requested BAT, and if it passes, updates the BAT block number list on the disk.</p> <h2>DEPENDENCIES</h2>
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
