---
title: "Authen::Krb5::Creds(3)"
name: "authen-krb5-creds"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-krb5-creds/"
description: "Authen::Krb5::Creds – Object representing a credential."
---

<p>Authen::Krb5::Creds – Object representing a credential.</p> <h2>VERSION</h2>
<p>version 1.906</p> <h2>METHODS</h2> <h3>starttime()</h3>
<p>Returns the starttime time property of the credential.</p> <h3>authtime()</h3>
<p>Returns the authtime time property of the credential.</p> <h3>endtime()</h3>
<p>Returns the endtime time property of the credential.</p> <h3>renew_till()</h3>
<p>Returns the renew_till time property of the credential.</p> <h3>server()</h3>
<p>Returns the name of the service principal the credential is for.</p> <h3>client()</h3>
<p>Returns the client principal name (will usually be identical for all credentials in a credential cache).</p> <h3>ticket()</h3>
<p>Returns the Authen::Krb5::Ticket for this credential.</p> <h3>keyblock()</h3>
<p>Returns the keyblock of the credential.</p> <h2>AUTHOR</h2>
<p>Jeff Horwitz &lt;jeff@smashing.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Jeff Horwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
