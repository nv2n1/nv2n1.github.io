---
title: "ostree-remote(1)"
name: "ostree-remote"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-remote/"
description: "ostree-remote – Control remote repository configuration"
---

<p>ostree-remote – Control remote repository configuration</p> <h2>SYNOPSIS</h2>
<p>ostree remote add [OPTIONS...] {NAME} {URL} [BRANCH...]</p><p>ostree remote delete {NAME}</p><p>ostree remote show-url {NAME}</p><p>ostree remote list [OPTIONS...] {NAME}</p><p>ostree remote gpg-import [OPTIONS...] {NAME} [KEY-ID...]</p><p>ostree remote gpg-list-keys {NAME}</p><p>ostree remote refs {NAME}</p><p>ostree remote summary [OPTIONS...] {NAME}</p><p>ostree remote add-cookie {NAME} {DOMAIN} {PATH} {COOKIE_NAME} {VALUE}</p><p>ostree remote delete-cookie {NAME} {DOMAIN} {PATH} {COOKIE_NAME}</p><p>ostree remote list-cookies {NAME}</p><h2>DESCRIPTION</h2>
<p>Changes remote repository configurations. The NAME refers to the name of the remote.</p>
<p>The BRANCH arguments to the <b>add</b> subcommand specifies the configured branches for the remote. See the branches section in <b>ostree.repo-config</b>(5) for more information.</p>
<p>The <b>gpg-import</b> subcommand can associate GPG keys to a specific remote repository for use when pulling signed commits from that repository (if GPG verification is enabled). The <b>gpg-list-keys</b> subcommand can be used to see the GPG keys currently associated with a remote repository.</p>
<p>The GPG keys to import may be in binary OpenPGP format or ASCII armored. The optional [KEY-ID] list can restrict which keys are imported from a keyring file or input stream. All keys are imported if this list is omitted. If neither <b>--keyring</b> nor <b>--stdin</b> options are given, then keys are imported from the user's personal GPG keyring.</p>
<p>The various cookie related command allow management of a remote specific cookie jar.</p> <h2>'ADD' OPTIONS</h2>
<p><b>--set</b>=&quot;KEY=VALUE&quot;</p>
<p>Set config option KEY=VALUE for remote.</p>
<p><b>--if-not-exists</b></p>
<p>Do nothing if the provided remote exists.</p>
<p><b>--force</b></p>
<p>Replace the provided remote if it exists.</p>
<p><b>--no-gpg-verify</b></p>
<p>Disable GPG verification.</p>
<p><b>--gpg-import</b>=FILE</p>
<p>Import one or more GPG keys from a file.</p><p>Equivalent to <b>ostree remote gpg-import --keyring=FILE</b>.</p> <p><b>--collection-id</b>=COLLECTION-ID</p>
<p>Set the collection ID for the remote to a value provided by the repository owner, which allows refs from this remote to be shared peer to peer.</p> <h2>'LIST' OPTIONS</h2>
<p><b>-u, --show-urls</b></p>
<p>Show remote URLs in list</p> <h2>'REFS' OPTIONS</h2>
<p><b>--revision</b>, <b>-r</b></p>
<p>Also print the revisions for each ref. The revisions will be separated by a tab character.</p>
<p><b>--cache-dir</b>=DIR</p>
<p>Use an alternate cache directory in DIR.</p> <h2>'GPG-IMPORT' OPTIONS</h2>
<p><b>-k, --keyring</b>=FILE</p>
<p>Import one or more keys from a file.</p><p>This option may be repeated to import from multiple files, but may not be used in combination with <b>--stdin</b>.</p> <p><b>--stdin</b></p>
<p>Import one or more keys from standard input.</p><p>This option may not be used in combination with <b>--keyring</b>.</p> <h2>'SUMMARY' OPTIONS</h2>
<p><b>--cache-dir</b>=DIR</p>
<p>Use an alternate cache directory in DIR.</p>
<p><b>--raw</b></p>
<p>Show raw variant data</p> <h2>EXAMPLE</h2>
<p><b>$ ostree remote show-url local</b></p>
 <pre>        http://192.168.122.1/repo</pre>
