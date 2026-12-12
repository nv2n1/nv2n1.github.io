---

title: "ospcat(1)"
name: "ospcat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ospcat/"
description: "ospcat – SGML print catalog"
---

<p> ospcat &#8211; SGML print catalog </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>ospcat</code> [<code>-b&nbsp;</code><i>name</i>] [<code>--bctf=</code><i>name</i>] [<code>-C</code>] [<code>--catalogs</code>] [<code>-c&nbsp;</code><i>sysid</i>] [<code>--catalog=</code><i>sysid</i>] [<code>-f</code>] [<code>--error-file=</code><i>file</i>] [<code>-D&nbsp;</code><i>directory</i>] [<code>--directory=</code><i>directory</i>] [<code>-R</code>] [<code>--restricted</code>] [<code>-v</code>] [<code>-h</code>] [<code>--help</code>] [<code>-P&nbsp;</code><i>literal</i>] [<code>--public-id=</code><i>literal</i>] [<code>-S&nbsp;</code><i>literal</i>] [<code>--system_id=</code><i>literal</i>] [<code>-p&nbsp;</code><i>name</i>] [<code>--parameter-entity=</code><i>name</i>] [<code>-d&nbsp;</code><i>name</i>] [<code>--doctype=</code><i>name</i>] [<code>-l&nbsp;</code><i>name</i>] [<code>--linktype=</code><i>name</i>] [<code>-e&nbsp;</code><i>name</i>] [<code>--entity=</code><i>name</i>] [<code>-n&nbsp;</code><i>name</i>] [<code>--notation=</code><i>name</i>] [<code>-s&nbsp;</code><i>name</i>] [<code>--declaration=</code><i>name</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>ospcat</code></p>
<dd>prints effective system identifiers found in the catalogs on the standard output. It doesn&#8217;t check that the system identifiers correspond to actual files. The return value is 0 if the last system identifier was successfully created and 1 otherwise.</dd>
<h2>OPTIONS</h2>
<p> The following options are available: </p>
<p> <code>-b </code><i>name</i>, <code>--bctf=</code><i>name</i></p>
<dl>
<dd> Use bctf <i>name</i> for output.</dd></dl>
<p> <code>-f </code><i>file</i>, <code>--error-file=</code><i>file</i></p>
<dl>
<dd> Append error messages to file <i>file</i>.</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Display the program version.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show this help text.</dd></dl>
<p> <code>-c </code><i>sysid</i>, <code>--catalog=</code><i>sysid</i></p>
<dl>
<dd> Use catalog <i>sysid</i>.</dd></dl>
<p> <code>-C</code>, <code>--catalogs</code></p>
<dl>
<dd> Arguments are catalogs, use DOCUMENT entry.</dd></dl>
<p> <code>-D </code><i>directory</i>, <code>--directory=</code><i>directory</i></p>
<dl>
<dd> Search files in directory <i>directory</i>.</dd></dl>
<p> <code>-R</code>, <code>--restricted</code></p>
<dl>
<dd> Restrict file reading (for use in Web apps).</dd></dl>
<p> <code>-P </code><i>literal</i>, <code>--public-id=</code><i>literal</i></p>
<dl>
<dd> Print the effective system id for the public id <i>literal</i>.</dd></dl>
<p> <code>-S </code><i>literal</i>, <code>--system-id=</code><i>literal</i></p>
<dl>
<dd> Print the effective system id for system id <i>literal</i>.</dd></dl>
<p> <code>-p </code><i>name</i>, <code>--parameter-entity=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for parameter entity <i>name</i>.</dd></dl>
<p> <code>-d </code><i>name</i>, <code>--doctype=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for the doctype <i>name</i>.</dd></dl>
<p> <code>-l </code><i>name</i>, <code>--linktype=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for the linktype <i>name</i>.</dd></dl>
<p> <code>-e </code><i>name</i>, <code>--entity=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for entity <i>name</i>.</dd></dl>
<p> <code>-n </code><i>name</i>, <code>--notation=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for notation <i>name</i>.</dd></dl>
<p> <code>-s </code><i>name</i>, <code>--declaration=</code><i>name</i></p>
<dl>
<dd> Print the effective system id for the SGML declaration for doctype <i>name</i>.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</code>, <code><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</code>, <code>onsgmlnorm(1)</code>, <code><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</code></p>
<h2>AUTHOR</h2>
<p> <code>Ian Castle</code> &lt;ian.castle [at] openjade.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
