---
title: "Wallet::ACL::Base(3)"
name: "wallet-acl-base"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl-base/"
description: "Wallet::ACL::Base – Generic parent class for wallet ACL verifiers"
---

<p>Wallet::ACL::Base – Generic parent class for wallet ACL verifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    package Wallet::ACL::Simple
    @ISA = qw(Wallet::ACL::Base);
    sub check {
        my ($self, $principal, $acl) = @_;
        return ($principal eq $acl) ? 1 : 0;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL::Base is the generic parent class for wallet ACL verifiers. It provides default functions and behavior and all ACL verifiers should inherit from it. It is not used directly.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new ACL verifier. The generic function provided here just creates and blesses an object.</dd> 
<dt>syntax_check(PRINCIPAL, ACL)</dt> 
<dd>This method should be overridden by any child classes that want to implement validating the name of an ACL before creation. The default implementation allows any name for an ACL.</dd> 
<dt>check(PRINCIPAL, ACL, TYPE, NAME)</dt> 
<dd>This method should always be overridden by child classes. The default implementation just declines all access. TYPE and NAME are the type and name of the object being accessed, which may be used by some ACL schemes or may be ignored.</dd> 
<dt>error([ERROR ...])</dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method. <p>For the convenience of child classes, this method can also be called with one or more error strings. If so, those strings are concatenated together, trailing newlines are removed, any text of the form &quot; at \S+ line \d+\.?&quot; at the end of the message is stripped off, and the result is stored as the error. Only child classes should call this method with an error string.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::ACL</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
