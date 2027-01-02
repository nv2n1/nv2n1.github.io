---
title: "ostree.repo(5)"
name: "ostree-repo"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ostree-repo/"
description: "ostree.repo – OSTree repository configuration and layout"
---

<p>ostree.repo – OSTree repository configuration and layout</p> <h2>DESCRIPTION</h2>
<p>An OSTree repository is structurally similar to a git repository; it is a content-addressed object store containing filesystem trees. However, unlike git, ostree is designed to store operating system binaries. It records the Unix uid and gid, permissions, as well as extended attributes.</p>
<p>A repository can be in one of three modes; bare, which is designed as a hard link source for operating system checkouts, bare-user, which is like bare but works on systems that run as non-root as well as non-root containers, and archive-z2, which is designed for static HTTP servers.</p>
<p>There is a system repository located at /ostree/repo. If no repository is specified -- either by a command-line option or the <b>OSTREE_REPO</b> environment variable -- the <b>ostree</b> as well as many API calls will use it by default.</p> <h2>COMPONENTS OF A REPOSITORY</h2>
<p>The only user-editable component is the config file. For more information, see <b>ostree.repo-config</b>(5).</p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b>ostree.repo-config</b>(1)</p>
