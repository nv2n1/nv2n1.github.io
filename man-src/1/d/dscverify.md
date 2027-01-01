---
title: "dscverify(1)"
name: "dscverify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dscverify/"
description: "dscverify – verify the validity of a Debian package"
---

<p>dscverify – verify the validity of a Debian package</p> <h2>SYNOPSIS</h2>
<pre><code>dscverify [--keyring keyring] ... changes_or_buildinfo_or_dsc_filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dscverify</b> checks that the GPG signatures on the given <i>.changes</i>, <i>.buildinfo</i> or <i>.dsc</i> files are good signatures made by keys in the current Debian keyrings, found in the <i>debian-keyring</i> and <i>debian-tag2upload-keyring</i> packages. (Additional keyrings can be specified using the <b>--keyring</b> option any number of times.) It then checks that the other files listed in the <i>.changes</i>, <i>.buildinfo</i> or <i>.dsc</i> files have the correct sizes and checksums (MD5 plus SHA1 and SHA256 if the latter are present). The exit status is 0 if there are no problems and non-zero otherwise.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--keyring</b><i> </i><b><i>keyring</i></b></dt> 
<dd>Add <i>keyring</i> to the list of keyrings to be used.</dd> 
<dt><b>--no-default-keyrings</b></dt> 
<dd>Do not use the default set of keyrings.</dd> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--nosigcheck</b>, <b>--no-sig-check</b>, <b>-u</b></dt> 
<dd>Skip the signature verification step. That is, only verify the sizes and checksums of the files listed in the <i>.changes</i>, <i>.buildinfo</i> or <i>.dsc</i> files.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Do not suppress GPG output.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display a help message and exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information and exit successfully.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. Environment variable settings are ignored for this purpose. If the first command line option given is <b>--noconf</b> or <b>--no-conf</b>, then these files will not be read. The currently recognised variable is:</p>
<dl> 
<dt><b>DSCVERIFY_KEYRINGS</b></dt> 
<dd>This is a colon-separated list of extra keyrings to use in addition to any specified on the command line.</dd>
</dl> <h2>KEYRING</h2>
<p>Please note that the keyring provided by the debian-keyring package can be slightly out of date. The latest version can be obtained with rsync, as documented in the README that comes with debian-keyring. If you sync the keyring to a non-standard location (see below), you can use the possibilities to specify extra keyrings, by either using the above mentioned configuration option or the --keyring option.</p>
<p>Below is an example for an alias:</p>
<p>alias dscverify='dscverify --keyring ~/.gnupg/pubring.gpg'</p> <h2>STANDARD KEYRING LOCATIONS</h2>
<p>By default dscverify searches for the debian-keyring in the following locations:</p>
<p>- ~/.gnupg/trustedkeys.gpg</p>
<p>- /srv/keyring.debian.org/keyrings/debian-keyring.gpg</p>
<p>- /usr/share/keyrings/debian-keyring.gpg</p>
<p>- /usr/share/keyrings/debian-tag2upload.pgp</p>
<p>- /usr/share/keyrings/debian-maintainers.gpg</p>
<p>- /usr/share/keyrings/debian-nonupload.gpg</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>devscripts.conf</b>(5)</p>
 <h2>AUTHOR</h2>
<p><b>dscverify</b> was written by Roderick Schertler &lt;roderick@argon.org&gt; and posted on the debian-devel@lists.debian.org mailing list, with several modifications by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
