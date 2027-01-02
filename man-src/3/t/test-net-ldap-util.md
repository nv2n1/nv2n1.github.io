---
title: "Test::Net::LDAP::Util(3)"
name: "test-net-ldap-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-net-ldap-util/"
description: "Test::Net::LDAP::Util – Testing utilities for Test::Net::LDAP"
---

<p>Test::Net::LDAP::Util – Testing utilities for Test::Net::LDAP</p> <h2>EXPORT</h2>
<p>The following subroutines are exported on demand.</p>

<pre>    use Test::Net::LDAP::Util qw(
        ldap_result_ok
        ldap_result_is
        ldap_mockify
        ldap_dn_is
    );
</pre>
<p>All the subroutines are exported if &quot;:all&quot; is specified.</p>

<pre>    use Test::Net::LDAP::Util ':all';
</pre> <h2>SUBROUTINES</h2> <h3>ldap_result_ok</h3>
<pre>    ldap_result_ok($mesg, $name);
</pre>
<p>Tests the result of an LDAP operation to see if the code is &quot;LDAP_SUCCESS&quot;.</p>
<p>$mesg is either a Net::LDAP::Message object returned by LDAP operation methods or a result code.</p>
<p>$name is the optional test name.</p> <h3>ldap_result_is</h3>
<pre>    ldap_result_is($mesg, $expect, $name);
</pre>
<p>Tests the result of an LDAP operation to see if the code is equal to $expect.</p>
<p>The values of $mesg and $expect are either a Net::LDAP::Message object returned by LDAP operation methods or a result code.</p>
<p>$name is the optional test name.</p> <h3>ldap_mockify</h3>
<pre>    ldap_mockify {
        # CODE
    };
</pre>
<p>Inside the code block (recursively), all the occurrences of &quot;Net::LDAP::new&quot; are replaced by &quot;Test::Net::LDAP::Mock::new&quot;.</p>
<p>Subclasses of &quot;Net::LDAP&quot; are also mockified. &quot;Test::Net::LDAP::Mock&quot; is inserted into @ISA of each subclass, only within the context of &quot;ldap_mockify&quot;.</p>
<p>See Test::Net::LDAP::Mock for more details.</p> <h3>ldap_dn_is</h3>
<pre>    ldap_dn_is($actual_dn, $expect_dn, $name);
</pre>
<p>Tests equality of two DNs that are not necessarily canonicalized.</p>
<p>The comparison is case-insensitive.</p>
