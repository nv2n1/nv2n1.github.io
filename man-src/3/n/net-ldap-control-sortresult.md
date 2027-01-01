---
title: "Net::LDAP::Control::SortResult(3)"
name: "net-ldap-control-sortresult"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-sortresult/"
description: "Net::LDAP::Control::SortResult – Server Side Sort (SSS) result control object"
---

<p>Net::LDAP::Control::SortResult – Server Side Sort (SSS) result control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP::Control::Sort;
 use Net::LDAP::Constant qw(LDAP_CONTROL_SORTRESULT);
 use Net::LDAP::Util qw(ldap_error_name);
 $sort = Net::LDAP::Control::Sort-&gt;new(
   order =&gt; "cn -age"
 );
 $mesg = $ldap-&gt;search( @args, control =&gt; [ $sort ]);
 ($resp) = $mesg-&gt;control( LDAP_CONTROL_SORTRESULT );
 if ($resp) {
   if ($resp-&gt;result) {
     my $attr = $resp-&gt;attr;
     print "Problem sorting, ",ldap_error_name($resp-&gt;result);
     print " ($attr)"  if $attr;
     print "\n";
   }
   else {
     print "Results are sorted\n";
   }
 }
 else {
   print "Server does not support sorting\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::SortResult&quot; is a sub-class of Net::LDAP::Control. It provides a class for manipulating the LDAP sort request control 1.2.840.113556.1.4.474 as defined in RFC-2891</p>
<p>A sort result control will be returned by the server in response to a search with a Server Side Sort control. If a sort result control is not returned then the user may assume that the server does not support sorting and the results are not sorted.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<dl> 
<dt>attr</dt> 
<dd>If &quot;result&quot; indicates that there was a problem with sorting and that problem was due to one of the attributes specified in the sort control. &quot;attr&quot; is set to the name of the attribute causing the problem.</dd> 
<dt>result</dt> 
<dd>This is the result code that describes if the sort operation was successful. If will be one of the result codes describes below.</dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>RESULT CODES</h2>
<p>Possible results from a sort request are listed below. See Net::LDAP::Constant for a definition of each.</p>
<dl> 
<dt>LDAP_SUCCESS</dt> 
 
<dt>LDAP_OPERATIONS_ERROR</dt> 
 
<dt>LDAP_TIMELIMIT_EXCEEDED</dt> 
 
<dt>LDAP_STRONG_AUTH_REQUIRED</dt> 
 
<dt>LDAP_ADMIN_LIMIT_EXCEEDED</dt> 
 
<dt>LDAP_NO_SUCH_ATTRIBUTE</dt> 
 
<dt>LDAP_INAPPROPRIATE_MATCHING</dt> 
 
<dt>LDAP_INSUFFICIENT_ACCESS</dt> 
 
<dt>LDAP_BUSY</dt> 
 
<dt>LDAP_UNWILLING_TO_PERFORM</dt> 
 
<dt>LDAP_OTHER</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control::Sort, Net::LDAP::Control, http://ww.ietf.org/rfc/rfc2891.txt</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
