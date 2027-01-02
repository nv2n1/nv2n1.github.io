---
title: "Badger::Codec::Timestamp(3)"
name: "badger-codec-timestamp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-timestamp/"
description: "Badger::Codec::Timestamp – encode/decode a timestamp via Badger::Timestamp"
---

<p>Badger::Codec::Timestamp – encode/decode a timestamp via Badger::Timestamp</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::Timestamp;
    use Badger::Timestamp 'Now';
    my $codec   = Badger::Codec::Timestamp-&gt;new();
    my $encoded = $codec-&gt;encode(Now);
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec for encoded and decoding timestamps using the Badger::Timestamp module. It is trivially simple, existing only to provide a consistent API with other Badger::Codec modules. It is typically used as a codec for reading and writing timestamps to and from a file via the Badger::Filesystem modules.</p>

<pre>    use Badger::Filesystem 'File';
    use Badger::Timestamp 'Now';
    
    my $stamp = Now;                     # current data/time
    my $file  = File(
        'example.ts',                   # filename
        { codec =&gt; 'timestamp' }        # specify timestamp codec
    );
    
    # write timestamp to file
    $file-&gt;data($stamp);
    
    # read timestamp from file
    $stamp = $file-&gt;data;
</pre> <h2>METHODS</h2> <h3>encode($timestamp)</h3>
<p>Encodes the timestamp passed as an argument. The argument can be a Badger::Timestamp object or any of the constructor parameters accepted by Badger::Timestamp. The following example demonstrates how this works in principle, although it should be noted that it's completely pointless in practice. It is sufficient to simply call &quot;Now-&gt;timestamp&quot; to serialise a Badger::Timestamp to text without the need for any codec module (in fact, that's all the encode() method does behind the scenes).</p>

<pre>    use Badger::Timestamp 'Now';
    $encoded = Badger::Codec::Timestamp-&gt;encode(Now);
</pre> <h3>decode($data)</h3>
<p>Decodes the encoded timestamp passed as the first argument. Returns a Badger::Timestamp object.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec, Badger::Timestamp</p>
