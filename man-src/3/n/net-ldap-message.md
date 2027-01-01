---
title: "Net::LDAP::Message(3)"
name: "net-ldap-message"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-message/"
description: "Net::LDAP::Message – Message response from LDAP server"
---

<p>Net::LDAP::Message – Message response from LDAP server</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::LDAP::Message</b> is a base class for the objects returned by the Net::LDAP methods abandon, add, bind, compare, delete, modify, moddn, search and unbind.</p>
<p>The sub-class Net::LDAP::Search returned by search also defines many methods.</p>
<p>If the Net::LDAP object is in async mode then all these methods, except &quot;done&quot; and &quot;mesg_id&quot;, will cause a wait until the request is completed.</p> <h2>METHODS</h2>
<dl> 
<dt>code ( )</dt> 
<dd>The code value in the result message from the server. Normally for a success zero will be returned. Constants for the result codes can be imported from the Net::LDAP or Net::LDAP::Constant module.</dd> 
<dt>control ( [ OID, ... ] )</dt> 
<dd>Return the list of controls that were returned from the server. If one or more OIDs are given as arguments, return only the controls of the OIDs given.</dd> 
<dt>dn ( )</dt> 
<dd>The DN in the result message from the server.</dd> 
<dt>done ( )</dt> 
<dd>Returns <i>true</i> if the request has been completed.</dd> 
<dt>error ( )</dt> 
<dd>Returns the error message in the result message from the server. If the server did not include an error message, then the result of ldap_error_desc with the error code from the result message.</dd> 
<dt>error_name ( )</dt> 
<dd>Returns the name of the error code in the result message from the server. See ldap_error_name for a detailed description of the return value.</dd> 
<dt>error_text ( )</dt> 
<dd>Returns the short text description of the error code in the result message from the server. See ldap_error_text for a detailed description of the return value.</dd> 
<dt>error_desc ( )</dt> 
<dd>Returns a long text description of the error code in the result message from the server. See ldap_error_desc for a detailed description of the return value.</dd> 
<dt>is_error ( )</dt> 
<dd>Returns <i>true</i> if the result code is considered to be an error for the operation.</dd> 
<dt>mesg_id ( )</dt> 
<dd>The message id of the request message sent to the server.</dd> 
<dt>referrals ( )</dt> 
<dd>Returns a list of referrals from the result message.</dd> 
<dt>server_error ( )</dt> 
<dd>The error message returned by the server, or &quot;undef&quot; if the server did not provide a message.</dd> 
<dt>sync ( )</dt> 
<dd>Wait for the server to complete the request.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Search, Net::LDAP::Constant, Net::LDAP::Util</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This document is based on a document originally written by Russell Fulton &lt;r.fulton@auckland.ac.nz&gt;.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
