---

title: "attr(1)"
name: "attr"
section: "1"
letter: "a"
url: "/docs/linux/man/1-attr/"
description: "attr – legacy tool to handle extended attributes on filesystem objects"
---

<p>attr – legacy tool to handle extended attributes on filesystem objects</p> <h2>SYNOPSIS</h2>
<pre><code>attr [-LRSq] -s attrname [-V attrvalue] 
pathname
attr [-LRSq] -g attrname pathname
attr [-LRSq] -r attrname pathname
attr [-LRSq] -l pathname</code></pre><h2>OVERVIEW</h2>
<p>Extended attributes implement the ability for a user to attach name:value pairs to objects within the filesystem.</p>
<p>This document describes the <b>attr</b> command, which is mostly compatible with the IRIX command of the same name. It was originally aimed specifically at users of the XFS filesystem, even though it can be used now on any filesystem that supports extended attributes, but for the generic and more portable interface for filesystem independent extended attribute manipulation, consult the <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1) and <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1) documentation.</p>
<p>Extended attributes can be used to store meta-information about the file. For example &quot;character-set=kanji&quot; could tell a document browser to use the Kanji character set when displaying that document and &quot;thumbnail=...&quot; could provide a reduced resolution overview of a high resolution graphic image.</p>
<p>In supported filesystems, the <i>names</i> can be up to 256 bytes in length, terminated by the first 0 byte. The intent is that they be printable ASCII (or other character set) names for the attribute. The <i>values</i> can be up to 64KB of arbitrary binary data.</p>
<p>Attributes can be attached to all types of inodes: regular files, directories, symbolic links, device nodes, etc.</p>
<p>Extended attributes use several disjoint attribute namespaces associated with every filesystem object: the <b>trusted</b> (or <b>xfsroot</b> for compatibility with IRIX) namespace, only accessible and visible to the superuser and when requested explicitly with an option, the <b>security</b> namespace with the same properties except used for security metadata, and the <b>user</b> namespace, which is protected by the normal file permissions mechanism, so the owner of the file can decide who is able to see and/or modify the value of attributes on any particular file.</p> <h2>DESCRIPTION</h2>
<p>The legacy <b>attr</b> utility allows the manipulation of extended attributes associated with filesystem objects from within shell scripts.</p>
<p>There are four main operations that <b>attr</b> can perform:</p>
<dl> 
<dt><b>GET</b></dt> 
<dd>The <b>-g</b> <i>attrname</i> option tells <b>attr</b> to search the named object and print (to <b><i>stdout</i></b>) the value associated with that attribute name. With the <b>-q</b> flag, <b><i>stdout</i></b> will be exactly and only the value of the attribute, suitable for storage directly into a file or processing via a piped command.</dd> 
<dt><b>LIST</b></dt> 
<dd>The <b>-l</b> option tells <b>attr</b> to list the names of all the attributes that are associated with the object, and the number of bytes in the value of each of those attributes. With the <b>-q</b> flag, <b><i>stdout</i></b> will be a simple list of only the attribute names, one per line, suitable for input into a script.</dd> 
<dt><b>REMOVE</b></dt> 
<dd>The <b>-r</b> <i>attrname</i> option tells <b>attr</b> to remove an attribute with the given name from the object if the attribute exists. There is no output on successful completion.</dd> 
<dt><b>SET/CREATE</b></dt> 
<dd>The <b>-s</b> <i>attrname</i> option tells <b>attr</b> to set the named attribute of the object to the value read from <b><i>stdin</i></b>. If an attribute with that name already exists, its value will be replaced with this one. If an attribute with that name does not already exist, one will be created with this value. With the <b>-V</b> <i>attrvalue</i> flag, the attribute will be set to have a value of <i>attrvalue</i> and <b><i>stdin</i></b> will not be read. With the <b>-q</b> flag, <b><i>stdout</i></b> will not be used. Without the <b>-q</b> flag, a message showing the attribute name and the entire value will be printed.</dd>
</dl>
<p>When the <b>-L</b> option is given and the named object is a symbolic link, operate on the attributes of the object referenced by the symbolic link. Without this option, operate on the attributes of the symbolic link itself.</p>
<p>When the <b>-R</b> option is given and the process has appropriate privileges, operate in the <b>trusted</b> (or <b>xfsroot</b>) attribute namespace rather that the <b>user</b> attribute namespace.</p>
<p>The <b>-S</b> option is similar, except it specifies use of the <b>security</b> attribute namespace.</p>
<p>When the <b>-q</b> option is given <b>attr</b> will try to keep quiet. It will output error messages (to <b><i>stderr</i></b>) but will not print status messages (to <b><i>stdout</i></b>).</p> <h2>NOTES</h2>
<p>The standard file interchange/archive programs <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), and <b><a href="/docs/linux/man/1-cpio/">cpio</a></b>(1) will not archive or restore extended attributes. Although GNU tar supports handling extended attributes with its <b>--xattrs</b> option.</p> <h2>CAVEATS</h2>
<p>The list option present in the IRIX version of this command is not supported. <b>getfattr</b> provides a mechanism to retrieve all of the attribute names.</p> <h2>AUTHOR</h2>
<p>Andreas Gruenbacher, &lt;<i>andreas.gruenbacher@gmail.com</i>&gt; and the SGI XFS development team, &lt;<i>linux-xfs@oss.sgi.com</i>&gt;.</p>
<p>Please send your bug reports or comments to &lt;<i>https://savannah.nongnu.org/bugs/?group=attr</i>&gt; or &lt;<i>acl-devel@nongnu.org</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/3-attr_get/">attr_get</a></b>(3), <b><a href="/docs/linux/man/3-attr_set/">attr_set</a></b>(3), <b><a href="/docs/linux/man/3-attr_multi/">attr_multi</a></b>(3), <b><a href="/docs/linux/man/3-attr_remove/">attr_remove</a></b>(3), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7), <b><a href="/docs/linux/man/8-xfsdump/">xfsdump</a></b>(8)</p>
