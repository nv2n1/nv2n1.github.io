---

title: "ospent(1)"
name: "ospent"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ospent/"
description: "ospent – Concatenates entities in an SGML/XML document"
---

<p> ospent &#8211; Concatenates entities in an SGML/XML document </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>ospent</code> [<code>-ChnrRv</code>] [<code>-b</code><i>bctf</i>] [<code>-c</code><i>sysid</i>] [<code>-f</code><i>file</i>] [<code>-D</code><i>directory</i>] [<i>sysid</i>&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>ospent</code> (OpenSP print entity) prints the concatenation of the entities with system identifiers</p>
<dl>
<dd>on the standard output.</dd></dl>
<p> The following options are available: </p>
<p> <code>-b</code><i>bctf</i>, <code>--bctf=</code><i>bctf</i></p>
<dl>
<dd> Use the BCTF with name <i>bctf</i> for output.</dd></dl>
<p> <code>-c</code><i>sysid</i>, <code>--catalog=</code><i>sysid</i></p>
<dl>
<dd> Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is <i>sysid</i>.</dd></dl>
<p> <code>-C</code>, <code>--catalogs</code></p>
<dl>
<dd> This has the same effect as in <code><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</code>.</dd></dl>
<p> <code>-D</code><i>directory</i>, <code>--directory=</code><i>directory</i></p>
<dl>
<dd> Search directory for files specified in system identifiers. This has the same effect as in <code><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</code>.</dd></dl>
<p> <code>-f</code><i>file</i>, <code>--error-file=</code><i>file</i></p>
<dl>
<dd> Redirect error messages to <i>file</i>.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Display a help text and exit.</dd></dl>
<p> <code>-n</code>, <code>--non-sgml</code></p>
<dl>
<dd> The entity is a non-SGML data entity. This option forces the octets in the storage objects comprising the entity to be copied exactly without any of the conversions that are done for text entities. Implies <code>-r</code>.</dd></dl>
<p> <code>-r</code>, <code>--raw</code></p>
<dl>
<dd> Raw output. Don&#8217;t perform any conversion on RSs and REs when printing the entity. The entity would typically have the storage manager attribute records=asis.</dd></dl>
<p> <code>-R</code>, <code>--restricted</code></p>
<dl>
<dd> This has the same effect as in <code><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</code>.</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Print the version number.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</code>, <code><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</code>, <code>onsgmlnorm(1)</code>, <code><a href="/docs/linux/man/1-osx/">osx</a>(1)</code></p>
<h2>AUTHORS</h2>
<p> <code>James Clark</code></p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Ian Castle</code> &lt;ian.castle [at] openjade.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
