---
title: "gfsetfacl(1)"
name: "gfsetfacl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfsetfacl/"
description: "gfsetfacl – set Gfarm file access control lists"
---

<p>gfsetfacl – set Gfarm file access control lists</p> <h2>SYNOPSIS</h2>
<pre><code>gfsetfacl [options] [path...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfsetfacl</b> changes the Access Control List (ACL) of files or directories in the Gfarm filesystem.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>removes all extended ACL entries. (The base ACL entries of the owner, group and others are not removed.)</p>
<p><b>-k</b></p>
<p>removes the only Default ACL.</p>
<p><b>-n</b></p>
<p>do not recalculate the mask entry of the ACL. The default behavior of gfsetfacl is to recalculate the mask entry, if a mask entry is not explicitly given.</p>
<p><b>-r</b></p>
<p>always recalculate the mask entry of the ACL. (Even if a mask entry is explicitly given.) (See the -n option.)</p>
<p><b>-t</b></p>
<p>is test mode. Instead of changing the ACL of any files or directories, the ACL text of input text and the new ACL text are displayed.</p>
<p><b>-m</b> <i>acl_spec</i></p>
<p>This option specifies the ACL entries text to add/replace the ACL entries of a Gfarm files or directories. Multiple ACL entries are separated by comma characters (`,').</p>
<p><b>-M</b> <i>acl_file</i></p>
<p>This option specifies the file or standard input (`-') to add/replace the ACL entries of a Gfarm files or directories. This input of ACL file accepts the output of gfgetfacl command.</p>
<p><b>-R</b></p>
<p>changes ACL recursively.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p> <h2>ACL ENTRIES</h2>
<p>The gfsetfacl command recognizes the following ACL entry formats. The perms field is a combination of characters that indicate the permissions: read (r), write (w), execute (x). A Default ACL entry has a d[efault:] prefix.</p>
<p>[d[efault:]u[ser]::perms</p>
<p>Permissions of owner.</p>
<p>[d[efault:]u[ser]:username:perms</p>
<p>Permissions of a named user.</p>
<p>[d[efault:]g[roup]::perms</p>
<p>Permissions of a file group.</p>
<p>[d[efault:]g[roup]:groupname:perms</p>
<p>Permissions of a named group.</p>
<p>[d[efault:]m[ask]::perms</p>
<p>mask of effective rights</p>
<p>[d[efault:]o[ther]::perms</p>
<p>Permissions of others.</p> <h2>EXAMPLES</h2>
<p>Granting read access to a named user</p>
<p>gfsetfacl -m u:testuser:r filename</p>
<p>Replacing the ACL of filename2 by filename1</p>
<p>gfgetfacl filename1 | gfsetfacl -b -M - filename2</p>
<p>ACL text of long form</p>  <pre># comment
user::rw-
user:testuser:rw-       #effective:r--
group::r--
group:testgroup:rw-     #effective:r--
mask::r--
other::r--
default:user::rwx
default:group::r-x
default:other::r-x</pre> <p>ACL text of short form</p>  <pre>u::rw,u:user1:rw,g::r,g:group1:rw,m::r,o::r,d:u::rwx,d:g::rx,d:o::rx</pre> <h2>SEE ALSO</h2>
<p><b>gfgetfacl</b>(1)</p>
