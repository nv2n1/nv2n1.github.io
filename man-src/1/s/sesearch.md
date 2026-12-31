---

title: "sesearch(1)"
name: "sesearch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sesearch/"
description: "sesearch – SELinux policy query tool"
---

<p>sesearch – SELinux policy query tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>sesearch [OPTIONS] [OPTIONS] [EXPRESSION] [POLICY]</code></pre><h2>DESCRIPTION</h2>
<p><b>sesearch</b> allows the user to search the rules in a SELinux policy.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If no policy file is provided, <b>sesearch</b> will search for the policy running on the current system. If no policy can be found, <b>sesearch</b> will print an error message and exit.</p>
 <h2>EXPRESSIONS</h2>
<p>The user may specify an expression containing values for a given field(s) in a rule. If no expression is specified or if none of the specified fields apply to a given rule type, all rules of that type are considered to match the expression.</p>
 <h3>Type Enforcement Rule Types</h3>
<dl> 
<dt>-A</dt> 
<dd>Find allow and allowxperm rules.</dd> 
<dt>--allow</dt> 
<dd>Find allow rules.</dd> 
<dt>--auditallow</dt> 
<dd>Find auditallow rules.</dd> 
<dt>--dontaudit</dt> 
<dd>Find dontaudit rules.</dd> 
<dt>--allowxperm</dt> 
<dd>Find allowxperm rules.</dd> 
<dt>--auditallowxperm</dt> 
<dd>Find auditallowxperm rules.</dd> 
<dt>--dontauditxperm</dt> 
<dd>Find dontauditxperm rules.</dd> 
<dt>-T, --type_transition</dt> 
<dd>Find type_transition rules.</dd> 
<dt>--type_member</dt> 
<dd>Find type_member rules.</dd> 
<dt>--type_change</dt> 
<dd>Find type_change rules.  </dd>
</dl> <h3>RBAC Rule Types</h3>
<dl> 
<dt>--role_allow</dt> 
<dd>Find role allow rules.</dd> 
<dt>--role_transition</dt> 
<dd>Find role_transition rules.</dd> 
<dt>Note: TE/MLS rule searches cannot be mixed with RBAC rule searches</dt> 

</dl> <h3>MLS Rule Types</h3>
<dl> 
<dt>--range_transition</dt> 
<dd>Find range_transition rules.  </dd>
</dl> <h3>Rule Fields</h3>
<dl> 
<dt>-s NAME, --source NAME</dt> 
<dd>Find rules with NAME as their source type/role.</dd> 
<dt>-t NAME, --target NAME</dt> 
<dd>Find rules with NAME as their target type/role.</dd> 
<dt>-D NAME, --default NAME</dt> 
<dd>Find rules with NAME as their default type/role/level.</dd> 
<dt>-c NAME, --class NAME</dt> 
<dd>Find rules with NAME as their object class.</dd> 
<dt>-p P1[,P2,...] --perm P1[,P2...]</dt> 
<dd>Find rules with at least one of the specified permissions. Multiple permissions may be specified as a comma-separated list.</dd> 
<dt>-b BOOL[,B2,...], --bool BOOL[,B2,...]</dt> 
<dd>Find conditional rules with the named Boolean in their conditional expression. Multiple Booleans may be specified as a comma-separated list. This option will include rules in both the true and false lists of the conditional.  </dd>
</dl> <h3>Search Options</h3>
<p>The following additional options modify how the search is performed.</p>
<dl> 
<dt>-ds</dt> 
<dd>A matching rule must have the specified source attribute/type/role explicitly, instead of matching by attribute contents.</dd> 
<dt>-dt</dt> 
<dd>A matching rule must have the specified target attribute/type/role explicitly, instead of matching by attribute contents.</dd> 
<dt>-eb</dt> 
<dd>A matching rule must have all specified Booleans, instead of matching any of the specified Boolean.</dd> 
<dt>-ep</dt> 
<dd>A matching rule must have exactly the specified permissions, instead of matching any of the specified permission.</dd> 
<dt>-ex</dt> 
<dd>A matching rule must have exactly the specified extended permissions, instead of matching any listed extended permission.</dd> 
<dt>-Sp</dt> 
<dd>A matching rule must have permissions where are a superset of the specified permissions, instead of matching any of the permissions.</dd> 
<dt>-rs</dt> 
<dd>Use regular expression for matching the source type/role.</dd> 
<dt>-rt</dt> 
<dd>Use regular expression for matching the target type/role.</dd> 
<dt>-rc</dt> 
<dd>Use regular expression for matching the object class.</dd> 
<dt>-rd</dt> 
<dd>Use regular expression for matching the default type/role.</dd> 
<dt>-rb</dt> 
<dd>Use regular expression for matching Booleans.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List allow (and allowxperm) rules for accessing files labeled container_file_t from domains with attribute container_domain
# sesearch -A -s container_domain -t container_file_t -c file
List allow and dontaudit rules for accessing chr_files labeled container_file_t, that are controlled by boolean container_use_devices
# sesearch -A --dontaudit -t container_file_t -c chr_file -b container_use_devices
List dontaudit rules assigned via application_domain_type attribute (rules concerning specific types with that attribute are excluded)
# sesearch --dontaudit -s application_domain_type -ds
</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), <a href="/docs/linux/man/1-sediff/">sediff</a>(1), sedta(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), seinfoflow(1)</p>
