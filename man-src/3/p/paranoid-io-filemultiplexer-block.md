---
title: "Paranoid::IO::FileMultiplexer::Block(3)"
name: "paranoid-io-filemultiplexer-block"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-filemultiplexer-block/"
description: "Paranoid::IO::FileMultiplexer::Block – Block-level Allocator/Accessor"
---

<p>Paranoid::IO::FileMultiplexer::Block – Block-level Allocator/Accessor</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/FileMultiplexer/Block.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    $obj = Paranoid::IO::FileMultiplexer::Block-&gt;new(
            $filename, $bnum, $bsize);
    $rv  = $obj-&gt;allocate;
    $bn   = $obj-&gt;blockNum;
    $bs   = $obj-&gt;blockSize;
    $minp = $obj-&gt;minPos;
    $maxp = $obj-&gt;maxPos;
    $bytesWritten = $obj-&gt;bwrite($content);
    $bytesWritten = $obj-&gt;bwrite($content, $start );
    $bytesWritten = $obj-&gt;bwrite($content, $start, $length );
    $bytesWritten = $obj-&gt;bwrite($content, $start, $length, $offset );
    $bytesRead    = $obj-&gt;bread(\$content);
    $bytesRead    = $obj-&gt;bread(\$content, $start, $bytes);
    $bytesRead    = $obj-&gt;bread(\$content, undef, $bytes);
    $bytesRead    = $obj-&gt;bread(\$content, $start, $bytes);
    $rv = $obj-&gt;recalibrate;</code></pre><h2>DESCRIPTION</h2>
<p>This class is not meant to be used directly, but as part of the Paranoid::IO::FileMultiplexer functionality. It is primarily a base class from which other critical classes are derived.</p>
<p>This module does presume that whatever file it is being used on has already been opened in the appropriate mode, and that the Paranoid::IO flock stack has been enabled. For the purposes of Paranoid::IO::FileMultiplexer, this is done in that class.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>    $obj = Paranoid::IO::FileMultiplexer::Block-&gt;new(
            $filename, $bnum, $bsize);
</pre>
<p>This creates a new instance of a block object. It requires the filename in order to retrieve the cached file handle from Paranoid::IO, the number of the block (using zero-based indexing), and the size of the block. It will block size and the block number to calculate its actual position within the file.</p> <h3>blockNum</h3>
<pre>    $bn = $obj-&gt;blockNum;
</pre>
<p>This method returns the object's assigned block number.</p> <h3>blockSize</h3>
<pre>    $bs = $obj-&gt;blockSize;
</pre>
<p>This method returns the object's assigned block size.</p> <h3>minPos</h3>
<pre>    $minp = $obj-&gt;minPos;
</pre>
<p>This method returns the minimum file position for the block.</p> <h3>maxPos</h3>
<pre>    $maxp = $obj-&gt;maxPos;
</pre>
<p>This method returns the maximum file position for the block.</p> <h3>allocate</h3>
<pre>    $rv = $obj-&gt;allocate;
</pre>
<p>This method attempts to allocate the block on the file system, and returns a boolean indicating its success. This method will fail if you attempt to allocate a block that's already been allocated, or a block whose file position is beyond the current end of the file. In other words, blocks must be allocated in sequence.</p> <h3>recalibrate</h3>
<pre>    $rv = $obj-&gt;recalibrate;
</pre>
<p>This method recalculates minimum/maximum file position based on the currently set block size. This should always be called after any change to blockSize.</p> <h3>bwrite</h3>
<pre>    $bytesWritten = $obj-&gt;bwrite($content);
    $bytesWritten = $obj-&gt;bwrite($content, $start );
    $bytesWritten = $obj-&gt;bwrite($content, $start, $length );
    $bytesWritten = $obj-&gt;bwrite($content, $start, $length, $offset );
</pre>
<p>This method writes the passed content to the block, while making sure that the content does not overflow the block boundaries. If the <i>start</i> position of the write is omitted, it writes from the beginning of the block. If the <i>start</i> position is provided, note that this is the position relative to the block, not the file. That means you would specify values from a range of <b>o</b> to <b>(blockSize - 1)</b>.</p>
<p>This method is intentionally designed to allow you to pass more content than will fit inside of a block, and yet only write as much as will fit within the block. The calling code should use the return value to figure out what remains to be written in other blocks, as needed.</p> <h3>bread</h3>
<pre>    $bytesRead = $obj-&gt;bread(\$content);
    $bytesRead = $obj-&gt;bread(\$content, $start);
    $bytesRead = $obj-&gt;bread(\$content, undef, $bytes);
    $bytesRead = $obj-&gt;bread(\$content, $start, $bytes);
</pre>
<p>This method reads the content of the block, while making sure that the content read does not go beyond the borders of the block. If the <i>start</i> position of the read is omitted, it reads from the beginning of the block. Like <b>bwrite</b>, this position is relative to the beginning of the block, not the file.</p>
<p>This method is also intentionally designed to allow you to request more data than can fit within the block, yet returning only what the block contains. The calling code should use the return value to figure out what remains to be read from other blocks, as needed.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd>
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
