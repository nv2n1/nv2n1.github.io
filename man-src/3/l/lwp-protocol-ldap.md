---
title: "LWP::Protocol::ldap(3)"
name: "lwp-protocol-ldap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol-ldap/"
description: "LWP::Protocol::ldap – Provide LDAP support for LWP::UserAgent"
---

<p>LWP::Protocol::ldap – Provide LDAP support for LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new();
  $res = $ua-&gt;get('ldap://ldap.example.com/' .
                  'o=University%20of%20Michigan,c=US??sub?(cn=Babs%20Jensen)',
                   Accept =&gt; 'text/json'):</code></pre><h2>DESCRIPTION</h2>
<p>The LWP::Protocol::ldap module provides support for using <i>ldap</i> schemed URLs following RFC 4516 with LWP. This module is a plug-in to the LWP protocol handling, so you don't use it directly.</p>
<p>In addition to being used with LDAP URIs, LWP::Protocol::ldap also acts as the base class for its sibling modules LWP::Protocol::ldaps and LWP::Protocol::ldapi.</p> <h3>Features</h3>
<p><i>HTTP methods supported</i></p>
<p>LWP::Protocol::ldap implements the HTTP <i>GET</i> and <i>HEAD</i> methods. They are mapped to the LDAP search operation,</p>
<p><i>Response format</i></p>
<p>Depending on the HTTP <i>Accept</i> header provided by the user agent, LWP::Protocol::ldap can answer the requests in one of the following formats:</p>
<dl> 
<dt>DSML</dt> 
<dd>When the HTTP <i>Accept</i> header contains the &quot;text/dsml&quot; MIME type, the response is sent as DSMLv1.</dd> 
<dt>JSON</dt> 
<dd>When the HTTP <i>Accept</i> header contains the &quot;text/json&quot; MIME type, the response is sent as JSON. For this to work the <i>JSON</i> Perl module needs to be installed.</dd> 
<dt>LDIF</dt> 
<dd>When the HTTP <i>Accept</i> header contains the &quot;text/ldif&quot; MIME type, the response is sent in LDIFv1 format.</dd> 
<dt>HTML</dt> 
<dd>In case no HTTP <i>Accept</i> header has been sent or none of the above MIME types can be detected, and the <i>x-format</i> extension has not been provided either, the response is sent using HTML markup in a 2-column table format (roughly modeled on LDIF).</dd>
</dl>
<p>As an alternative to sending an HTTP <i>Accept</i> header, LWP::Protocol::ldap also accepts the &quot;x-format&quot; extension</p>
<p>Example:</p>

<pre> ldap://ldap.example.com/o=University%20of%20Michigan,c=US??sub?(cn=Babs%20Jensen)?x-format=dsml
</pre>
<p><i>TLS support</i></p>
<p>For <i>ldap</i> and <i>ldapi</i> URIs, the module implements the &quot;x-tls&quot; extension that switches the LDAP connection to TLS using a call of the start_tls method.</p>
<p>Example:</p>

<pre> ldap://ldap.example.com/o=University%20of%20Michigan,c=US??sub?(cn=Babs%20Jensen)?x-tls=1
</pre>
<p>Note: In the above example, ideally giving &quot;x-tls&quot; should be sufficient, but unfortunately the parser in URI::ldap has a little flaw.</p>
<p><i>Authorization</i></p>
<p>Usually the connection is done anonymously, but if the HTTP <i>Authorization</i> header is provided with credentials for HTTP Basic authorization, the credentials given in that header will be used to do a simple bind to the LDAP server.</p> <h2>SEE ALSO</h2>
<p>LWP::Protocol::ldaps, LWP::Protocol::ldapi</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2004 Graham Barr, 2012 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
