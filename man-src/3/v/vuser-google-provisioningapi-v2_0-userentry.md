---
title: "VUser::Google::ProvisioningAPI::V2_0::UserEntry(3)"
name: "vuser-google-provisioningapi-v2_0-userentry"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-provisioningapi-v2_0-userentry/"
description: "VUser::Google::ProvisioningAPI::V2_0::UserEntry – Google Provisioning API 2.0 User entry"
---

<p>VUser::Google::ProvisioningAPI::V2_0::UserEntry – Google Provisioning API 2.0 User entry</p> <h2>SYNOPSIS</h2>
<pre><code> my $entry = VUser::Google::ProvisioningAPI::V2_0::UserEntry-&gt;new();
 $entry-&gt;User('foo'); # set the user name to 'foo'
 $entry-&gt;GivenName('Fred');
 $entry-&gt;FamilyName('Oog');</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>User</dt> 
 
<dt>Password</dt> 
 
<dt>isSuspended</dt> 
 
<dt>FamilyName</dt> 
 
<dt>GivenName</dt> 
 
<dt>Email</dt> 
 
<dt>Quota</dt> 

</dl> <h2>AUTHOR</h2>
<p>Randy Smith, perlstalker at vuser dot org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Randy Smith, perlstalker at vuser dot org</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
