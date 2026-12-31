---
title: "nfs4_acl(5)"
name: "nfs4_acl"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nfs4_acl/"
description: "nfs4_acl – NFSv4 Access Control Lists"
---

<p>nfs4_acl – NFSv4 Access Control Lists</p> <h2>DESCRIPTION</h2>
<p>An ACL is a list of permissions associated with a file or directory and consists of one or more Access Control Entries (ACEs). NFSv4 ACLs provide finer granularity than typical POSIX read/write/execute permissions and are similar to CIFS ACLs.</p>
<p>A sample NFSv4 file ACL might look like the following (see the <b>ACL FORMAT</b> section for detailed information):</p> <pre>A::OWNER@:rwatTnNcCy
A::alice@nfsdomain.org:rxtncy
A::bob@nfsdomain.org:rwadtTnNcCy
A:g:GROUP@:rtncy
D:g:GROUP@:waxTC
A::EVERYONE@:rtncy
D::EVERYONE@:waxTC</pre> <p>Some observations:</p>
<dl> 
<dt>-</dt> 
<dd>In the example output above, the user `alice@nfsdomain.org' has the equivalent of &quot;read&quot; and &quot;execute&quot; permissions, `bob@nfsdomain.org' has &quot;read&quot; and &quot;write&quot;, and both `GROUP@' and `EVERYONE@' have &quot;read&quot;.</dd> 
<dt>-</dt> 
<dd>NFSv4 ACLs are &quot;default-deny&quot;; that is, if a permission is not explicitly granted by an Allow ACE, it is denied. Because of this, the two Deny ACEs above are superfluous and could be excluded by the server. See the <b>A WARNING ABOUT DENY ACES</b> section for more information.</dd> 
<dt>-</dt> 
<dd>NFSv4 servers may return an ACL slightly different than one you set. For example, a server that always allows reading the attributes of a file may silently turn on the read-attributes <i>permission</i>, and a server that does not support separate write-data and append-data <i>permissions</i>, e.g., may choose to turn off both if you set only one. In extreme cases the server may also reorder or combine ACEs. As a general rule, however, servers will attempt to ensure that the ACLs they return are no more permissive than the ones you set.</dd>
</dl> <h2>ACL FORMAT</h2>
<p>An NFSv4 ACL is written as an <i>acl_spec</i>, which is a comma- or tab-delimited string consisting of one or more <i>ace_specs</i>. A single NFSv4 ACE is written as an <i>ace_spec</i>, which is a colon-delimited, 4-field string in the following format:</p>

<p><i>type</i>:<i>flags</i>:<i>principal</i>:<i>permissions</i></p> <h3>ACE TYPES:</h3>
<p>There are four <i>types</i> of ACEs, each represented by a single character. An ACE must have exactly one <i>type</i>.</p>
<dl> 
<dt><b>A</b></dt> 
<dd>Allow - allow <i>principal</i> to perform actions requiring <i>permissions</i>.</dd> 
<dt><b>D</b></dt> 
<dd>Deny - prevent <i>principal</i> from performing actions requiring <i>permissions</i>.</dd> 
<dt><b>U</b></dt> 
<dd>Audit - log any attempted access by <i>principal</i> which requires <i>permissions</i>. Requires one or both of the successful-access and failed-access <i>flags</i>. System-dependent; not supported by all servers.</dd> 
<dt><b>L</b></dt> 
<dd>Alarm - generate a system alarm at any attempted access by <i>principal</i> which requires <i>permissions</i>. Requires one or both of the successful-access and failed-access <i>flags</i>. System-dependent; not supported by all servers.</dd>
</dl> <h3>ACE FLAGS:</h3>
<p>There are three kinds of ACE <i>flags</i>: group, inheritance, and administrative. An Allow or Deny ACE may contain zero or more <i>flags</i>, while an Audit or Alarm ACE must contain at least one of the successful-access and failed-access <i>flags</i>.</p>
<p>Note that ACEs are inherited from the parent directory's ACL at the time a file or subdirectory is created. Accordingly, inheritance flags can be used only in ACEs in a directory's ACL (and are therefore stripped from inherited ACEs in a new file's ACL). Please see the <b>INHERITANCE FLAGS COMMENTARY</b> section for more information.</p>
<dl> 
<dt><b>GROUP FLAG</b> - can be used in any ACE</dt> 
 
<dt><b>g</b></dt> 
<dd>group - indicates that <i>principal</i> represents a group instead of a user.</dd> 
<dt><b>INHERITED FLAG</b> - can be used in any ACE</dt> 
 
<dt><b>I</b></dt> 
<dd>inherited - indicates that the ACE was inherited from the parent directory. This flag can only be used with the NFSv4.1 protocol or newer when using the <b>--dacl</b> or <b>--sacl</b> options.</dd> 
<dt><b>INHERITANCE FLAGS</b> - can be used in any directory ACE</dt> 
 
<dt><b>d</b></dt> 
<dd>directory-inherit - newly-created subdirectories will inherit the ACE.</dd> 
<dt><b>f</b></dt> 
<dd>file-inherit - newly-created files will inherit the ACE, minus its inheritance <i>flags</i>. Newly-created subdirectories will inherit the ACE; if directory-inherit is not also specified in the parent ACE, inherit-only will be added to the inherited ACE.</dd> 
<dt><b>n</b></dt> 
<dd>no-propagate-inherit - newly-created subdirectories will inherit the ACE, minus its inheritance <i>flags</i>.</dd> 
<dt><b>i</b></dt> 
<dd>inherit-only - the ACE is not considered in permissions checks, but it is heritable; however, the inherit-only <i>flag</i> is stripped from inherited ACEs.</dd> 
<dt><b>ADMINISTRATIVE FLAGS</b> - can be used in <b>Audit</b> and <b>Alarm</b> ACEs</dt> 
 
<dt><b>S</b></dt> 
<dd>successful-access - trigger an alarm/audit when <i>principal</i> is allowed to perform an action covered by <i>permissions</i>.</dd> 
<dt><b>F</b></dt> 
<dd>failed-access - trigger an alarm/audit when <i>principal</i> is prevented from performing an action covered by <i>permissions</i>.</dd>
</dl> <h3>ACE PRINCIPALS:</h3>
<p>A <i>principal</i> is either a named user (e.g., `myuser@nfsdomain.org') or group (provided the group <i>flag</i> is also set), or one of three special <i>principals</i>: `OWNER@', `GROUP@', and `EVERYONE@':</p>
<dl> 
<dt><b>OWNER@</b></dt> 
<dd>matches the file's owner</dd> 
<dt><b>GROUP@</b></dt> 
<dd>matches the file's group</dd> 
<dt><b>EVERYONE@</b></dt> 
<dd>always matches. (Note this is different from the &quot;other&quot; used in mode bits or POSIX ACLs, which does not match the file's owner or group.)</dd>
</dl> <h3>ACE PERMISSIONS:</h3>
<p>There are a variety of different ACE <i>permissions</i> (13 for files, 14 for directories), each represented by a single character. An ACE should have one or more of the following <i>permissions</i> specified:</p>
<dl> 
<dt><b>r</b></dt> 
<dd>read-data (files) / list-directory (directories)</dd> 
<dt><b>w</b></dt> 
<dd>write-data (files) / create-file (directories)</dd> 
<dt><b>a</b></dt> 
<dd>append-data (files) / create-subdirectory (directories)</dd> 
<dt><b>x</b></dt> 
<dd>execute (files) / change-directory (directories)</dd> 
<dt><b>d</b></dt> 
<dd>delete - delete the file/directory. Some servers will allow a delete to occur if either this <i>permission</i> is set in the file/directory or if the delete-child <i>permission</i> is set in its parent directory.</dd> 
<dt><b>D</b></dt> 
<dd>delete-child - remove a file or subdirectory from within the given directory (directories only)</dd> 
<dt><b>t</b></dt> 
<dd>read-attributes - read the attributes of the file/directory.</dd> 
<dt><b>T</b></dt> 
<dd>write-attributes - write the attributes of the file/directory.</dd> 
<dt><b>n</b></dt> 
<dd>read-named-attributes - read the named attributes of the file/directory.</dd> 
<dt><b>N</b></dt> 
<dd>write-named-attributes - write the named attributes of the file/directory.</dd> 
<dt><b>c</b></dt> 
<dd>read-ACL - read the file/directory NFSv4 ACL.</dd> 
<dt><b>C</b></dt> 
<dd>write-ACL - write the file/directory NFSv4 ACL.</dd> 
<dt><b>o</b></dt> 
<dd>write-owner - change ownership of the file/directory.</dd> 
<dt><b>y</b></dt> 
<dd>synchronize - allow clients to use synchronous I/O with the server.  </dd>
</dl> <h2>INHERITANCE FLAGS COMMENTARY</h2>
<p>Inheritance <i>flags</i> can be divided into two categories: &quot;primary&quot; (file-inherit and directory-inherit); and &quot;secondary&quot; (no-propagate-inherit and inherit-only), which are significant only insofar as they affect the two &quot;primary&quot; <i>flags</i>.</p>
<p>The no-propagate-inherit and inherit-only <i>flags</i> can be tricky to remember: the former determines whether or not a new child directory's inherited ACE is itself heritable by a grandchild subdirectory; the latter determines whether or not a heritable ACE affects the parent directory itself (in addition to being heritable). They can be used in-tandem.</p>
<p>When a subdirectory inherits an ACE from its parent directory's ACL, this can happen in one of two different ways, depending on the server implementation:</p>
<dl> 
<dt>-</dt> 
<dd>In the simple case, that exact same ACE is set in the subdirectory's ACL.</dd> 
<dt>-</dt> 
<dd>In the other case, two different ACEs will instead be set in the subdirectory's ACL: one with all inheritance <i>flags</i> removed, and one with the inherit-only <i>flag</i> added. The former is the &quot;effective&quot; inherited ACE (used in the subdirectory's own permissions checks); the latter is the &quot;heritable&quot; inherited ACE (when the subdirectory has directories created within it, they inherit it). This approach makes it easier to modify access rights to the subdirectory itself without modifying its heritable ACEs. The Linux kernel server uses this approach.</dd>
</dl> <h2>A WARNING ABOUT DENY ACES</h2>
<p>Deny ACEs should be avoided whenever possible. Although they are a valid part of NFSv4 ACLs, Deny ACEs can be confusing and complicated. This stems primarily from the fact that, unlike POSIX ACLs and CIFS ACLs, the ordering of ACEs within NFSv4 ACLs affects how they are evaluated.</p>
<p>First, it is important to note that (despite some unfortunate ambiguity in <i>RFC3530</i>) NFSv4 ACLs are &quot;default-deny&quot; in practice. That is, if a <i>permission</i> is not explicitly granted, it is denied.</p>
<p>In general, when a <i>principal</i> is attempting to perform an action over NFSv4 which requires one or more <i>permissions</i>, an access check is performed. The NFSv4 ACL (assuming one is present) is evaluated ACE-by-ACE until every one of those <i>permissions</i> has been addressed, or until the end of the ACL is reached. If every requisite <i>permission</i> was granted by Allow ACEs and was not forbidden by Deny ACEs (see next paragraph), the action is allowed to proceed. Otherwise, the action is forbidden.</p>
<p>Note that each requisite <i>permission</i> is only addressed once -- that is, after a <i>permission</i> has been explicitly Allowed or Denied once during an access check, any subsequent ACEs in the ACL which affect that <i>permission</i> are no longer considered. This often introduces problematic ordering issues when Deny ACEs are present.</p>
<p>Additionally, in some cases Group-Deny ACEs can be difficult (if not impossible) to enforce, since a server might not know about all of a given <i>principal</i>'s memberships in remote groups, e.g.</p>
<p>Because NFSv4 ACLs are &quot;default-deny&quot;, the use of Deny ACEs can (and should) be avoided entirely in most cases.</p> <h2>AUTHORS</h2>
<p>Tools for viewing and manipulating NFSv4 ACLs, <b>nfs4_getfacl</b> and <b>nfs4_setfacl</b>, were written by people at CITI, the Center for Information Technology Integration (<i>http://www.citi.umich.edu</i>). This manpage was written by David Richter and J. Bruce Fields.</p> <h2>CONTACT</h2>
<p>Please send bug reports, feature requests, and comments to &lt;<i>linux-nfs@vger.kernel.org</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nfs4_getfacl/">nfs4_getfacl</a></b>(1), <b><a href="/docs/linux/man/1-nfs4_setfacl/">nfs4_setfacl</a></b>(1), <i>RFC3530</i> (NFSv4.0), NFSv4.1 Minor Version Draft.</p>
