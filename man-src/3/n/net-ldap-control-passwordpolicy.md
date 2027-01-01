---
title: "Net::LDAP::Control::PasswordPolicy(3)"
name: "net-ldap-control-passwordpolicy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-passwordpolicy/"
description: "Net::LDAP::Control::PasswordPolicy – LDAPv3 Password Policy control object"
---

<p>Net::LDAP::Control::PasswordPolicy – LDAPv3 Password Policy control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::PasswordPolicy;
 use Net::LDAP::Constant qw( LDAP_CONTROL_PASSWORDPOLICY );
 $ldap = Net::LDAP-&gt;new( "ldap.example.com" );
 $pp = Net::LDAP::Control::PasswordPolicy-&gt;new;
 $mesg = $ldap-&gt;bind( "cn=Bob Smith,dc=example,dc=com",
                      password =&gt; "secret",
                      control =&gt; [ $pp ] );
 # Get password policy response
 my($resp)  = $mesg-&gt;control( LDAP_CONTROL_PASSWORDPOLICY );
 if (defined($resp)) {
   my $v = $resp-&gt;pp_error;
   print "Password policy error $v\n"  if defined $v;
   $v = $resp-&gt;time_before_expiration;
   print "Password expires in $v second(s)\n"  if defined $v;
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::PasswordPolicy&quot; provides an interface for the creation and manipulation of objects that represent &quot;PasswordPolicyRequest&quot;s and &quot;PasswordPolicyResponse&quot;s as described by draft-behera-password-policy-09.</p>
<p>This control can be passed to most operations, including the bind.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>There are no constructor arguments other than those provided by Net::LDAP::Control.</p> <h2>METHODS</h2>
<dl> 
<dt>time_before_expiration</dt> 
<dd>If defined, this is an integer value holding the time left in seconds before the account's password will expire.</dd> 
<dt>grace_authentications_remaining</dt> 
<dd>If defined, this is an integer value holding the number of authentication requests allowed before the account is locked.</dd> 
<dt>pp_error</dt> 
<dd>If defined, this contains a more detailed error code for the account. See Net::LDAP::Constant for definitions of each. Values can include:</dd>
</dl> <dl> 
<dt>LDAP_PP_PASSWORD_EXPIRED</dt> 
 
<dt>LDAP_PP_ACCOUNT_LOCKED</dt> 
 
<dt>LDAP_PP_CHANGE_AFTER_RESET</dt> 
 
<dt>LDAP_PP_PASSWORD_MOD_NOT_ALLOWED</dt> 
 
<dt>LDAP_PP_MUST_SUPPLY_OLD_PASSWORD</dt> 
 
<dt>LDAP_PP_INSUFFICIENT_PASSWORD_QUALITY</dt> 
 
<dt>LDAP_PP_PASSWORD_TOO_SHORT</dt> 
 
<dt>LDAP_PP_PASSWORD_TOO_YOUNG</dt> 
 
<dt>LDAP_PP_PASSWORD_IN_HISTORY</dt> 

</dl>  <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, Net::LDAP::Constant, draft-behera-ldap-password-policy-09.txt</p> <h2>AUTHOR</h2>
<p>Chris Ridd &lt;chris.ridd@isode.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Chris Ridd. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
