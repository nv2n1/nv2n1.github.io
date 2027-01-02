---
title: "Wallet::ACL::NetDB(3)"
name: "wallet-acl-netdb"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-netdb/"
description: "Wallet::ACL::NetDB – Wallet ACL verifier for NetDB roles"
---

<p>Wallet::ACL::NetDB – Wallet ACL verifier for NetDB roles</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::NetDB-&gt;new;
    my $status = $verifier-&gt;check ($principal, $node);
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::NetDB checks a principal against the NetDB roles for a given host. It is used to verify ACL lines of type &quot;netdb&quot;. The value of such an ACL is a node, and the ACL grants access to a given principal if and only if that principal has one of the roles user, admin, or team for that node.</p>
<p>To use this object, several configuration parameters must be set. See Wallet::Config for details on those configuration parameters and information about how to set wallet configuration.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier. Opens the remctl connection to the NetDB server and authenticates.</dd> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if PRINCIPAL is granted access according to ACL, false if not, and undef on an error (see &quot;DIAGNOSTICS&quot; below). ACL is a node, and PRINCIPAL will be granted access if it (with the realm stripped off if configured) has the user, admin, or team role for that node.</dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error if <b>check()</b> returned undef.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The <b>new()</b> method may fail with one of the following exceptions:</p>
<dl> 
<dt>NetDB ACL support not available: %s</dt> 
<dd>The Net::Remctl Perl module, required for NetDB ACL support, could not be loaded.</dd> 
<dt>NetDB ACL support not configured</dt> 
<dd>The required configuration parameters were not set. See <b>Wallet::Config</b>(3) for the required configuration parameters and how to set them.</dd> 
<dt>cannot connect to NetDB remctl interface: %s</dt> 
<dd>Connecting to the NetDB remctl interface failed with the given error message.</dd>
</dl>
<p>Verifying a NetDB ACL may fail with the following errors (returned by the <b>error()</b> method):</p>
<dl> 
<dt>cannot check NetDB ACL: %s</dt> 
<dd>Issuing the remctl command to get the roles for the given principal failed or returned an error.</dd> 
<dt>error checking NetDB ACL: %s</dt> 
<dd>The NetDB remctl interface that returns the roles for a user returned an error message or otherwise returned failure.</dd> 
<dt>malformed netdb ACL</dt> 
<dd>The ACL parameter to <b>check()</b> was malformed. Currently, this error is only given if ACL is undefined or the empty string.</dd> 
<dt>malformed NetDB remctl token: %s</dt> 
<dd>The Net::Remctl Perl library returned a malformed token. This should never happen and indicates a bug in Net::Remctl.</dd> 
<dt>no principal specified</dt> 
<dd>The PRINCIPAL parameter to <b>check()</b> was undefined or the empty string.</dd>
</dl> <h2>CAVEATS</h2>
<p>The list of possible NetDB roles that should be considered sufficient to grant access is not currently configurable.</p> <h2>SEE ALSO</h2>
<p><b>Net::Remctl</b>(3), <b>Wallet::ACL</b>(3), <b>Wallet::ACL::Base</b>(3), <b>Wallet::Config</b>(3), <b>wallet-backend</b>(8)</p>
<p>NetDB is a free software system for managing DNS, DHCP, and related machine information for large organizations. For more information on NetDB, see &lt;https://web.stanford.edu/group/networking/netdb/&gt;.</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
