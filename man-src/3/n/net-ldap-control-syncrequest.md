---
title: "Net::LDAP::Control::SyncRequest(3)"
name: "net-ldap-control-syncrequest"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-syncrequest/"
description: "Net::LDAP::Control::SyncRequest – LDAPv3 Sync Request control object"
---

<p>Net::LDAP::Control::SyncRequest – LDAPv3 Sync Request control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::SyncRequest;
 use Net::LDAP::Constant qw(
  LDAP_SYNC_REFRESH_ONLY
  LDAP_SYNC_REFRESH_AND_PERSIST
  LDAP_SUCCESS );
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $req = Net::LDAP::Control::SyncRequest-&gt;new( mode =&gt; LDAP_SYNC_REFRESH_ONLY );
 my $mesg = $ldap-&gt;search(base=&gt; 'dc=mydomain,dc='eg',
                          scope    =&gt; 'sub',
                          control  =&gt; [ $req ],
                          callback =&gt; \&amp;searchCallback, # call for each entry
                          filter   =&gt; "(objectClass=*)",
                          attrs    =&gt; [ '*']);
 sub searchCallback {
   my $message = shift;
   my $entry = shift;
   my @controls = $message-&gt;control;
   if ($controls[0]-&gt;isa('Net::LDAP::Control::SyncState')) {
     print "Received Sync State Control\n";
     print $entry-&gt;dn()."\n";
     print 'State: '.$controls[0]-&gt;state."\n".', entryUUID: '.$controls[0]-&gt;entryUUID.', cookie: '.$controls[0]-&gt;cookie;
   } elsif ($controls[0]-&gt;isa('Net::LDAP::Control::SyncDone')) {
     print "Received Sync Done Control\n";
     print 'Cookie: '.$controls[0]-&gt;cookie.', refreshDeletes: '.$controls[0]-&gt;refreshDeletes;
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::SyncRequest&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Sync Request Control&quot; as described by RFC 4533.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>mode</dt> 
 
<dt>cookie</dt> 
 
<dt>reloadHint</dt> 

</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, Net::LDAP::Control::SyncState, Net::LDAP::Control::SyncDone, http://www.ietf.org/rfc/rfc4533.txt</p> <h2>AUTHOR</h2>
<p>Mathieu Parent &lt;math.parent@gmail.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Mathieu Parent. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
