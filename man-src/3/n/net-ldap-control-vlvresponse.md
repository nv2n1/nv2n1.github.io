---
title: "Net::LDAP::Control::VLVResponse(3)"
name: "net-ldap-control-vlvresponse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-vlvresponse/"
description: "Net::LDAP::Control::VLVResponse – LDAPv3 Virtual List View server response"
---

<p>Net::LDAP::Control::VLVResponse -- LDAPv3 Virtual List View server response</p> <h2>SYNOPSIS</h2>
<pre><code>See Net::LDAP::Control::VLV</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::VLVResponse&quot; is a sub-class of Net::LDAP::Control. It provides a class for manipulating the LDAP Virtual List View Response control &quot;&quot;</p>
<p>If the server supports Virtual List Views, then the response from a search operation will include a VLVResponse control.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>content</dt> 
<dd>An estimate of the number of entries in the complete list. This value should be used in any subsequent Virtual List View control using the same list.</dd> 
<dt>context</dt> 
<dd>An arbitrary value which is used to associate subsequent requests with the request which this control is a response for. This value should be copied by the client into the Virtual List View control for any subsequent search that uses the same list.</dd> 
<dt>result</dt> 
<dd>A result code indicating the result of the Virtual List View request. This may be any of the codes listed below.</dd> 
<dt>target</dt> 
<dd>The list offset of the target entry.</dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>RESULT CODES</h2>
<p>Possible results from a sort request are listed below. See Net::LDAP::Constant for a definition of each.</p>
<dl> 
<dt>LDAP_SUCCESS</dt> 
 
<dt>LDAP_OPERATIONS_ERROR</dt> 
 
<dt>LDAP_TIMELIMIT_EXCEEDED</dt> 
 
<dt>LDAP_ADMIN_LIMIT_EXCEEDED</dt> 
 
<dt>LDAP_INSUFFICIENT_ACCESS</dt> 
 
<dt>LDAP_BUSY</dt> 
 
<dt>LDAP_UNWILLING_TO_PERFORM</dt> 
 
<dt>LDAP_OTHER</dt> 
 
<dt>LDAP_SORT_CONTROL_MISSING</dt> 
 
<dt>LDAP_INDEX_RANGE_ERROR</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
