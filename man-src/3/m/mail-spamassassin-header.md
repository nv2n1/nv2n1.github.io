---
title: "Mail::SpamAssassin::Header(3)"
name: "mail-spamassassin-header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-header/"
description: "Mail::SpamAssassin::Header – This class is used to represent a generic header in SpamAssassin."
---

<pre>    Mail::SpamAssassin::Header - base class for SpamAssassin headers
</pre> <h2>SYNOPSIS</h2>
<pre><code>    my $header = Mail::SpamAssassin::Header-&gt;new('raw header value');
    print $header-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to represent a generic header in SpamAssassin. It is used as a base class for more specific header types.</p> <h2>METHODS</h2>
<dl> 
<dt>new($raw)</dt> 
<dd>Creates a new instance of the class. Accepts the raw header value as a string.</dd> 
<dt><b>raw()</b></dt> 
<dd>Returns the raw header value as a string.</dd> 
<dt><b>value()</b></dt> 
<dd>Returns the header value as a string. For a generic header, this is the same as the raw value. It is overridden in subclasses to provide more specific functionality.</dd>
</dl>
