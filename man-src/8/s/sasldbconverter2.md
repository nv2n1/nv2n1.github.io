---
title: "sasldbconverter2(8)"
name: "sasldbconverter2"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sasldbconverter2/"
description: "sasldbconverter2 – Convert sasldb file into the new format"
---

<p>sasldbconverter2 – Convert sasldb file into the new format</p> <h2>SYNOPSIS</h2>
<pre><code>sasldbconverter2 [old_sasldb_file [new_sasldb_file]]</code></pre><h2>DESCRIPTION</h2>
<p><i>sasldbconverter2</i> takes the sasldb file specified on the command line and convert it to a new sasldb file in the default location (usually /etc/sasldb2). It is STRONGLY RECOMMENDED that you backup sasldb before allowing this program to run.</p>  <h2>KNOWN BUGS</h2>
<p>This only works for sasldb files that use the gdbm library.</p> <h2>SEE ALSO</h2>
<p>rfc4422 - Simple Authentication and Security Layer (SASL)</p>
