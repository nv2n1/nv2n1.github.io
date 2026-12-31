---

title: "nfs4_getfacl(1)"
name: "nfs4_getfacl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfs4_getfacl/"
description: "nfs4_getfacl – get NFSv4 file/directory access control lists"
---

<p>nfs4_getfacl – get NFSv4 file/directory access control lists</p> <h2>SYNOPSIS</h2>
<pre><code>nfs4_getfacl [-HR] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>nfs4_getfacl</b> will display the NFSv4 Access Control List (ACL) for the files given as arguments, provided they are on mounted NFSv4 filesystems which support ACLs.</p>
<p>If the <b>-H</b>/<b>--more-help</b> flag is specified, <b>nfs4_getfacl</b> will print some information about NFSv4 ACLs and the fields used in ACEs.</p>
<p>If the <b>-R</b>/<b>--recursive</b> flag is specified, <b>nfs4_getfacl</b> will list the NFSv4 ACLs of all files and directories recursively.</p>
<p>If the <b>-c</b>/<b>--omit-header</b> flag is specified, <b>nfs4_getfacl</b> will not display the comment header (Do not print filename).</p>
<p>If the <b>--dacl</b> flag is specified, <b>nfs4_getfacl</b> will retrieve the dacl. This functionality is only available if the server supports NFSv4 minor version 1 or newer.</p>
<p>If the <b>--sacl</b> flag is specified, <b>nfs4_getfacl</b> will retrieve the sacl. This functionality is only available if the server supports NFSv4 minor version 1 or newer.</p>
<p>The output format for an NFSv4 file ACL, e.g., is:</p> <pre># file: /somedir
A::OWNER@:rwatTnNcCy
A::alice@nfsdomain.org:rxtncy
A::bob@nfsdomain.org:rwadtTnNcCy
A:g:GROUP@:rtncy
D:g:GROUP@:waxTC
A::EVERYONE@:rtncy
D::EVERYONE@:waxTC</pre> <p>In the example output above, the user `alice@nfsdomain.org' has the equivalent of &quot;read&quot; and &quot;execute&quot; permissions, `bob@nfsdomain.org' has &quot;read&quot; and &quot;write&quot;, and both `GROUP@' and `EVERYONE@' have &quot;read&quot;.</p>
<p>The ACL listings of multiple files are separated by blank lines.</p>
<p>Refer to the <b><a href="/docs/linux/man/5-nfs4_acl/">nfs4_acl</a></b>(5) manpage for detailed information about NFSv4 ACL terminology and syntax.</p> <h2>AUTHORS</h2>
<p><b>nfs4_getfacl</b> was written by people at CITI, the Center for Information Technology Integration (<i>http://www.citi.umich.edu</i>). This manpage was written by David Richter.</p> <h2>CONTACT</h2>
<p>Please send bug reports, feature requests, and comments to &lt;<i>linux-nfs@vger.kernel.org</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nfs4_setfacl/">nfs4_setfacl</a></b>(1), <b><a href="/docs/linux/man/5-nfs4_acl/">nfs4_acl</a></b>(5), <i>RFC3530</i> (NFSv4.0), NFSv4.1 Minor Version Draft.</p>
