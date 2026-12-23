---

title: "migrate-pubring-from-classic-gpg(1)"
name: "migrate-pubring-from-classic-gpg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-migrate-pubring-from-classic-gpg/"
description: "migrate-pubring-from-classic-gpg – Migrate a public keyring from \"classic\" to \"modern\" GnuPG"
---

<p>migrate-pubring-from-classic-gpg – Migrate a public keyring from &quot;classic&quot; to &quot;modern&quot; GnuPG</p>
 <h2>SYNOPSIS</h2>
<pre><code>migrate-pubring-from-classic-gpg [ GPGHOMEDIR |
    --default ]</code></pre><h2>DESCRIPTION</h2>
<p><b>migrate-pubring-from-classic-gpg</b> migrates the public keyring in GnuPG home directory GPGHOMEDIR from the &quot;classic&quot; keyring format (pubring.gpg) to the &quot;modern&quot; keybox format using GnuPG versions 2.1 or 2.2 (pubring.kbx).</p>
<p>Specifying <b>--default</b> selects the standard GnuPG home directory (looking at $GNUPGHOME first, and falling back to ~/.gnupg if unset).</p>
 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>, <b>--usage</b> Output a short usage information.</p>
 <h2>DIAGNOSTICS</h2>
<p>The program sends quite a bit of text (perhaps too much) to stderr.</p>
<p>During a migration, the tool backs up several pieces of data in a timestamped subdirectory of the GPGHOMEDIR.</p>
 <h2>LIMITATIONS</h2>
<p>The keybox format rejects a number of OpenPGP certificates that the &quot;classic&quot; keyring format used to accept. These filters are defensive, since the certificates rejected are unsafe – either cryptographically unsound, or dangerously non-performant. This means that some migrations may produce warning messages about the migration being incomplete. This is generally a good thing!</p>
<p>Known limitations:</p>
<p><b>Flooded certificates</b></p>
<p>Some OpenPGP certificates have been flooded with bogus certifications as part of an attack on the SKS keyserver network (see
<br/>
https://tools.ietf.org/html/draft-dkg-openpgp-abuse-resistant-keystore-03#section-2.1).</p><p>The keybox format rejects import of any OpenPGP certificate larger than 5 MiB. As of GnuPG 2.2.17, if gpg encounters such a flooded certificate will retry the import while stripping all third-party certifications (see &quot;self-sigs-only&quot; in <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)).</p>
<p>The typical error message when migrating a keyring with a flooded certificate will be something like:</p>
 <p>error writing keyring 'pubring.kbx': Provided object is too large</p>
<p><b>OpenPGPv3 public keys (a.k.a. PGP-2 keys)</b></p>
<p>Modern OpenPGP implementations use so-called &quot;OpenPGP v4&quot; public keys. Older versions of the public key format have serious known problems. See
<br/>
https://tools.ietf.org/html/rfc4880#section-5.5.2 for more details about and reasons for v3 key deprecation.</p><p>The keybox format skips v3 keys entirely during migration, and GnuPG will produce a message like:</p>
 <p>skipped PGP-2 keys: 1</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>GNUPGHOME</b> Selects the GnuPG home directory when set and --default is given.</p>
<p><b>GPG</b> The name of the <b>gpg</b> executable (defaults to <b>gpg</b> ).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2016 Daniel Kahn Gillmor for the Debian project. Please report bugs via the Debian BTS.</p>
