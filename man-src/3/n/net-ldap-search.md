---
title: "Net::LDAP::Search(3)"
name: "net-ldap-search"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-search/"
description: "Net::LDAP::Search – Object returned by Net::LDAP search method"
---

<p>Net::LDAP::Search – Object returned by Net::LDAP search method</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 $mesg = $ldap-&gt;search( @search_args );
 @entries = $mesg-&gt;entries;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>Net::LDAP::Search</b> object is returned from the search method of a Net::LDAP object. It is a container object which holds the results of the search.</p> <h2>METHODS</h2>
<p><b>Net::LDAP::Search</b> inherits from Net::LDAP::Message, and so supports all methods defined in Net::LDAP::Message.</p>
<dl> 
<dt>as_struct ( )</dt> 
<dd>Returns a reference to a HASH, where the keys are the DNs of the results and the values are HASH references. These second level HASHes hold the attributes such that the keys are the attribute names, in lowercase, and the values are references to an ARRAY holding the values. <p>This method will block until the whole search request has finished.</p> </dd> 
<dt>count ( )</dt> 
<dd>Returns the number of entries returned by the server. <p>This method will block until the whole search request has finished.</p> </dd> 
<dt>entry ( INDEX )</dt> 
<dd>Return the N'th entry (zero-based), which will be a Net::LDAP::Entry object. If INDEX is greater or equal than the total number of entries returned then &quot;undef&quot; will be returned. <p>This method will block until the search request has returned enough entries.</p> </dd> 
<dt>entries ( )</dt> 
<dd>Return an array of Net::LDAP::Entry objects that were returned from the server. <p>This method will block until the whole search request has finished.</p> </dd> 
<dt>pop_entry ( )</dt> 
<dd>Pop an entry from the internal list of Net::LDAP::Entry objects for this search. If there are no more entries then &quot;undef&quot; is returned. <p>This call will block if the list is empty, until the server returns another entry.</p> </dd> 
<dt>references ( )</dt> 
<dd>Return a list of references that the server returned. This will be a list of Net::LDAP::Reference objects.</dd> 
<dt>sorted ( )</dt> 
<dd>Return a list Net::LDAP::Entry objects, sorted by their DNs. <p>The sorting is done on the client side using Perl's alphanumerical sort operator &quot;cmp&quot;.</p> </dd> 
<dt>sorted ( ATTR, ... )</dt> 
<dd>Return a list of Net::LDAP::Entry objects, sorted by the specified attributes. The attributes are compared in the order specified, each only being compared if all the prior attributes compare equal. <p>The sorting is done on the client side using Perl's alphanumerical sort operator &quot;cmp&quot;.</p> </dd> 
<dt>shift_entry ( )</dt> 
<dd>Shift an entry from the internal list of Net::LDAP::Entry objects for this search. If there are no more entries then &quot;undef&quot; is returned. <p>This call will block if the list is empty, until the server returns another entry.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Message, Net::LDAP::Entry, Net::LDAP::Reference</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This document is based on a document originally written by Russell Fulton &lt;r.fulton@auckland.ac.nz&gt;.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
