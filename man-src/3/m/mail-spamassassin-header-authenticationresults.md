---
title: "Mail::SpamAssassin::Header::AuthenticationResults(3)"
name: "mail-spamassassin-header-authenticationresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-header-authenticationresults/"
description: "Mail::SpamAssassin::Header::AuthenticationResults – parser for Authentication-Results headers"
---

<p>Mail::SpamAssassin::Header::AuthenticationResults – parser for Authentication-Results headers</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ar = Mail::SpamAssassin::Header::AuthenticationResults-&gt;new($hdr_value);
    print $ar-&gt;authserv_id();    # 'mx.example.com'
    print $ar-&gt;version();        # 1
    my @names = $ar-&gt;methods();  # ('spf', 'dkim', ...)
    my @results = $ar-&gt;method('dkim'); # list of result hashes</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from ParameterHeader to parse Authentication-Results header fields per RFC 8601. ParameterHeader handles comment stripping, semicolon tokenization, quoted strings, and line unfolding. This class adds A-R-specific secondary parsing of each method's value string.</p> <h2>METHODS</h2>
<dl> 
<dt>new($value)</dt> 
<dd>Creates a new instance, parsing the given raw header value.</dd> 
<dt><b>authserv_id()</b></dt> 
<dd>Returns the authserv-id (first token of the header value), lowercased.</dd> 
<dt><b>version()</b></dt> 
<dd>Returns the version number (default 1).</dd> 
<dt><b>methods()</b></dt> 
<dd>Returns a list of method names that have results.</dd> 
<dt>method($name)</dt> 
<dd>Returns the result(s) for the given method name. Each result is a hash containing &quot;result&quot;, &quot;reason&quot;, and &quot;properties&quot;. In list context, returns all results; in scalar context, returns the first.</dd>
</dl>
