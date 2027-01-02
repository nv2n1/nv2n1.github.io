---
title: "Message::Passing::Filter::Decoder::Bzip2(3)"
name: "message-passing-filter-decoder-bzip2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-decoder-bzip2/"
description: "Message::Passing::Decoder::Bzip2 – Use Compress:Bzip2 to encrypt messages"
---

<p>Message::Passing::Decoder::Bzip2 – Use Compress:Bzip2 to encrypt messages</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --decoder Bzip2 \
        --output ZeroMQ --output_options '...'</code></pre><h2>DESCRIPTION</h2>
<p>Uncompresses messages with Compress::Bzip2.</p> <h2>METHODS</h2> <h3>filter</h3>
<p>Uncompresses the message</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Role::Filter</dt> 

</dl> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
