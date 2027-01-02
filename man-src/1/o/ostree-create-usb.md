---
title: "ostree-create-usb(1)"
name: "ostree-create-usb"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-create-usb/"
description: "ostree-create-usb – Put the given refs on an external drive for P2P distribution."
---

<p>ostree-create-usb – Put the given refs on an external drive for P2P distribution.</p> <h2>SYNOPSIS</h2>
<pre><code>ostree create-usb [OPTIONS...] {MOUNT-PATH} {COLLECTION-ID REF} [COLLECTION-ID REF...]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a repository in MOUNT-PATH and pulls the given REF(s) into it so they can be found and pulled from (perhaps by another computer that's offline). See <b>ostree-find-remotes</b>(1) for more information on P2P distribution.</p>
<p>In order for ostree to pull refs from a mounted filesystem (such as a USB drive) the repo must be in a standard location. Specifically, subdirectories of .ostree/repos.d are checked, then .ostree/repo, ostree/repo, and var/lib/flatpak/repo are checked. By default <b>ostree create-usb</b> uses .ostree/repo, but if you specify another location using <b>--destination-repo</b> a symbolic link will be created for you in .ostree/repos.d.</p>
<p>This command will regenerate the summary file in the destination repo so that it stays accurate, so you shouldn't try to use summary signatures in the destination repo. This shouldn't be a concern because clients that support pulling from USB mounts use signed per-repo and per-commit metadata instead of summary signatures.</p> <h2>OPTIONS</h2>
<p><b>--disable-fsync</b></p>
<p>Do not invoke fsync().</p>
<p><b>--destination-repo</b>=DEST</p>
<p>Create the repository in DEST under MOUNT-PATH, rather than the default location.</p>
<p><b>--commit</b>=COMMIT</p>
<p>Pull COMMIT instead of whatever REF points to. This can only be used if a single ref is specified.</p> <h2>EXAMPLE</h2>
<p><b>ostree --repo=/var/lib/flatpak/repo create-usb /run/media/mwleeds/f6d04c7a-60f6-4ba3-bb96-0f40498675be com.exampleos.Apps app/org.kde.Khangman/x86_64/stable com.exampleos.Apps ostree-metadata com.exampleos.Apps appstream/x86_64</b></p>
 <pre>5 metadata, 213 content objects imported; 1 KiB transferred in 1 seconds                                                                                                                      Copied 3/3 refs successfully from ‘/var/lib/flatpak/repo’ to ‘.ostree/repo’ repository in ‘/run/media/mwleeds/f6d04c7a-60f6-4ba3-bb96-0f40498675be’.
</pre>
