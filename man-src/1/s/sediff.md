---

title: "sediff(1)"
name: "sediff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sediff/"
description: "sediff – SELinux policy difference tool"
---

<p> sediff &#8211; SELinux policy difference tool</p>
<h2>SYNOPSIS</h2>
<p> <code>sediff</code> [OPTIONS] [EXPRESSION] ORIGINAL_POLICY ; MODIFIED_POLICY</p>
<h2>DESCRIPTION</h2>
<p> <code>sediff</code> allows the user to inspect the semantic differences between two SELinux policies.</p>
<h2>POLICY</h2>
<p> <code>sediff</code> supports loading SELinux policies in one of four formats.</p>
<dl>
<dt>source</dt>
<dd> A single text file containing policy source for versions 12 through 21. This file is usually named policy.conf.</dd>
<dt>binary</dt>
<dd> A single file containing a monolithic kernel binary policy for versions 15 through 21. This file is usually named by version &#8211; for example, policy.20.</dd>
<dt>modular</dt>
<dd> A list of policy packages each containing a loadable policy module. The first module listed must be a base module.</dd>
<dt>policy list</dt>
<dd> A single text file containing all the information needed to load a policy, usually exported by SETools graphical utilities.</dd></dl>
<p> Policies do not need to be the same format. If not provided <code>sediff</code> will print an error message and exit.</p>
<h2>EXPRESSIONS</h2>
<p> The user may specify an expression listing the policy elements to differentiate. If not provided, all supported policy elements sans neverallows are examined.</p>
<dl>
<dt>-c, --class</dt>
<dd> Find differences in permissions assigned to object classes and common permission sets.</dd>
<dt>--level</dt>
<dd> Find differences in categories authorized for MLS levels.</dd>
<dt>--category</dt>
<dd> Find differences in category definitions.</dd>
<dt>-t, --type</dt>
<dd> Find differences in attributes associated with types.</dd>
<dt>-a, --attribute</dt>
<dd> Find differences in types assigned to attributes.</dd>
<dt>-r, --role</dt>
<dd> Find differences in types authorized for roles.</dd>
<dt>-u, --user</dt>
<dd> Find differences in roles authorized for users.</dd>
<dt>-b, --bool</dt>
<dd> Find differences in the default values of booleans.</dd>
<dt>-A, --allow</dt>
<dd> Find differences in allow rules.</dd>
<dt>--auditallow</dt>
<dd> Find differences in auditallow rules.</dd>
<dt>--dontaudit</dt>
<dd> Find differences in dontaudit rules.</dd>
<dt>--neverallow</dt>
<dd> Find differences in neverallow rules.</dd>
<dt>--type_trans</dt>
<dd> Find differences in type_transition rules.</dd>
<dt>--type_member</dt>
<dd> Find differences in type_member rules.</dd>
<dt>--type_change</dt>
<dd> Find differences in type_change rules.</dd>
<dt>--role_trans</dt>
<dd> Find differences in role_transition rules. This includes differences in the default role.</dd>
<dt>--role_allow</dt>
<dd> Find differences in role allow rules.</dd>
<dt>--range_trans</dt>
<dd> Find differences in range_transition rules. This includes differences in the target MLS range.</dd></dl>
<h2>OPTIONS</h2>
<dl>
<dt>-q, --quiet</dt>
<dd> If there are no differences for elements of a given kind, suppress status output for that kind of element.</dd>
<dt>--stats</dt>
<dd> Print difference statistics only.</dd>
<dt>-h, --help</dt>
<dd> Print help information and exit.</dd>
<dt>-V, --version</dt>
<dd> Print version information and exit.</dd></dl>
<h2>DIFFERENCES</h2>
<p> <code>sediff</code> categorizes differences in policy elements into one of three forms.</p>
<dl>
<dl>
<dt>added</dt>
<dd> The element exists only in the modified policy.</dd>
<dt>removed</dt>
<dd> The element exists only in the original policy.</dd>
<dt>modified</dt>
<dd> The element exists in both policies but its semantic meaning has changed. For example, a class is modified if one or more permissions are added or removed.</dd></dl>
</dl>
<p> For all rules with types as their source or target, two additional forms of difference are recognized. This helps distinguish differences due to new types from differences in rules for existing types.</p>
<dl>
<dl>
<dt>added, new type</dt>
<dd> The rule exists only in the modified policy; furthermore, one or more of the types in the rule do not exist in the original policy.</dd>
<dt>removed, missing type</dt>
<dd> The rule exists only in the original policy; furthermore, one or more of the types in the rule do not exist in the modified policy.</dd></dl>
</dl>
<h2>NOTE</h2>
<p> Most shells interpret the semicolon as a metacharacter, thus requiring a backslash like so: <code>sediff original.policy \; modified.policy</code></p>
<h2>AUTHOR</h2>
<p> This manual page was written by Jeremy A. Mowery &lt;jmowery [at] tresys.com&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright(C) 2004-2007 Tresys Technology, LLC</p>
<h2>BUGS</h2>
<p> Please report bugs via an email to setools-bugs [at] tresys.com.</p>
<h2>SEE ALSO</h2>
<p> sediffx(1) </p>
