---
title: "strmode(3)"
name: "strmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strmode/"
description: "strmode – convert inode status information into a symbolic string"
---

<p><code>strmode</code> – convert inode status information into a symbolic string</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;string.h&gt; (See libbsd(7)
    for include usage.)
  
  void
  
  strmode(mode_t
    mode, char
  *bp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>strmode</code>() function converts a file <var>mode</var> (the type and permission information associated with an inode, see <a href="/docs/linux/man/2-stat/">stat</a>(2)) into a symbolic string which is stored in the location referenced by <var>bp</var>. This stored string is eleven characters in length plus a trailing <code>NUL</code>.</p>
<p>The first character is the inode type, and will be one of the following:</p>
 <dl> 
<dt>-</dt> 
<dd>regular file</dd> 
<dt>b</dt> 
<dd>block special</dd> 
<dt>c</dt> 
<dd>character special</dd> 
<dt>d</dt> 
<dd>directory</dd> 
<dt>l</dt> 
<dd>symbolic link</dd> 
<dt>p</dt> 
<dd>fifo</dd> 
<dt>s</dt> 
<dd>socket</dd> 
<dt>w</dt> 
<dd>whiteout</dd> 
<dt>?</dt> 
<dd>unknown inode type</dd>
</dl> <p>The next nine characters encode three sets of permissions, in three characters each. The first three characters are the permissions for the owner of the file, the second three for the group the file belongs to, and the third for the ``other'', or default, set of users.</p>
<p>Permission checking is done as specifically as possible. If read permission is denied to the owner of a file in the first set of permissions, the owner of the file will not be able to read the file. This is true even if the owner is in the file's group and the group permissions allow reading or the ``other'' permissions allow reading.</p>
<p>If the first character of the three character set is an ``r'', the file is readable for that set of users; if a dash ``-'', it is not readable.</p>
<p>If the second character of the three character set is a ``w'', the file is writable for that set of users; if a dash ``-'', it is not writable.</p>
<p>The third character is the first of the following characters that apply:</p>
<dl> 
<dt>S</dt> 
<dd>If the character is part of the owner permissions and the file is not executable or the directory is not searchable by the owner, and the set-user-id bit is set.</dd> 
<dt>S</dt> 
<dd>If the character is part of the group permissions and the file is not executable or the directory is not searchable by the group, and the set-group-id bit is set.</dd> 
<dt>T</dt> 
<dd>If the character is part of the other permissions and the file is not executable or the directory is not searchable by others, and the ``sticky'' (<code>S_ISVTX</code>) bit is set.</dd> 
<dt>s</dt> 
<dd>If the character is part of the owner permissions and the file is executable or the directory searchable by the owner, and the set-user-id bit is set.</dd> 
<dt>s</dt> 
<dd>If the character is part of the group permissions and the file is executable or the directory searchable by the group, and the set-group-id bit is set.</dd> 
<dt>t</dt> 
<dd>If the character is part of the other permissions and the file is executable or the directory searchable by others, and the ``sticky'' (<code>S_ISVTX</code>) bit is set.</dd> 
<dt>x</dt> 
<dd>The file is executable or the directory is searchable.</dd> 
<dt>-</dt> 
<dd>None of the above apply.</dd>
</dl>
<p>The last character is a plus sign ``+'' if any there are any alternate or additional access control methods associated with the inode, otherwise it will be a space.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chmod/">chmod</a>(1), <a href="/docs/linux/man/1-find/">find</a>(1), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/3-getmode/">getmode</a>(3bsd), <a href="/docs/linux/man/3-setmode/">setmode</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The <code>strmode</code>() function first appeared in 4.4BSD.</p>
