---
title: "Net::LDAP::Control::Paged(3)"
name: "net-ldap-control-paged"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-paged/"
description: "Net::LDAP::Control::Paged – LDAPv3 Paged results control object"
---

<p>Net::LDAP::Control::Paged – LDAPv3 Paged results control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::Paged;
 use Net::LDAP::Constant qw( LDAP_CONTROL_PAGED );
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $page = Net::LDAP::Control::Paged-&gt;new( size =&gt; 100 );
 @args = ( base     =&gt; "cn=subnets,cn=sites,cn=configuration,$BASE_DN",
           scope    =&gt; "subtree",
           filter   =&gt; "(objectClass=subnet)",
           callback =&gt; \&amp;process_entry, # Call this sub for each entry
           control  =&gt; [ $page ],
 );
 my $cookie;
 while (1) {
   # Perform search
   my $mesg = $ldap-&gt;search( @args );
   # Only continue on LDAP_SUCCESS
   $mesg-&gt;code  and last;
   # Get cookie from paged control
   my($resp)  = $mesg-&gt;control( LDAP_CONTROL_PAGED )  or last;
   $cookie    = $resp-&gt;cookie;
   # Only continue if cookie is nonempty (= we're not done)
   last  if (!defined($cookie) || !length($cookie));
   # Set cookie in paged control
   $page-&gt;cookie($cookie);
 }
 if (defined($cookie) &amp;&amp; length($cookie)) {
   # We had an abnormal exit, so let the server know we do not want any more
   $page-&gt;cookie($cookie);
   $page-&gt;size(0);
   $ldap-&gt;search( @args );
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::Paged&quot; provides an interface for the creation and manipulation of objects that represent the &quot;pagedResultsControl&quot; as described by RFC 2696.</p>
<p>The control is allowed on LDAP search requests (&quot;search&quot; in Net::LDAP) only. On other operations it will - depending on the value of the parameter &quot;critical&quot; - either be ignored or lead to errors.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>cookie</dt> 
<dd>The value to use as the cookie. This is not normally set when an object is created, but is set from the cookie value returned by the server. This associates a search with a previous search, so the server knows to return the page of entries following the entries it returned the previous time.</dd> 
<dt>size</dt> 
<dd>The page size that is required. This is the maximum number of entries that the server will return to the search request.</dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, http://www.ietf.org/rfc/rfc2696.txt</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
