---

title: "sediff(1)"
name: "sediff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sediff/"
description: "sediff – SELinux policy difference tool"
---

<p>sediff – SELinux policy difference tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>sediff [OPTIONS] [EXPRESSION] POLICY1 POLICY2</code></pre><h2>DESCRIPTION</h2>
<p>Determine the differences between two SELinux policies.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If not provided, <b>sediff</b> will print an error message and exit.</p>
 <h2>EXPRESSIONS</h2>
<p>The user may specify an expression listing the policy elements to differentiate. If not provided, all supported policy elements are examined.</p> <h3>Component Differences</h3>
<dl> 
<dt>--common</dt> 
<dd>Find differences in common permission sets.</dd> 
<dt>-c, --class</dt> 
<dd>Find differences in object classes.</dd> 
<dt>-t, --type</dt> 
<dd>Find differences in attributes associated with types.</dd> 
<dt>-a, --attribute</dt> 
<dd>Find differences in types assigned to attributes.</dd> 
<dt>-r, --role</dt> 
<dd>Find differences in types authorized for roles.</dd> 
<dt>-u, --user</dt> 
<dd>Find differences in roles authorized for users.</dd> 
<dt>-b, --bool</dt> 
<dd>Find differences in the default values of booleans.</dd> 
<dt>--sensitivity</dt> 
<dd>Find differences in sensitivity definitions.</dd> 
<dt>--category</dt> 
<dd>Find differences in category definitions.</dd> 
<dt>--level</dt> 
<dd>Find differences in MLS level definitions.  </dd>
</dl> <h3>Type Enforcement Rule Differences</h3>
<dl> 
<dt>-A</dt> 
<dd>Find differences in allow and allowxperm rules.</dd> 
<dt>--allow</dt> 
<dd>Find differences in allow rules.</dd> 
<dt>--auditallow</dt> 
<dd>Find differences in auditallow rules.</dd> 
<dt>--dontaudit</dt> 
<dd>Find differences in dontaudit rules.</dd> 
<dt>--allowxperm</dt> 
<dd>Find differences in allowxperm rules.</dd> 
<dt>--auditallowxperm</dt> 
<dd>Find differences in auditallowxperm rules.</dd> 
<dt>--dontauditxperm</dt> 
<dd>Find differences in dontauditxperm rules.</dd> 
<dt>-T, --type_trans</dt> 
<dd>Find differences in type_transition rules.</dd> 
<dt>--type_member</dt> 
<dd>Find differences in type_member rules.</dd> 
<dt>--type_change</dt> 
<dd>Find differences in type_change rules.  </dd>
</dl> <h3>RBAC Rule Differences</h3>
<dl> 
<dt>--role_allow</dt> 
<dd>Find differences in role allow rules.</dd> 
<dt>--role_trans</dt> 
<dd>Find differences in role_transition rules.  </dd>
</dl> <h3>MLS Rule Differences</h3>
<dl> 
<dt>--range_trans</dt> 
<dd>Find differences in range_transition rules.  </dd>
</dl> <h3>Constraint Differences</h3>
<dl> 
<dt>--constrain</dt> 
<dd>Find differences in constrain rules.</dd> 
<dt>--mlsconstrain</dt> 
<dd>Find differences in mlsconstrain rules.</dd> 
<dt>--validatetrans</dt> 
<dd>Find differences in validatetrans rules.</dd> 
<dt>--mlsvalidatetrans</dt> 
<dd>Find differences in mlsvalidatetrans rules.  </dd>
</dl> <h3>Labeling Statement Differences</h3>
<dl> 
<dt>--ibendportcon</dt> 
<dd>Find differences in ibendportcon (InfiniBand endport context) statements.</dd> 
<dt>--ibpkeycon</dt> 
<dd>Find differences in ibpkeycon (InfiniBand partition key context) statements.</dd> 
<dt>--initialsid</dt> 
<dd>Find differences in initial SID statements.</dd> 
<dt>--fs_use</dt> 
<dd>Find differences in fs_use_* statements.</dd> 
<dt>--genfscon</dt> 
<dd>Find differences in genfscon statements.</dd> 
<dt>--netifcon</dt> 
<dd>Find differences in netifcon statements.</dd> 
<dt>--nodecon</dt> 
<dd>Find differences in nodecon statements.</dd> 
<dt>--portcon</dt> 
<dd>Find differences in portcon statements.  </dd>
</dl> <h3>Other Differences</h3>
<dl> 
<dt>--default</dt> 
<dd>Find differences in default_* statements.</dd> 
<dt>--property</dt> 
<dd>Find differences in policy properties. Only applicable for binary policies (policy version, MLS enabled/disabled, unknown permissions setting).</dd> 
<dt>--polcap</dt> 
<dd>Find differences in policy capabilities.</dd> 
<dt>--typebounds</dt> 
<dd>Find differences in typebound statements.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--stats</dt> 
<dd>Print difference statistics only.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>DIFFERENCES</h2>
<p><b>sediff</b> categorizes differences in policy elements into one of three forms.</p> <dl> 
<dt>added</dt> 
<dd>The element exists only in the modified policy.</dd> 
<dt>removed</dt> 
<dd>The element exists only in the original policy.</dd> 
<dt>modified</dt> 
<dd>The element exists in both policies but its semantic meaning has changed. For example, a class is modified if one or more permissions are added or removed.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show differences in boolean settings
# sediff -b /backup/policy.33 /etc/selinux/targeted/policy/policy.33
Show statistics for allow and allowxperm rule changes (how many rules where added, removed, or modified)
#sediff -A --stats /backup/policy.33 /etc/selinux/targeted/policy/policy.33
</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), sedta(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), seinfoflow(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
