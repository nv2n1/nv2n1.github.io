---
title: "Wallet::ACL::NetDB::Root(3)"
name: "wallet-acl-netdb-root"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-netdb-root/"
description: "Wallet::ACL::NetDB::Root – Wallet ACL verifier for NetDB roles (root instances)"
---

<p>Wallet::ACL::NetDB::Root – Wallet ACL verifier for NetDB roles (root instances)</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::NetDB::Root-&gt;new;
    my $status = $verifier-&gt;check ($principal, $node);
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::NetDB::Root works identically to Wallet::ACL::NetDB except that it requires the principal to be a root instance (in other words, to be in the form &lt;principal&gt;/root@&lt;realm&gt;) and strips the &quot;/root&quot; portion from the principal before checking against NetDB roles. As with the base NetDB ACL verifier, the value of a &quot;netdb-root&quot; ACL is a node, and the ACL grants access to a given principal if and only if the that principal (with &quot;/root&quot; stripped) has one of the roles user, admin, or team for that node.</p>
<p>To use this object, the same configuration parameters must be set as for Wallet::ACL::NetDB. See <b>Wallet::Config</b>(3) for details on those configuration parameters and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<dl> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if PRINCIPAL is granted access according to ACL, false if not, and undef on an error (see &quot;DIAGNOSTICS&quot; below). ACL is a node, and PRINCIPAL will be granted access if it has an instance of &quot;root&quot; and if (with &quot;/root&quot; stripped off and the realm stripped off if configured) has the user, admin, or team role for that node.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Same as for Wallet::ACL::NetDB.</p> <h2>CAVEATS</h2>
<p>The instance to strip is not currently configurable.</p>
<p>The list of possible NetDB roles that should be considered sufficient to grant access is not currently configurable.</p> <h2>SEE ALSO</h2>
<p><b>Net::Remctl</b>(3), <b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::ACL::NetDB</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>NetDB is a free software system for managing DNS, DHCP, and related machine information for large organizations. For more information on NetDB, see &lt;https://web.stanford.edu/group/networking/netdb/&gt;.</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
