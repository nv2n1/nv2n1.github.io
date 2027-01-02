---
title: "Message::Passing::Filter::Encoder::Crypt::CBC(3)"
name: "message-passing-filter-encoder-crypt-cbc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-encoder-crypt-cbc/"
description: "Message::Passing::Encoder::Crypt::CBC – Use Crypt::CBC to encrypt messages"
---

<p>Message::Passing::Encoder::Crypt::CBC – Use Crypt::CBC to encrypt messages</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --encoder Crypt::CBC \
        --encoder_options '{}' \
        --output ZeroMQ --output_options '...'</code></pre><h2>DESCRIPTION</h2>
<p>Encrypts messages with Crypt::CBC.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Role::Filter</dt> 
 
<dt>Message::Passing::Role::Crypt::CBC</dt> 

</dl> <h2>METHODS</h2> <h3>filter</h3>
<p>Encrypts the message</p> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
