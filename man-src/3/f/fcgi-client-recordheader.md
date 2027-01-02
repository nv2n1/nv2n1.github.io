---
title: "FCGI::Client::RecordHeader(3)"
name: "fcgi-client-recordheader"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-client-recordheader/"
description: "FCGI::Client::RecordHeader – record header object for FCGI"
---

<p>FCGI::Client::RecordHeader – record header object for FCGI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $header = FCGI::Client::RecordHeader-&gt;new(raw =&gt; $raw);
    say $header-&gt;type;</code></pre><h2>DESCRIPTION</h2>
<p>This module is record header class for FCGI::Client.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>raw</dt> 
<dd>the raw string of record header. size of record header is defined at FCGI::Client::Constant::FCGI_HEADER_LEN.</dd>
</dl> <h2>INSTANCE METHOD</h2>
<dl> 
<dt>$self-&gt;<b>request_id()</b></dt> 
 
<dt>$self-&gt;<b>type()</b></dt> 
 
<dt>$self-&gt;<b>content_length()</b></dt> 
 
<dt>$self-&gt;<b>padding_length()</b></dt> 
<dd>These methods returns each field of record header.</dd>
</dl> <h2>SEE ALSO</h2>
<p>FCGI::Client</p>
