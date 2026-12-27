---
title: "git-lfs-pointer(1)"
name: "git-lfs-pointer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-pointer/"
description: "git-lfs-pointer – Build, compare, and check pointers"
---

<p>git-lfs-pointer – Build, compare, and check pointers</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs pointer --file=path/to/file
git lfs pointer --file=path/to/file --pointer=path/to/pointer
git lfs pointer --file=path/to/file --stdin
git lfs pointer --check --file=path/to/file</code></pre><h2>DESCRIPTION</h2>
<p>Builds and optionally compares generated pointer files to ensure consistency between different Git LFS implementations.</p> <h2>OPTIONS</h2>
<p>-f, --file</p>
<p>A local file to build the pointer from.</p>
<p>-p, --pointer</p>
<p>A local file including the contents of a pointer generated from another implementation. This is compared to the pointer generated from --file.</p>
<p>--stdin</p>
<p>Reads the pointer from STDIN to compare with the pointer generated from --file.</p>
<p>--check</p>
<p>Reads the pointer from STDIN (if --stdin is given) or the filepath (if --file) is given. If neither or both of --stdin and --file are given, the invocation is invalid. Exits 0 if the data read is a valid Git LFS pointer. Exits 1 otherwise.</p>
<p>--strict, --no-strict</p>
<p>In conjunction with --check, --strict verifies that the pointer is canonical; that is, it would be the one created by Git LFS. If it is not, exits 2. The default, for backwards compatibility, is --no-strict, but this may change in a future version.</p>
<p>--no-extensions</p>
<p>Don’t print the extensions of the pointer.</p> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
