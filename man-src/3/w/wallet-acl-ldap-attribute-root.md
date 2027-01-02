---
title: "Wallet::ACL::LDAP::Attribute::Root(3)"
name: "wallet-acl-ldap-attribute-root"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-ldap-attribute-root/"
description: "Wallet::ACL::LDAP::Attribute::Root – Wallet ACL verifier for LDAP attributes (root instances)"
---

<p>Wallet::ACL::LDAP::Attribute::Root – Wallet ACL verifier for LDAP attributes (root instances)</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::LDAP::Attribute::Root-&gt;new;
    my $status = $verifier-&gt;check ($principal, "$attr=$value");
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::LDAP::Attribute::Root works identically to Wallet::ACL::LDAP::Attribute except that it requires the principal to be a root instance (in other words, to be in the form &lt;principal&gt;/root@&lt;realm&gt;) and strips the &quot;/root&quot; portion from the principal before checking against the LDAP attribute and value. As with the base LDAP Attribute ACL verifier, the value of such a &quot;ldap-attr-root&quot; ACL is an attribute followed by an equal sign and a value, and the ACL grants access to a given principal if and only if the LDAP entry for that principal (with &quot;/root&quot; stripped) has that attribute set to that value.</p>
<p>To use this object, the same configuration parameters must be set as for Wallet::ACL::LDAP::Attribute. See <b>Wallet::Config</b>(3) for details on those configuration parameters and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<dl> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if PRINCIPAL is granted access according to ACL, false if not, and undef on an error (see &quot;DIAGNOSTICS&quot; below). ACL must be an attribute name and a value, separated by an equal sign (with no whitespace). PRINCIPAL will be granted access if it has an instance of &quot;root&quot; and if (with &quot;/root&quot; stripped off) its LDAP entry contains that attribute with that value</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Same as for Wallet::ACL::LDAP::Attribute.</p> <h2>CAVEATS</h2>
<p>The instance to strip is not currently configurable.</p> <h2>SEE ALSO</h2>
<p><b>Net::Remctl</b>(3), <b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::ACL::LDAP::Attribute</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Jon Robertson &lt;jonrober@stanford.edu&gt; Russ Allbery &lt;eagle@eyrie.org&gt;</p>
