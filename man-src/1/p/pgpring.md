---

title: "pgpring(1)"
name: "pgpring"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpring/"
description: "pgpring – key ring dumper"
---

<p>pgpring – key ring dumper</p>
 <h2>SYNTAX</h2>
<p><b>pgpring</b> [ <b>-k</b> <i>keyring</i> | <b>-2</b> | <b>-5</b> ] [ <b>-s</b> ] [ <b>-S</b> ] [ <b>-e</b> ] [ <b>-E</b> ]</p>

 <h2>DESCRIPTION</h2>
<p><i>pgpring</i> is a key ring dumper. It extracts information from PGP's binary key ring and emits it in an (almost) readable output format understood by <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1) and <b>process_keys</b>(1). This output format mimics the one used by the GNU Privacy Guard (GPG).</p>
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
<dd>Include signatures.</dd> 
<dt><b>-e</b></dt> 
<dd>Exclude expired signatures.</dd> 
<dt><b>-E</b></dt> 
<dd>Exclude expired keys.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Roessler &lt;roessler@does-not-exist.org&gt;</p>
