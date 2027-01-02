---
title: "ostree-commit(1)"
name: "ostree-commit"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-commit/"
description: "ostree-commit – Commit a new revision"
---

<p>ostree-commit – Commit a new revision</p> <h2>SYNOPSIS</h2>
<pre><code>ostree commit [OPTIONS...] --branch= {BRANCH} [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>This allows you to commit changes to a branch. The specification of the branch is required. The command will print the checksum of a successful commit.</p> <h2>OPTIONS</h2>
<p><b>--subject</b>, <b>-s</b>=&quot;SUBJECT&quot;</p>
<p>One line subject. (optional)</p>
<p><b>--body</b>, <b>-m</b>=&quot;BODY&quot;</p>
<p>Full description. (optional)</p>
<p><b>--body-file</b>, <b>-F</b>=&quot;FILE&quot;</p>
<p>Full commit description from a file. (optional)</p>
<p><b>--editor</b>, <b>-e</b></p>
<p>Open a text editor for the commit description. It will use OSTREE_EDITOR, VISUAL, EDITOR, or vi, in descending order of preference. The commit will be aborted if the message is left empty.</p>
<p><b>--branch</b>, <b>-b</b>=&quot;BRANCH&quot;</p>
<p>Branch. Required, unless --orphan is given.</p>
<p><b>--parent</b>=&quot;COMMIT&quot;</p>
<p>Parent checksum or &quot;none&quot; to explicitly use no parent. If not specified, BRANCH is used as parent (no parent in case BRANCH does not exist).</p>
<p><b>--tree</b>=&quot;dir=PATH&quot; or &quot;tar=TARFILE&quot; or &quot;ref=COMMIT&quot;</p>
<p>Overlay the given argument as a tree. When committing an archive, the TARFILE can be specified as - to read the archive from standard input.</p>
<p><b>--base</b>=&quot;REV&quot;</p>
<p>Start from the content in a commit. This differs from --tree=ref=REV in that no commit modifiers are applied. This is usually what you want when creating a derived commit. This is also used for --selinux-policy-from-base.</p>
<p><b>--add-metadata-string</b>=&quot;KEY=VALUE&quot;</p>
<p>Add a key/value pair to metadata. Can be specified multiple times.</p>
<p><b>--add-metadata</b>=&quot;KEY=VALUE&quot;</p>
<p>Add a key/value pair to metadata, where the KEY is a string, and VALUE is g_variant_parse() formatted. Can be specified multiple times.</p>
<p><b>--keep-metadata</b>=&quot;KEY&quot;</p>
<p>Keep metadata KEY and its associated VALUE from parent. Can be specified multiple times.</p>
<p><b>--add-detached-metadata-string</b>=&quot;KEY=VALUE&quot;</p>
<p>Add a key/value pair to detached metadata.</p>
<p><b>--owner-uid</b>=&quot;UID&quot;</p>
<p>Set file ownership user id.</p>
<p><b>--owner-gid</b>=&quot;GID&quot;</p>
<p>Set file ownership group id.</p>
<p><b>--no-xattrs</b></p>
<p>Do not import extended attributes.</p>
<p><b>--selinux-labeling-epoch</b>0 | 1</p>
<p>When SELinux labeling is enabled, epoch 1 ensures that /usr/etc is labeled as if it was /etc.</p>
<p><b>--bootable</b></p>
<p>Inject standard metadata for a bootable Linux filesystem tree.</p>
<p><b>--link-checkout-speedup</b></p>
<p>Optimize for commits of trees composed of hardlinks into the repository.</p>
<p><b>--tar-autocreate-parents</b></p>
<p>When loading tar archives, automatically create parent directories as needed.</p>
<p><b>--skip-if-unchanged</b></p>
<p>If the contents are unchanged from previous commit, do nothing.</p>
<p><b>--consume</b></p>
<p>When committing from a local directory (i.e. not an archive or --tree=ref), assume ownership of the content. This may simply involve deleting it, but if possible, the content may simply be rename()ed into the repository rather than creating a new copy.</p>
<p><b>--statoverride</b>=&quot;PATH&quot;</p>
<p>File containing list of modifications to make permissions (file mode in decimal, followed by space, followed by file path). The specified mode is ORed with the file's original mode unless preceded by &quot;=&quot;.</p>
<p><b>--skip-list</b>=&quot;PATH&quot;</p>
<p>File containing list of file paths to skip (one path per line).</p>
<p><b>--table-output</b></p>
<p>Output more information in a KEY: VALUE format.</p>
<p><b>--generate-sizes</b></p>
<p>Generate size information along with commit metadata.</p>
<p><b>--gpg-sign</b>=&quot;KEY-ID&quot;</p>
<p>GPG Key ID with which to sign the commit (if have GPGME - GNU Privacy Guard Made Easy).</p>
<p><b>--gpg-homedir</b>=&quot;HOMEDIR&quot;</p>
<p>GPG home directory to use when looking for keyrings (if have GPGME - GNU Privacy Guard Made Easy).</p>
<p><b>--timestamp</b>=&quot;TIMESTAMP&quot;</p>
<p>Override the timestamp of the commit to TIMESTAMP.</p>
<p><b>--orphan</b></p>
<p>Create a commit without writing to a ref (branch)</p>
<p><b>--fsync</b>=&quot;POLICY&quot;</p>
<p>POLICY is a boolean which specifies whether fsync should be used or not. Default to true.</p>
<p><b>-s, --sign-type</b></p>
<p>Use particular signature engine. Currently available ed25519, spki, and dummy signature types. The default is ed25519.</p>
<p><b>--sign-from-file</b>=&quot;PATH&quot;</p>
<p>This will read a key (corresponding to the provided --sign-type from the provided path. The encoding of the key depends on signature engine. For ed25519 the key should be base64 encoded, for spki it should be in PEM format, and for dummy it should be an ASCII-string.</p>
<p><b>--sign</b>=&quot;KEY-ID&quot;</p>
<p>In new code, avoid using this because passing private keys via command line arguments are prone to leakage in logs and process listings.</p><p>The KEY-ID is:</p>
<p><b>for ed25519 and spki:</b></p>
<p>base64-encoded secret key for commit signing.</p>
<p><b>for dummy:</b></p>
<p>ASCII-string used as secret key.</p>
 <h2>EXAMPLE</h2>
<p><b>$ ostree commit --branch=my-branch --subject=&quot;Initial commit&quot;</b></p>
 <pre>        67e382b11d213a402a5313e61cbc69dfd5ab93cb07fbb8b71c2e84f79fa5d7dc</pre>
