---
title: "Net::LDAP::RootDSE(3)"
name: "net-ldap-rootdse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-rootdse/"
description: "Net::LDAP::RootDSE – An LDAP RootDSE object"
---

<p>Net::LDAP::RootDSE – An LDAP RootDSE object</p> <h2>SYNOPSIS</h2>
<pre><code> my $dse = $ldap-&gt;root_dse();
 # get naming Contexts
 my @contexts = $dse-&gt;get_value('namingContexts');
 # get supported LDAP versions as an array reference
 my $versions = $dse-&gt;get_value('supportedLDAPVersion', asref =&gt; 1);</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<dl> 
<dt>get_value</dt> 
<dd>&quot;get_value&quot; is identical to &quot;get_value&quot; in Net::LDAP::Entry</dd> 
<dt>supported_extension ( OID_LIST )</dt> 
<dd>Returns true if the server supports all of the specified extension OIDs</dd> 
<dt>supported_feature ( OID_LIST )</dt> 
<dd>Returns true if the server supports all of the specified feature OIDs</dd> 
<dt>supported_version ( VERSION_LIST )</dt> 
<dd>Returns true if the server supports all of the specified versions</dd> 
<dt>supported_control ( OID_LIST )</dt> 
<dd>Returns true if the server supports all of the specified control OIDs</dd> 
<dt>supported_sasl_mechanism ( SASL_MECH_LIST )</dt> 
<dd>Returns true if the server supports all of the specified SASL mechanism names</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Entry</p> <h2>AUTHOR</h2>
<p>Chris Ridd &lt;chris.ridd@isode.com&gt;, Graham Barr &lt;gbarr@pobox.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2004, Chris Ridd and Graham Barr. All rights reserved. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
