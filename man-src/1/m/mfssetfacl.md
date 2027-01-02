---
title: "mfssetfacl(1)"
name: "mfssetfacl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfssetfacl/"
description: "mfsfacl – MooseFS file access control lists (extended attributes) management tools"
---

<p>mfsfacl – <b>MooseFS</b> file access control lists (extended attributes) management tools</p> <h2>SYNOPSIS</h2>
<p>mfsgetfacl [-?] [-adceEspn] OBJECT [OBJECT ...]</p><p>mfssetfacl [-?] [-bKknd] [{-s|-m|-x} ACL_SPEC] [{-S|-M|-X} ACL_FILE] OBJECT [OBJECT ...]</p><h2>DESCRIPTION</h2>
<p>These tools operate on a filesystem object's (file, special file, or directory) <i>access control list</i> (<i>ACL</i>) value. ACL's in <b>MooseFS</b> are compatible with Linux, so in Linux you may use <b>setfacl</b> and <b>getfacl</b> commands.</p>
<p><b>mfsgetfacl</b> prints current <i>ACL</i> value of given object(s).</p>
<p><b>mfssetfacl</b> sets/changes/removes current <i>ACL</i> value of given object(s).</p> <h2>OPTIONS</h2>
<p><b>mfsgetfacl</b> options:</p>
<p> <br/> <b>-a</b> - display the file access control list only</p>
<p> <br/> <b>-d</b> - display the default access control list only</p>
<p> <br/> <b>-c</b> - do not display the comment header</p>
<p> <br/> <b>-e</b> - print all effective rights</p>
<p> <br/> <b>-E</b> - print no effective rights</p>
<p> <br/> <b>-s</b> - skip files that only have the base entries</p>
<p> <br/> <b>-p</b> - don't strip leading '/' in pathnames</p>
<p> <br/> <b>-n</b> - print numeric user/group identifiers</p>
<p><b>mfssetfacl</b> options:</p>
<p> <br/> <b>-b</b> - remove all extended ACL entries</p>
<p> <br/> <b>-K</b> - remove the access ACL</p>
<p> <br/> <b>-k</b> - remove the default ACL</p>
<p> <br/> <b>-n</b> - don't recalculate the effective rights mask</p>
<p> <br/> <b>-d</b> - operations apply to the default ACL</p>
<p> <br/> <b>-s</b> - set the ACL of file(s), replacing the current ACL</p>
<p> <br/> <b>-S</b> - read ACL entries to set from file</p>
<p> <br/> <b>-m</b> - modify the current ACL(s) of file(s)</p>
<p> <br/> <b>-M</b> - read ACL entries to modify from file</p>
<p> <br/> <b>-x</b> - remove entries from the ACL(s) of file(s)</p>
<p> <br/> <b>-X</b> - read ACL entries to remove from file</p>
<p>common options:</p>
<p> <br/> <b>-?</b> - display short usage message</p> <h3>ACL SPECIFICATION</h3>
<p>For <b>-S</b>, <b>-M</b> and <b>-X</b> option the parameter <i>ACL_FILE</i> should be a path to a file containing ACL value specifications as described below (one definition per line, multiple lines possible, content after # sign is ignored, output from <b>mfsgetfacl</b> command is always a valid file content).</p>
<p><i>ACL_SPEC</i> should be one of the following:</p>
<p>[d[efault]:][u[ser]:]uid[:perms]</p>
<p>[d[efault]:]g[roup]:gid[:perms]</p>
<p>[d[efault]:]m[ask][:][:perms]</p>
<p>[d[efault]:]o[ther][:][:perms]</p>
<p><b>d</b> means work on default ACL values instead of access values. Next part indicates whether <b>user</b>'s, <b>group</b>'s or <b>other</b>'s permissions or <b>mask</b> should be set. If that part is omitted and only identifier is provided, it is assumed to be user identifier. If user or group is indicated, if there is no identifier, default user's or group's permissions are modified. Identifier can be a string or a number. Permissions can be in the form of letters, any subset of rwx or number. Zero, empty string or dash means no permissions for <b>-s</b> and <b>-m</b>. For <b>-x</b>, permissions must be omitted. Multiple specification can be supplied, divided by comma.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1),</p>
