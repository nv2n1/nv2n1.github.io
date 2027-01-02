---
title: "Authen::Krb5::Ccache(3)"
name: "authen-krb5-ccache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-krb5-ccache/"
description: "Authen::Krb5::Ccache – Kerberos 5 credentials cache object."
---

<p>Authen::Krb5::Ccache – Kerberos 5 credentials cache object.</p> <h2>VERSION</h2>
<p>version 1.906</p> <h2>METHODS</h2> <h3>initialize(p)</h3>
<p>Creates/refreshes a credentials cache for the primary principal 'p'. If the cache already exists, its contents are destroyed.</p> <h3>store_cred(creds)</h3>
<p>Stores the given credentials, which should be an Authen::Krb5::Creds object as returned from <b>get_init_creds_password()</b> or <b>get_init_creds_keytab()</b>, in the cache.</p> <h3>&quot;get_name&quot;</h3>
<p>Returns the name of the credentials cache.</p> <h3>&quot;get_principal&quot;</h3>
<p>Returns the primary principal of the credentials cache.</p> <h3>&quot;destroy&quot;</h3>
<p>Destroys the credentials cache and releases all resources it used.</p> <h3>start_seq_get()</h3>
<p>Returns a cursor that can be passed to <b><i>next_cred()</i></b><i></i> to read in turn every credential in the cache.</p> <h3>next_cred(cursor)</h3>
<p>Returns the next credential in the cache as an Authen::Krb5::Creds object.</p> <h3>end_seq_get(cursor)</h3>
<p>Perform cleanup opreations after <b><i>next_cred()</i></b><i></i> and invalidates <i>cursor</i>.</p> <h2>AUTHOR</h2>
<p>Jeff Horwitz &lt;jeff@smashing.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Jeff Horwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
