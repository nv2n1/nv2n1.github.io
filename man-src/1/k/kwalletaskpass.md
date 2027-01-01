---

title: "kwalletaskpass(1)"
name: "kwalletaskpass"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kwalletaskpass/"
description: "kwalletaskpass – kwallet-based pass-phrase dialog for use with OpenSSH"
---

<p><code>kwalletaskpass</code> – kwallet-based pass-phrase dialog for use with OpenSSH</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kwalletaskpass</code></td> <td>[<var>options</var>] <var>label</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kwalletaskpass</code> is a kwallet- and pinentry-based pass-phrase dialog for use with OpenSSH. It is intended to be called from the <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) program and not invoked directly.</p>
<p>If a passphrase is requested, <code>kwalletaskpass</code> works by first looking up the passphrase in the KWallet by means of <a href="/docs/linux/man/1-kwalletcli/">kwalletcli</a>(1); using it if found, then calling <a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1) to interactively retrieve an answer from the user via <code>pinentry</code> otherwise. If the user specifies a passphrase, <a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1) is run again to ask if the passphrase should be stored in the KWallet. Negative answers will be stored in the KWallet to avoid being asked each time. <code>kwalletaskpass</code> uses the KWallet folders <code>kwalletaskpass</code> and <code>kwalletaskpass-blacklist</code> with matching entry names.</p>
<p>If anything other than a key passphrase is requested, it is merely relayed to <a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1). Some requests are known to require a boolean answer and are relayed using the boolean query flag; all others are relayed using a PIN query. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) accepts either the literal word “yes” (case-insensitively matched) or an empty answer (both only when using the OK button) as confirmation.</p>
<p>There are currently no options.</p> <h2>RETURN VALUES</h2>
<p><code>kwalletaskpass</code> exits 0 on success, 1 if the user cancelled the dialogue, or &gt;1 if an error occurred.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>The X11 display to use for child processes. If this is unset or empty, <code>kwalletcli</code> will not be called.</dd> 
<dt><code>PINENTRY</code></dt> 
<dd>The <code>pinentry</code> program to use. The default is inherited from <a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kwalletcli/">kwalletcli</a>(1), <a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-askpass/">ssh-askpass</a>(1)</p> <h2>AUTHORS</h2>
<p><code>kwalletaskpass</code> was written by mirabilos ⟨m@mirbsd.org⟩ mostly for tarent solutions GmbH. The idea came from an askpass.C file found somewhere on the 'net, with no author information. Since it was licenced less freely, this is a rewrite from scratch; modular and with more functionality, too.</p>
