---
title: "Wallet::Kadmin::MIT(3)"
name: "wallet-kadmin-mit"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-kadmin-mit/"
description: "Wallet::Kadmin::MIT – Wallet Kerberos administration API for MIT"
---

<p>Wallet::Kadmin::MIT – Wallet Kerberos administration API for MIT</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kadmin = Wallet::Kadmin::MIT-&gt;new;
    $kadmin-&gt;create ('host/foo.example.com');
    my $data = $kadmin-&gt;keytab_rekey ('host/foo.example.com',
                                      'aes256-cts-hmac-sha1-96');
    $data = $kadmin-&gt;keytab ('host/foo.example.com');
    my $exists = $kadmin-&gt;exists ('host/oldshell.example.com');
    $kadmin-&gt;destroy ('host/oldshell.example.com') if $exists;</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Kadmin::MIT implements the Wallet::Kadmin API for MIT Kerberos, providing an interface to create and delete principals and create keytabs. It provides the API documented in Wallet::Kadmin for an MIT Kerberos KDC.</p>
<p>MIT Kerberos does not provide any method via the kadmin network protocol to retrieve a keytab for a principal without rekeying it, so the <b>keytab()</b> method (as opposed to <b>keytab_rekey()</b>, which rekeys the principal) is implemented using a remctl backend. For that method (used for unchanging keytab objects) to work, the necessary wallet configuration and remctl interface on the KDC must be set up.</p>
<p>To use this class, several configuration parameters must be set. See &quot;KEYTAB OBJECT CONFIGURATION&quot; in Wallet::Config for details.</p> <h2>FILES</h2>
<dl> 
<dt>KEYTAB_TMP/keytab.&lt;pid&gt;</dt> 
<dd>The keytab is created in this file and then read into memory. KEYTAB_TMP is set in the wallet configuration, and &lt;pid&gt; is the process ID of the current process. The file is unlinked after being read.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Currently, this implementation calls an external <b>kadmin</b> program rather than using a native Perl module and therefore requires <b>kadmin</b> be installed and parses its output. It may miss some error conditions if the output of <b>kadmin</b> ever changes.</p> <h2>SEE ALSO</h2>
<p><b>kadmin</b>(8), <b>Wallet::Config</b>(3), <b>Wallet::Kadmin</b>(3), <b>Wallet::Object::Keytab</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt; and Jon Robertson &lt;jonrober@stanford.edu&gt;.</p>
