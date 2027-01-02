---
title: "Wallet::Policy::Stanford(3)"
name: "wallet-policy-stanford"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-policy-stanford/"
description: "Wallet::Policy::Stanford – Stanford's wallet naming and ownership policy"
---

<p>Wallet::Policy::Stanford – Stanford's wallet naming and ownership policy</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wallet::Policy::Stanford;
    my ($type, $name, $user) = @_;
    my $error = valid_name($type, $name, $user);
    my ($name, @acl) = default_owner($type, $name);</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Policy::Stanford implements Stanford's wallet naming and ownership policy as described in <i>docs/stanford-naming</i> in the wallet distribution. It is primarily intended as an example for other sites, but it is used at Stanford to implement that policy.</p>
<p>This module provides the <b>default_owner()</b> and <b>verify_name()</b> functions that are part of the wallet configuration interface (as documented in Wallet::Config). They can be imported directly into a wallet configuration file from this module or wrapped to apply additional rules.</p> <h2>SEE ALSO</h2>
<p><b>Wallet::Config</b>(3)</p>
<p>The Stanford policy &lt;https://www.eyrie.org/~eagle/software/wallet/naming.html&gt; implemented by this module.</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
