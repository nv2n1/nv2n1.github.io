---
title: "Wallet::ACL::Nested(3)"
name: "wallet-acl-nested"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-nested/"
description: "Wallet::ACL::Nested – Wallet ACL verifier to check another ACL"
---

<p>Wallet::ACL::Nested – Wallet ACL verifier to check another ACL</p> <h2>SYNOPSIS</h2>
<pre><code>    my $verifier = Wallet::ACL::Nested-&gt;new;
    my $status = $verifier-&gt;check ($principal, $acl);
    if (not defined $status) {
        die "Something failed: ", $verifier-&gt;error, "\n";
    } elsif ($status) {
        print "Access granted\n";
    } else {
        print "Access denied\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::Nested checks whether the principal is permitted by another named ACL and, if so, returns success. It is used to nest one ACL inside another.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier.</dd> 
<dt>check(PRINCIPAL, ACL)</dt> 
<dd>Returns true if PRINCIPAL is granted access according to the nested ACL, specified by name. Returns false if it is not, and undef on error.</dd> 
<dt>error([ERROR ...])</dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method. The returned errors will generally come from the nested child ACL.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::ACL</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Jon Robertson &lt;jonrober@stanford.edu&gt;</p>
