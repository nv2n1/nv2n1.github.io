---
title: "Authen::Krb5::KeytabEntry(3)"
name: "authen-krb5-keytabentry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-krb5-keytabentry/"
description: "Authen::Krb5::KeytabEntry – Entry in a Kerberos Keytab"
---

<p>Authen::Krb5::KeytabEntry – Entry in a Kerberos Keytab</p> <h2>VERSION</h2>
<p>version 1.906</p> <h2>METHODS</h2> <h3>&quot;new(principal, kvno, keyblock)&quot;</h3>
<p>Create a new Authen::Krb5::KeytabEntry object from an Authen::Krb5::Principal object, a key version number, and an Authen::Krb5::Keyblock object.</p> <h3>&quot;principal&quot;</h3>
<p>An Authen::Krb5::Principal object representing the principal contained in the entry.</p> <h3>&quot;timestamp&quot;</h3>
<p>The timestamp of the entry.</p> <h3>&quot;kvno&quot;</h3>
<p>The key version number of the key contained in the entry.</p> <h3>&quot;key&quot;</h3>
<p>An Authen::Krb5::Keyblock object representing a copy of the keyblock contained in the entry.</p> <h2>AUTHOR</h2>
<p>Jeff Horwitz &lt;jeff@smashing.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Jeff Horwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
