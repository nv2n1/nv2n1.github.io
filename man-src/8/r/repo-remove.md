---
title: "repo-remove(8)"
name: "repo-remove"
section: "8"
letter: "r"
url: "/docs/linux/man/8-repo-remove/"
description: "repo-add – package database maintenance utility"
---

<p>repo-add – package database maintenance utility</p> <h2>SYNOPSIS</h2>
<p>repo-add [options] &lt;path-to-db&gt; &lt;package&gt; [&lt;package&gt; ...]</p><p>repo-remove [options] &lt;path-to-db&gt; &lt;packagename&gt; [&lt;packagename&gt; ...]</p><h2>DESCRIPTION</h2>
<p><i>repo-add</i> and <i>repo-remove</i> are two scripts to help build a package database for packages built with <b>makepkg</b>(8) and installed with <b>pacman</b>(8).</p>
<p><i>repo-add</i> will update a package database by reading a built package file. Multiple packages to add can be specified on the command line.</p>
<p>If a matching “.sig” file is found alongside a package file, the signature will automatically be embedded into the database.</p>
<p><i>repo-remove</i> will update a package database by removing the package name specified on the command line. Multiple packages to remove can be specified on the command line.</p>
<p>A package database is a tar file, optionally compressed. Valid extensions are “.db” followed by an archive extension of “.tar”, “.tar.bz2”, “.tar.gz”, “.tar.lrz”, “.tar.lz”, “.tar.lz4”, “.tar.lzo”, “.tar.xz”, “.tar.zst” or “.tar.Z”. The file does not need to exist, but all parent directories must exist.</p> <h2>COMMON OPTIONS</h2>
<p><b>-q, --quiet</b></p>
<p>Force this program to keep quiet and run silently except for warning and error messages.</p>
<p><b>-s, --sign</b></p>
<p>Generate a PGP signature file using GnuPG. This will execute gpg --detach-sign on the generated database to generate a detached signature file, using the GPG agent if it is available. The signature file will be the entire filename of the database with a “.sig” extension.</p>
<p><b>-k, --key</b> &lt;key&gt;</p>
<p>Specify a key to use when signing packages. Can also be specified using the GPGKEY environment variable. If not specified in either location, the default key from the keyring will be used.</p>
<p><b>-v, --verify</b></p>
<p>Verify the PGP signature of the database before updating the database. If the signature is invalid, an error is produced and the update does not proceed.</p>
<p><b>--nocolor</b></p>
<p>Remove color from <i>repo-add</i> and <i>repo-remove</i> output.</p>
<p><b>-R, --remove</b></p>
<p>Remove old package files from the disk when updating or removing their entry in the database.</p>
<p><b>-w, --wait-for-lock</b></p>
<p>Wait for the lock file to be acquired. If unset, command will fail with exit code 2 if acquiring the lock fails. If set, it will retry to acquire lock until success.</p> <h2>REPO-ADD OPTIONS</h2>
<p><b>-n, --new</b></p>
<p>Only add packages that are not already in the database. Warnings will be printed upon detection of existing packages, but they will not be re-added.</p>
<p><b>-p, --prevent-downgrade</b></p>
<p>Do not add package to database if a newer version is already present</p>
<p><b>--include-sigs</b></p>
<p>Include package PGP signatures in the repository database (if available)</p> <h2>EXAMPLE</h2>
<p><i>repo-add</i> foo.db.tar.xz &lt;pkg1&gt; [&lt;pkg2&gt; ...]</p>
<p>This creates two separate databases; a smaller database “foo.db.tar.xz” used by pacman and a large database containing package file lists “foo.files.tar.xz” for use by other utilities. While pacman can use the large database (if renamed with a db.tar* extension), there is currently no additional benefit for the larger download.</p> <h2>SEE ALSO</h2>
<p><b>makepkg</b>(8), <b>pacman</b>(8)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
