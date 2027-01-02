---
title: "Wallet::Kadmin::Heimdal(3)"
name: "wallet-kadmin-heimdal"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-kadmin-heimdal/"
description: "Wallet::Kadmin::Heimdal – Wallet Kerberos administration API for Heimdal"
---

<p>Wallet::Kadmin::Heimdal – Wallet Kerberos administration API for Heimdal</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kadmin = Wallet::Kadmin::Heimdal-&gt;new;
    $kadmin-&gt;create ('host/foo.example.com');
    $kadmin-&gt;keytab_rekey ('host/foo.example.com', 'keytab',
                           'aes256-cts-hmac-sha1-96');
    my $data = $kadmin-&gt;keytab ('host/foo.example.com');
    my $exists = $kadmin-&gt;exists ('host/oldshell.example.com');
    $kadmin-&gt;destroy ('host/oldshell.example.com') if $exists;</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Kadmin::Heimdal implements the Wallet::Kadmin API for Heimdal, providing an interface to create and delete principals and create keytabs. It provides the API documented in Wallet::Kadmin for a Heimdal KDC.</p>
<p>To use this class, several configuration parameters must be set. See &quot;KEYTAB OBJECT CONFIGURATION&quot; in Wallet::Config for details.</p> <h2>FILES</h2>
<dl> 
<dt>KEYTAB_TMP/keytab.&lt;pid&gt;</dt> 
<dd>The keytab is created in this file and then read into memory. KEYTAB_TMP is set in the wallet configuration, and &lt;pid&gt; is the process ID of the current process. The file is unlinked after being read.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kadmin</b>(8), <b>Wallet::Config</b>(3), <b>Wallet::Kadmin</b>(3), <b>Wallet::Object::Keytab</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt; and Jon Robertson &lt;jonrober@stanford.edu&gt;.</p>
