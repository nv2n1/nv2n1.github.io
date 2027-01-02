---
title: "ostree(1)"
name: "ostree"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree/"
description: "ostree – Manage multiple bootable versioned filesystem trees"
---

<p>ostree – Manage multiple bootable versioned filesystem trees</p> <h2>SYNOPSIS</h2>
<pre><code>ostree {COMMAND} [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>OSTree is a tool for managing multiple bootable versioned filesystem trees, or just &quot;tree&quot; for short. In the OSTree model, operating systems no longer live in the physical &quot;/&quot; root directory. Instead, they parallel install to the new toplevel /ostree directory. Each installed system gets its own /ostree/deploy/<i>stateroot</i> directory. (stateroot is the newer term for osname).</p>
<p>Unlike rpm or dpkg, OSTree is only aware of complete filesystem trees. It has no built-in knowledge of what components went into creating the filesystem tree.</p>
<p>It is possible to use OSTree in several modes; the most basic form is to replicate pre-built trees from a build server. Usually, these pre-built trees are derived from packages. You might also be using OSTree underneath a higher level tool which computes filesystem trees locally.</p>
<p>It must be emphasized that OSTree only supports <i>read-only</i> trees. To change to a different tree (upgrade, downgrade, install software), a new tree is checked out, and a 3-way merge of configuration is performed. The currently running tree is not ever modified; the new tree will become active on a system reboot.</p>
<p>To see the man page for a command run <b>man ostree </b><b></b><i>COMMAND</i> or <b>man ostree-admin </b><b></b><i>COMMAND</i></p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--repo</b></p>
<p>For most commands, a repository is required. If unspecified, the current directory is used if it appears to be an OSTree repository. If it isn't, either the <b>OSTREE_REPO</b> environment variable is used, or the system repository located at /sysroot/ostree/repo.</p>
<p><b>-v, --verbose</b></p>
<p>Produce debug level output.</p>
<p><b>--version</b></p>
<p>Print version information, including the features enabled at compile time, and exit.</p> <h2>COMMANDS</h2>
<p>System administrators will primarily interact with OSTree via the subcommand <b>ostree admin</b>.</p>
<p><b>ostree-admin-cleanup</b>(1)</p>
<p>Delete untagged deployments and repository objects.</p>
<p><b>ostree-admin-config-diff</b>(1)</p>
<p>See changes to /etc as compared to the current default (from /usr/etc).</p>
<p><b>ostree-admin-deploy</b>(1)</p>
<p>Takes a particular commit or revision, and sets it up for the next boot.</p>
<p><b>ostree-admin-init-fs</b>(1)</p>
<p>Initialize a root filesystem in a specified path.</p>
<p><b>ostree-admin-instutil</b>(1)</p>
<p>Utility functions intended primarily for operating system installation programs</p>
<p><b>ostree-admin-os-init</b>(1)</p>
<p>Initialize the deployment location for an operating system with a specified name.</p>
<p><b>ostree-admin-status</b>(1)</p>
<p>Show and list the deployments.</p>
<p><b>ostree-admin-switch</b>(1)</p>
<p>Choose a different ref to track from the same remote as the current tree.</p>
<p><b>ostree-admin-undeploy</b>(1)</p>
<p>Remove the previously <i>INDEX</i> deployed tree from the bootloader configuration.</p>
<p><b>ostree-admin-upgrade</b>(1)</p>
<p>Download the latest version for the current ref, and deploy it.</p>
<p>Both administrators and operating system builders may interact with OSTree via the regular filesystem manipulation commands.</p>
<p><b>ostree-cat</b>(1)</p>
<p>Concatenate contents of files</p>
<p><b>ostree-checkout</b>(1)</p>
<p>Check out a commit into a filesystem tree.</p>
<p><b>ostree-checksum</b>(1)</p>
<p>Gives checksum of any file.</p>
<p><b>ostree-commit</b>(1)</p>
<p>Given one or more trees, create a new commit using those contents.</p>
<p><b>ostree-config</b>(1)</p>
<p>Change settings.</p>
<p><b>ostree-create-usb</b>(1)</p>
<p>Put the given refs on an external drive for P2P distribution.</p>
<p><b>ostree-diff</b>(1)</p>
<p>Concisely list differences between the given refs.</p>
<p><b>ostree-find-remotes</b>(1)</p>
<p>Find remotes to serve the given refs.</p>
<p><b>ostree-fsck</b>(1)</p>
<p>Check a repository for consistency.</p>
<p><b>ostree-init</b>(1)</p>
<p>Initialize a new repository.</p>
<p><b>ostree-log</b>(1)</p>
<p>Show revision log.</p>
<p><b>ostree-ls</b>(1)</p>
<p>List the contents of a given commit.</p>
<p><b>ostree-prune</b>(1)</p>
<p>Search for unreachable objects.</p>
<p><b>ostree-pull-local</b>(1)</p>
<p>Copy data from source-repo.</p>
<p><b>ostree-pull</b>(1)</p>
<p>Download data from remote repo. If you have libsoup.</p>
<p><b>ostree-refs</b>(1)</p>
<p>List refs.</p>
<p><b>ostree-remote</b>(1)</p>
<p>Manipulate remote archive configuration.</p>
<p><b>ostree-reset</b>(1)</p>
<p>Reset a ref to a previous commit.</p>
<p><b>ostree-rev-parse</b>(1)</p>
<p>Show the SHA256 corresponding to a given rev.</p>
<p><b>ostree-show</b>(1)</p>
<p>Given an OSTree SHA256 checksum, display its contents.</p>
<p><b>ostree-static-delta</b>(1)</p>
<p>Manage static delta files.</p>
<p><b>ostree-summary</b>(1)</p>
<p>Regenerate the repository summary metadata.</p> <h2>EXAMPLES</h2>
<p>For specific examples, please see the man page regarding the specific ostree command. For example:</p>
<p><b>man ostree init</b> or <b>man ostree-admin status</b></p> <h2>GPG VERIFICATION</h2>
<p>OSTree supports signing commits with GPG. Operations on the system repository by default use keyring files in /usr/share/ostree/trusted.gpg.d. Any public key in a keyring file in that directory will be trusted by the client. No private keys should be present in this directory.</p>
<p>In addition to the system repository, OSTree supports two other paths. First, there is a gpgkeypath option for remotes, which must point to the filename of an ASCII-armored GPG key, or a directory containing ASCII-armored GPG keys to import. Multiple file and directory paths to import from can be specified, as a comma-separated list of paths. This option may be specified by using <b>--set</b> in <b>ostree remote add</b>.</p>
<p>Second, there is support for a per-remote <i>remotename</i>.trustedkeys.gpg file stored in the toplevel of the repository (alongside objects/ and such). This is particularly useful when downloading content that may not be fully trusted (e.g. you want to inspect it but not deploy it as an OS), or use it for containers. This file is written via <b>ostree remote add --gpg-import</b>.</p> <h2>TERMINOLOGY</h2>
<p>The following terms are commonly used throughout the man pages. Terms in upper case letters are literals used in command line arguments.</p>
<p>BRANCH</p>
<p>Branch name. Part of a REF.</p>
<p>CHECKSUM</p>
<p>A SHA256 hash of a object stored in the OSTree repository. This can be a content, a dirtree, a dirmeta or a commit object. If the SHA256 hash of a commit object is meant, the term COMMIT is used.</p>
<p>COMMIT</p>
<p>A SHA256 hash of a commit object.</p>
<p>REF</p>
<p>A reference to a particular commit. References are text files stored in refs/ that name (refer to) a particular commit. A reference can only be the branch name part, in which case a local reference is used (e.g. mybranch/stable). If a remote branch is referred to, the remote name followed by a colon and the branch name needs to be used (e.g. myremote:mybranch/stable).</p>
<p>REV, REFSPEC</p>
<p>A specific revision, a commit. This can be anything which can be resolved to a commit, e.g. a REF or a COMMIT.</p>
<p>SHA256</p>
<p>A cryptographic hash function used to store objects in the OSTree repository. The hashes have a length of 256 bites and are typically shown and passed to ostree in its 64 ASCII character long hexadecimal representation (e.g. 0fc70ed33cfd7d26fe99ae29afb7682ddd0e2157a4898bd8cfcdc8a03565b870).</p> <h2>SEE ALSO</h2>
<p><b>ostree.repo</b>(5)</p>
