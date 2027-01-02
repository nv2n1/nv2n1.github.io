---
title: "Message::Passing::Filter::Encoder::Bzip2(3)"
name: "message-passing-filter-encoder-bzip2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-encoder-bzip2/"
description: "Message::Passing::Encoder::Bzip2 – Use Compress:Bzip2 to encrypt messages"
---

<p>Message::Passing::Encoder::Bzip2 – Use Compress:Bzip2 to encrypt messages</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --encoder Bzip2 \
        --output ZeroMQ --output_options '...'</code></pre><h2>DESCRIPTION</h2>
<p>Compresses messages with Compress::Bzip2.</p> <h2>METHODS</h2> <h3>filter</h3>
<p>Compresses the message</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Role::Filter</dt> 

</dl> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
