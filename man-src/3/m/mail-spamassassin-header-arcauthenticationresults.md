---
title: "Mail::SpamAssassin::Header::ArcAuthenticationResults(3)"
name: "mail-spamassassin-header-arcauthenticationresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-header-arcauthenticationresults/"
description: "Mail::SpamAssassin::Header::ArcAuthenticationResults – parser for ARC-Authentication-Results headers"
---

<p>Mail::SpamAssassin::Header::ArcAuthenticationResults – parser for ARC-Authentication-Results headers</p> <h2>SYNOPSIS</h2>
<pre><code>    my $aar = Mail::SpamAssassin::Header::ArcAuthenticationResults-&gt;new($hdr_value);
    print $aar-&gt;arc_index();     # 1
    print $aar-&gt;authserv_id();   # 'mx.example.com'
    my @names = $aar-&gt;methods(); # ('spf', 'dkim', ...)</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from AuthenticationResults to parse ARC-Authentication-Results header fields per RFC 8617. The only difference from a standard Authentication-Results header is the leading &quot;i=N;&quot; tag that identifies the ARC instance index.</p> <h2>METHODS</h2>
<dl> 
<dt>new($value)</dt> 
<dd>Creates a new instance, parsing the given raw header value. The &quot;i=N;&quot; prefix is extracted and stored before delegating to the parent parser.</dd> 
<dt><b>arc_index()</b></dt> 
<dd>Returns the ARC instance index (the &quot;i=&quot; tag value).</dd>
</dl>
