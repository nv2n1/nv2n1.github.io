---

title: "ospcat(1)"
name: "ospcat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ospcat/"
description: "ospcat – SGML print catalog"
---

<p>ospcat – SGML print catalog</p> <h2>SYNOPSIS</h2>
<pre><code>ospcat [-b name] [--bctf=name] [-C] [--catalogs] [-c sysid] [--catalog=sysid] [-f] [--error-file=file] [-D directory] [--directory=directory] [-R] [--restricted] [-v] [-h] [--help] [-P literal] [--public-id=literal] [-S literal] [--system_id=literal] [-p name] [--parameter-entity=name] [-d name] [--doctype=name] [-l name] [--linktype=name] [-e name] [--entity=name] [-n name] [--notation=name] [-s name] [--declaration=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>ospcat</b> prints effective system identifiers found in the catalogs on the standard output. It doesn't check that the system identifiers correspond to actual files. The return value is 0 if the last system identifier was successfully created and 1 otherwise.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<p><b>-b </b><b></b><i>name</i>, <b>--bctf=</b><b></b><i>name</i></p>
<p>Use bctf <i>name</i> for output.</p>
<p><b>-f </b><b></b><i>file</i>, <b>--error-file=</b><b></b><i>file</i></p>
<p>Append error messages to file <i>file</i>.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display the program version.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show this help text.</p>
<p><b>-c </b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Use catalog <i>sysid</i>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>Arguments are catalogs, use DOCUMENT entry.</p>
<p><b>-D </b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search files in directory <i>directory</i>.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>Restrict file reading (for use in Web apps).</p>
<p><b>-P </b><b></b><i>literal</i>, <b>--public-id=</b><b></b><i>literal</i></p>
<p>Print the effective system id for the public id <i>literal</i>.</p>
<p><b>-S </b><b></b><i>literal</i>, <b>--system-id=</b><b></b><i>literal</i></p>
<p>Print the effective system id for system id <i>literal</i>.</p>
<p><b>-p </b><b></b><i>name</i>, <b>--parameter-entity=</b><b></b><i>name</i></p>
<p>Print the effective system id for parameter entity <i>name</i>.</p>
<p><b>-d </b><b></b><i>name</i>, <b>--doctype=</b><b></b><i>name</i></p>
<p>Print the effective system id for the doctype <i>name</i>.</p>
<p><b>-l </b><b></b><i>name</i>, <b>--linktype=</b><b></b><i>name</i></p>
<p>Print the effective system id for the linktype <i>name</i>.</p>
<p><b>-e </b><b></b><i>name</i>, <b>--entity=</b><b></b><i>name</i></p>
<p>Print the effective system id for entity <i>name</i>.</p>
<p><b>-n </b><b></b><i>name</i>, <b>--notation=</b><b></b><i>name</i></p>
<p>Print the effective system id for notation <i>name</i>.</p>
<p><b>-s </b><b></b><i>name</i>, <b>--declaration=</b><b></b><i>name</i></p>
<p>Print the effective system id for the SGML declaration for doctype <i>name</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>, <b><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</b>, <b><a href="/docs/linux/man/1-osgmlnorm/">osgmlnorm</a>(1)</b>, <b><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</b></p> <h2>AUTHOR</h2>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
