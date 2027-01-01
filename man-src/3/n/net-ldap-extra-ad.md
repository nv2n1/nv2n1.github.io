---
title: "Net::LDAP::Extra::AD(3)"
name: "net-ldap-extra-ad"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extra-ad/"
description: "Net::LDAP::Extra::AD – AD convenience methods"
---

<p>Net::LDAP::Extra::AD -- AD convenience methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Extra qw(AD);
  $ldap = Net::LDAP-&gt;new( ... );
  ...
  if ($ldap-&gt;is_AD || $ldap-&gt;is_ADAM) {
    $ldap-&gt;change_ADpassword($dn, $old_password, $new_password);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Net::LDAP::Extra::AD tries to spare users the necessity to reinvent the wheel again and again in order to correctly encode password strings so that they can be used in AD password change operations.</p>
<p>To do so, it provides the following methods:</p> <h2>METHODS</h2>
<dl> 
<dt>is_AD ( )</dt> 
<dd>Tell if the LDAP server queried is an Active Directory Domain Controller. <p>As the check is done by querying the root DSE of the directory, it works without being bound to the directory.</p> </dd> 
<dt>is_ADAM ( )</dt> 
<dd>Tell if the LDAP server queried is running AD LDS (Active Directory Lightweight Directory Services), previously known as ADAM (Active Directory Application Mode). <p>As the check is done by querying the root DSE of the directory, it works without being bound to the directory.</p> </dd> 
<dt>change_ADpassword ( DN, OLD_PASSWORD, NEW_PASSWORD )</dt> 
<dd>Change the password of the account given by <i>DN</i> from its old value <i>OLD_PASSWORD</i> to the new value <i>NEW_PASSWORD</i>. <p>This method requires encrypted connections.</p> </dd> 
<dt>reset_ADpassword ( DN, NEW_PASSWORD, OPTIONS )</dt> 
<dd>Reset the password of the account given by <i>DN</i> to the value given in <i>NEW_PASSWORD</i>. OPTIONS is a list of key/value pairs. The following keys are recognized:</dd>
</dl> <dl> 
<dt>force_change</dt> 
<dd>If TRUE, the affected user is required to change the password at next login.</dd>
</dl> <p>For this method to work, the caller needs to be bound to AD with sufficient permissions, and the connection needs to be encrypted.</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&lt;gt&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
