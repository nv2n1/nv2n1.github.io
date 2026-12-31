---

title: "ospent(1)"
name: "ospent"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ospent/"
description: "ospent – Concatenates entities in an SGML/XML document"
---

<p>ospent – Concatenates entities in an SGML/XML document</p> <h2>SYNOPSIS</h2>
<pre><code>ospent [-ChnrRv] [-bbctf] [-csysid] [-ffile] [-Ddirectory] [sysid...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ospent</b> (OpenSP print entity) prints the concatenation of the entities with system identifiers</p>
<p>on the standard output.</p>
<p>The following options are available:</p>
<p><b>-b</b><b></b><i>bctf</i>, <b>--bctf=</b><b></b><i>bctf</i></p>
<p>Use the BCTF with name <i>bctf</i> for output.</p>
<p><b>-c</b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is <i>sysid</i>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-D</b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search directory for files specified in system identifiers. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-f</b><b></b><i>file</i>, <b>--error-file=</b><b></b><i>file</i></p>
<p>Redirect error messages to <i>file</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a help text and exit.</p>
<p><b>-n</b>, <b>--non-sgml</b></p>
<p>The entity is a non-SGML data entity. This option forces the octets in the storage objects comprising the entity to be copied exactly without any of the conversions that are done for text entities. Implies <b>-r</b>.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Raw output. Don't perform any conversion on RSs and REs when printing the entity. The entity would typically have the storage manager attribute records=asis.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the version number.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>, <b><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</b>, <b><a href="/docs/linux/man/1-osgmlnorm/">osgmlnorm</a>(1)</b>, <b><a href="/docs/linux/man/1-osx/">osx</a>(1)</b></p> <h2>AUTHORS</h2>
<p><b>James Clark</b></p>
<p>Author.</p>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
