---
title: "gfgetfacl(1)"
name: "gfgetfacl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfgetfacl/"
description: "gfgetfacl – display Gfarm file access control lists"
---

<p>gfgetfacl – display Gfarm file access control lists</p> <h2>SYNOPSIS</h2>
<pre><code>gfgetfacl [options] [path...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfgetfacl</b> displays the file/directory name, owner, the group, and the Access Control List (ACL) about the specified files or directories in the Gfarm filesystem.</p> <h2>OPTIONS</h2>
<p><b>-R</b></p>
<p>lists ACL recursively.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p> <h2>NOTES</h2>
<p>If a Gfarm user/group is removed from a Gfarm filesystem, all of the ACL enties which have the same user/group name (qualifier) remain in the ACLs of files/directories.</p> <h2>SEE ALSO</h2>
<p><b>gfsetfacl</b>(1)</p>
