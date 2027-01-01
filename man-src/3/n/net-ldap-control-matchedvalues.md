---
title: "Net::LDAP::Control::MatchedValues(3)"
name: "net-ldap-control-matchedvalues"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-matchedvalues/"
description: "Net::LDAP::Control::MatchedValues – LDAPv3 MatchedValues Control"
---

<p>Net::LDAP::Control::MatchedValues – LDAPv3 MatchedValues Control</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::MatchedValues;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $mv = Net::LDAP::Control::MatchedValues-&gt;new( matchedValues =&gt; '((sn=Jensen)(sn=Miller))' );
 # return the entries of all people with first name "Babs",
 # but only show the sn if it is "Jensen" or "Miller"
 my $mesg = $ldap-&gt;search( base =&gt; "o=University of Michigan, c=US",
                           filter =&gt; "(givenName=Babs)",
                           attrs =&gt; [ qw/sn/ ],
                           control =&gt; $mv );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::MatchedValues&quot; provides an interface for the creation and manipulation of objects that represent the &quot;MatchedValues Control&quot; as described by RFC 3876.</p>
<p>The &quot;MatchedValues Control&quot;, which only has a meaning with the &quot;Search&quot; operation, allows the client to specify criteria that restrict the values of attributes returned. It has no effect on the number of objects found, but only allows one to restrict the values of the attributes returned by the search to those matching the criteria.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>matchedValues =&gt; VALUESRETURNFILTER</dt> 
<dd>A filter giving the criteria which attribute values shall be returned. <p>VALUESRETURNFILTER is a sequence of simple filter items of the form &quot;( &lt;ATTRSPEC&gt; &lt;OP&gt; &lt;VALUE&gt; )&quot; surrounded by an additional set of parentheses; e.g.</p> </dd>
</dl> <dl> 
<dt>((personsAge&lt;=29))</dt> 
<dd>Only return the age if is less than 30 ;-)</dd> 
<dt>((cn=*Emergency*)(telephoneNumber=+1*)(telephoneNumber=911))</dt> 
<dd>Only return those values of the cn that contain &quot;Emergency&quot;, and phone numbers from North America including the one for emergency calls.</dd>
</dl>  <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, http://www.ietf.org/rfc/rfc3876.txt</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
