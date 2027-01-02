---
title: "Wallet::ACL::Krb5::Regex(3)"
name: "wallet-acl-krb5-regex"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-krb5-regex/"
description: "Wallet::ACL::Krb5::Regex – Regex wallet ACL verifier for Kerberos principals"
---

<p>Wallet::ACL::Krb5::Regex – Regex wallet ACL verifier for Kerberos principals</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::Krb5::Regex-&gt;new;
    my $status = $verifier-&gt;check ($principal, $acl);
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::Krb5::Regex is the wallet ACL verifier used to verify ACL lines of type &quot;krb5-regex&quot;. The value of such an ACL is a Perl regular expression, and the ACL grants access to a given Kerberos principal if and only if the regular expression matches that principal.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier. For this verifier, there is no setup work.</dd> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if the Perl regular expression specified by the ACL matches the PRINCIPAL, false if not, and undef on an error (see &quot;DIAGNOSTICS&quot; below).</dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error if <b>check()</b> returned undef.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>malformed krb5-regex ACL</dt> 
<dd>The ACL parameter to <b>check()</b> was a malformed Perl regular expression.</dd> 
<dt>no principal specified</dt> 
<dd>The PRINCIPAL parameter to <b>check()</b> was undefined or the empty string.</dd> 
<dt>no ACL specified</dt> 
<dd>The ACL parameter to <b>check()</b> was undefined or the empty string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::ACL::Krb5</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Ian Durkacz</p>
