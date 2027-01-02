---
title: "Wallet::Kadmin::AD(3)"
name: "wallet-kadmin-ad"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-kadmin-ad/"
description: "Wallet::Kadmin::AD – Wallet Kerberos administration API for Active Directory"
---

<p>Wallet::Kadmin::AD – Wallet Kerberos administration API for Active Directory</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kadmin = Wallet::Kadmin::AD-&gt;new;
    $kadmin-&gt;create ('host/foo.example.com');
    my $data = $kadmin-&gt;keytab_rekey ('host/foo.example.com');
    $data = $kadmin-&gt;keytab ('host/foo.example.com');
    my $exists = $kadmin-&gt;exists ('host/oldshell.example.com');
    $kadmin-&gt;destroy ('host/oldshell.example.com') if $exists;</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Kadmin::AD implements the Wallet::Kadmin API for Active Directory Kerberos, providing an interface to create and delete principals and create keytabs. It provides the API documented in Wallet::Kadmin for an Active Directory Kerberos KDC.</p>
<p>AD Kerberos does not provide any method via msktutil to retrieve a keytab for a principal without rekeying it, so the <b>keytab()</b> method (as opposed to <b>keytab_rekey()</b>, which rekeys the principal) is implemented using a local keytab cache.</p>
<p>To use this class, several configuration parameters must be set. See &quot;KEYTAB OBJECT CONFIGURATION&quot; in Wallet::Config for details.</p> <h2>LIMITATIONS</h2>
<p>Currently, this implementation calls an external <b>msktutil</b> program rather than using a native Perl module and therefore requires <b>msktutil</b> be installed and parses its output.</p> <h2>SEE ALSO</h2>
<p>msktutil, <b>Wallet::Config</b>(3), <b>Wallet::Kadmin</b>(3), <b>Wallet::Object::Keytab</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHORS</h2>
<p>Bill MacAllister &lt;whm@dropbox.com&gt; and Russ Allbery &lt;eagle@eyrie.org&gt; and Jon Robertson &lt;jonrober@stanford.edu&gt;.</p>
