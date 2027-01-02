---
title: "debsigs(1)"
name: "debsigs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsigs/"
description: "debsigs – process signatures in .deb packages"
---

<p>debsigs – process signatures in .deb packages</p> <h2>SYNOPSIS</h2>
<p>debsigs --list|-l [-v] file [file...]</p><p>debsigs --sign=type [--default-key=keyID] [-v] file [file...]</p><p>debsigs --verify|--check|-c file [file...]</p><p>debsigs --delete=type file [file...]</p><h2>DESCRIPTION</h2>
<p><i>debsigs</i> is used to manipulate the cryptographic signatures stored inside a .deb file. It is not used to verify those signatures; for that purpose, see <b>debsig-verify</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b> or <b>-l</b> or <b>-t</b></dt> 
<dd>Lists the signatures found in the specified file.</dd> 
<dt><b>--sign=type</b></dt> 
<dd>Creates a new signature of the type specified in the given file. The signature will be created using the default key for your GPG keyring. See &quot;SIGNATURE TYPES&quot; below for possible values of the &quot;type&quot; field.</dd> 
<dt><b>--default-key=keyID</b></dt> 
<dd>Uses a key other than the default for signing the package.</dd> 
<dt><b>--secret-keyring=file</b> or <b>-K file</b></dt> 
<dd>Uses a keyring other than the default for signing the package. This option is passed along to GPG verbatim; see the discussion in the <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) manpage for information on how to specify the keyring file.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays verbose output.</dd> 
<dt><b>--verify</b> or <b>--check</b> or <b>-c</b></dt> 
<dd>Invokes debsig-verify to check the validity of the signature on this package.</dd> 
<dt><b>--delete=type</b></dt> 
<dd>Deletes the signature of the specified type from the package.</dd>
</dl> <h2>SIGNATURE TYPES</h2>
<p>A Debian package may carry different types of signatures. The most commonly-used ones are:</p>
<ul> <li>&quot;origin&quot; <p>The official signature of the organization which distributes the package, usually the Debian Project or a GNU/Linux distribution derived from it. This signature may be added automatically.</p> </li> <li>&quot;maint&quot; <p>The signature of the maintainer of the Debian package. This signature should be added by the maintainer before uploading the package.</p> </li> <li>&quot;archive&quot; <p>An automatically-added signature renewed periodically to ensure that a package downloaded from an online archive is indeed the latest version distributed by the organization.</p> </li>
</ul>
<p>See the <i>/usr/share/doc/debsigs/signing-policy.txt</i> file for more information and rationale for the different signature types.</p> <h2>FUTURE DIRECTIONS</h2>
<p>It would be nice to have a command-line option to change the command used for signing, instead of hard-coding &quot;gpg&quot;.</p> <h2>AUTHOR</h2>
<p>John Goerzen &lt;jgoerzen@progenylinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>debsig-verify</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
