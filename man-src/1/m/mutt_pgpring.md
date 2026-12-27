---
title: "mutt_pgpring(1)"
name: "mutt_pgpring"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutt_pgpring/"
description: "mutt_pgpring – Mutt key ring dumper"
---

<p>mutt_pgpring – Mutt key ring dumper</p>
 <h2>SYNTAX</h2>
<p><b>mutt_pgpring</b> [ <b>-k</b> <i>keyring</i> ] [ <b>-2</b> | <b>-5</b> ] [ <b>-s</b> ] [ <b>-S</b> ] [ <b>-f</b> ]</p>
 <h2>DESCRIPTION</h2>
<p>mutt_pgpring is a key ring dumper. It extracts information from PGP's binary key ring and emits it in an (almost) readable output format understood by mutt's key selection routines. This output format mimics the one used by the GNU Privacy Guard (GPG).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b><i> keyring</i></dt> 
<dd>Dump the contents of the specified keyring.</dd> 
<dt><b>-2</b></dt> 
<dd>Use the default keyring for PGP 2.x.</dd> 
<dt><b>-5</b></dt> 
<dd>Use the default keyring for PGP 5.</dd> 
<dt><b>-s</b></dt> 
<dd>Dump the secret keyring.</dd> 
<dt><b>-S</b></dt> 
<dd>Dump signatures.</dd> 
<dt><b>-f</b></dt> 
<dd>Dump fingerprints.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Full path of the user's home directory.</dd> 
<dt>PGPPATH</dt> 
<dd>Directory in which the user's PGP public keyring can be found.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Roessler &lt;roessler@does-not-exist.org&gt;</p>
