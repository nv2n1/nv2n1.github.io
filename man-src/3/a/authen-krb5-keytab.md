---
title: "Authen::Krb5::Keytab(3)"
name: "authen-krb5-keytab"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-krb5-keytab/"
description: "Authen::Krb5::Keytab – A Kerberos 5 keytab"
---

<p>Authen::Krb5::Keytab – A Kerberos 5 keytab</p> <h2>VERSION</h2>
<p>version 1.906</p> <h2>METHODS</h2> <h3>add_entry(entry)</h3>
<p>Adds <i>entry</i> to the keytab.</p> <h3>remove_entry(entry)</h3>
<p>Removes <i>entry</i> from the keytab.</p> <h3>get_name()</h3>
<p>Returns the name of the keytab.</p> <h3>&quot;get_entry(principal[, kvno, enctype])&quot;</h3>
<p>Returns an Authen::Krb5::KeytabEntry object representing an entry in the keytab matching <i>principal</i> and optionally <i>kvno</i> and <i>enctype</i>.</p> <h3>start_seq_get()</h3>
<p>Returns a cursor that can be passed to &lt;<b><i>next_entry()</i></b><i></i> to read in turn every key in the keytab.</p> <h3>next_entry(cursor)</h3>
<p>Returns the next entry in the keytab as an Authen::Krb5::KeytabEntry object.</p> <h3>end_seq_get(cursor)</h3>
<p>Perform cleanup opreations after <b><i>next_entry()</i></b><i></i> and invalidates <i>cursor</i>.</p> <h2>AUTHOR</h2>
<p>Jeff Horwitz &lt;jeff@smashing.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Jeff Horwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
