---
title: "Wallet::ACL::LDAP::Attribute(3)"
name: "wallet-acl-ldap-attribute"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-ldap-attribute/"
description: "Wallet::ACL::LDAP::Attribute – Wallet ACL verifier for LDAP attribute compares"
---

<p>Wallet::ACL::LDAP::Attribute – Wallet ACL verifier for LDAP attribute compares</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::LDAP::Attribute-&gt;new;
    my $status = $verifier-&gt;check ($principal, "$attr=$value");
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::LDAP::Attribute checks whether the LDAP record for the entry corresponding to a principal contains an attribute with a particular value. It is used to verify ACL lines of type &quot;ldap-attr&quot;. The value of such an ACL is a valid LDAP filter, and the ACL grants access to a given principal if and only if an LDAP search using a filter constructed of the principal filter AND the ACL filter returns a single entry.</p>
<p>To use this object, several configuration parameters must be set. See Wallet::Config for details on those configuration parameters and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier. Opens and binds the connection to the LDAP server.</dd> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if PRINCIPAL is granted access according to ACL, false if not, and undef on an error (see &quot;DIAGNOSTICS&quot; below). ACL must be a valid LDAP filter. The filter formed using the PRINCIPAL and the ACL filter must return a single entry for access to be granted.</dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error if <b>check()</b> returned undef.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The <b>new()</b> method may fail with one of the following exceptions:</p>
<dl> 
<dt>LDAP attribute ACL support not available: %s</dt> 
<dd>Attempting to connect or bind to the LDAP server failed.</dd> 
<dt>LDAP attribute ACL support not configured</dt> 
<dd>The required configuration parameters were not set. See <b>Wallet::Config</b>(3) for the required configuration parameters and how to set them.</dd>
</dl>
<p>Verifying an LDAP attribute ACL may fail with the following errors (returned by the <b>error()</b> method):</p>
<dl> 
<dt>search for %s failed in LDAP: %s</dt> 
<dd>The search for an ldap entry failed because of a configuration error in Wallet or the LDAP server. For example the Wallet configuration includes an invalid root DN.</dd> 
<dt>malformed ldap-attr LDAP filter, no equal sign present</dt> 
<dd>The ACL filter stored as ldap-attr is not a valid LDAP filter.</dd> 
<dt>malformed ldap-attr LDAP filter, parenthesis mismatch</dt> 
<dd>The ACL filter stored as ldap-attr is not a valid LDAP filter.</dd> 
<dt>mapping principal to LDAP failed: %s</dt> 
<dd>There was an <b>ldap_map_principal()</b> function defined in the wallet configuration, but calling it for the PRINCIPAL argument failed.</dd> 
<dt>no ACL specified</dt> 
<dd>The ACL parameter to <b>check()</b> was undefined or the empty string.</dd> 
<dt>no principal specified</dt> 
<dd>The PRINCIPAL parameter to <b>check()</b> was undefined or the empty string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
