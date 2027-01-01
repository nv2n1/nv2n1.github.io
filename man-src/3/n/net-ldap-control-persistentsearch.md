---
title: "Net::LDAP::Control::PersistentSearch(3)"
name: "net-ldap-control-persistentsearch"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-persistentsearch/"
description: "Net::LDAP::Control::PersistentSearch – LDAPv3 Persistent Search control object"
---

<p>Net::LDAP::Control::PersistentSearch – LDAPv3 Persistent Search control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::PersistentSearch;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $persist = Net::LDAP::Control::PersistentSearch-&gt;new( changeTypes =&gt; 15,
                                                       changesOnly =&gt; 1,
                                                       returnECs =&gt; 1 );
 $srch = $ldap-&gt;search( base     =&gt; "cn=People,dc=mydomain,dc=eg",
                        filter   =&gt; "(objectClass=person)",
                        callback =&gt; \&amp;process_entry, # call for each entry
                        control  =&gt; [ $persist ] );
 die "error: ",$srch-&gt;code(),": ",$srch-&gt;error()  if ($srch-&gt;code());
 sub process_entry {
   my $message = shift;
   my $entry = shift;
   print $entry-&gt;dn()."\n";
   # reduce memory usage
   $message-&gt;pop_entry();
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::PersistentSearch&quot; provides an interface for the creation and manipulation of objects that represent the &quot;PersistentSearch&quot; control as described by draft-smith-psearch-ldap-03.txt.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>changeTypes</dt> 
<dd>An integer value determining the types of changes to look out for. It is the bitwise OR of the following values (which represent the LDAP operations indicated next to them):</dd>
</dl> <dl> 
<dt>1 = add</dt> 
 
<dt>2 = delete</dt> 
 
<dt>4 = modify</dt> 
 
<dt>8 = modDN</dt> 

</dl> <p>If it is not given it defaults to 15 meaning all changes.</p> <dl> 
<dt>changesOnly</dt> 
<dd>A Boolean value telling whether the server may return entries that match the search criteria. <p>If &quot;TRUE&quot; the server must not return any existing entries that match the search criteria. Entries are only returned when they are changed (added, modified, deleted, or subject to a modifyDN operation)</p> </dd> 
<dt>returnECs</dt> 
<dd>If &quot;TRUE&quot;, the server must return an Entry Change Notification control with each entry returned as the result of changes. <p>See Net::LDAP::Control::EntryChange for details.</p> </dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, Net::LDAP::Control::EntryChange</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;, based on Net::LDAP::Control::Page from Graham Barr &lt;gbarr@pobox.com&gt; and the preparatory work of Don Miller &lt;donm@uidaho.edu&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
