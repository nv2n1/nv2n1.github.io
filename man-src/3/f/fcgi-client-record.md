---
title: "FCGI::Client::Record(3)"
name: "fcgi-client-record"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-client-record/"
description: "FCGI::Client::Record – record object for FCGI"
---

<p>FCGI::Client::Record – record object for FCGI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $record = FCGI::Client::Record-&gt;new(header =&gt; $header, content =&gt; $content);
    say $record-&gt;type;</code></pre><h2>DESCRIPTION</h2>
<p>This module is record class for FCGI::Client.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>header</dt> 
<dd>'header' attribute is instance of FCGI::Client::RecordHeader.</dd> 
<dt>content</dt> 
<dd>'content' attribute is string of record content.</dd>
</dl> <h2>METHOD</h2>
<dl> 
<dt>$self-&gt;<b>request_id()</b></dt> 
 
<dt>$self-&gt;<b>content_length()</b></dt> 
 
<dt>$self-&gt;<b>type()</b></dt> 
<dd>shortcut of $self-&gt;header-&gt;<i>any_method</i>()</dd>
</dl> <h2>SEE ALSO</h2>
<p>FCGI::Client</p>
