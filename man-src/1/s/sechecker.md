---

title: "sechecker(1)"
name: "sechecker"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sechecker/"
description: "sechecker – Configuration-driven automated SELinux policy analysis"
---

<p>sechecker – Configuration-driven automated SELinux policy analysis</p>
 <h2>SYNOPSIS</h2>
<pre><code>sechecker [OPTIONS] config.ini [POLICY]</code></pre><h2>DESCRIPTION</h2>
<p><b>sechecker</b> is an automated SELinux policy analysis tool. It uses a configuration file to define one or more analysis checks.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If not provided, <b>sechecker</b> will attempt to locate and open the current policy running on the system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-o &lt;path&gt;</dt> 
<dd>Output the results to the specified path instead of stdout.</dd> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>RETURN CODES</h2>
<p><b>sechecker</b> has the following return codes:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>All checks passed.</dd> 
<dt><b>1</b></dt> 
<dd>One or more checks failed.</dd> 
<dt><b>2</b></dt> 
<dd>Error in the configuration file.</dd> 
<dt><b>3</b></dt> 
<dd>Other errors, such as policy open error.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file is in the .ini format. Each section is considered a check, with the configuration section name being the name of the check. All checks have the following options:</p>

<dl> 
<dt>check_type = &lt;name&gt;</dt> 
<dd>This selects the type of test be be used in this check. This is required.</dd> 
<dt>desc = &lt;text&gt;</dt> 
<dd>This is an optional text field. If set, the contents are printed in the output and is typically used to explain the purpose of the check.</dd> 
<dt>disable = &lt;text&gt;</dt> 
<dd>This is an optional text field. If it is set, the check will not run and the contents of this text will be added to the report to explain why the check was not ran.  </dd>
</dl> <h2>TYPE ENFORCEMENT ALLOW RULE ASSERTION</h2>
<p>This checks for the nonexistence of type enforcement allow rules. The check_type is <b>assert_te</b>. It will run the query and any unexpected results from the query, removing any exempted sources or targets, will be listed as failures. Any expected results that are not seen will also be listed as failures. If a rule has an empty attribute, rendering it useless, it will be ignored. If a rule has an attribute, it will be considered a failure unless all of the member types are exempted.</p>

<p>Criteria options:</p>
<dl> 
<dt>source = &lt;type or type attribute&gt;</dt> 
<dd>The source type/attribute criteria for the query.</dd> 
<dt>target = &lt;type or type attribute&gt;</dt> 
<dd>The target type/attribute criteria for the query.</dd> 
<dt>tclass = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of object class criteria for the query.</dd> 
<dt>perms = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of permissions for the query.  </dd>
</dl>
<p><b>At least one of the above options must be set in this check.</b></p>

<p>Additional Options:</p>

<dl> 
<dt>expect_source = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Each of these types must be seen as the source of a rule that matches the criteria. At the end of the query, each unseen type in this list will be reported as a failure. This is optional.</dd> 
<dt>expect_target = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Each of these types must be seen as the target of a rule that matches the criteria. At the end of the query, each unseen type in this list will be reported as a failure. This is optional.</dd> 
<dt>exempt_source = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the source will be ignored. This is optional.</dd> 
<dt>exempt_target = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the target will be ignored. This is optional.  </dd>
</dl>
<p><b>Note:</b> If a rule has an attribute source, all of the member types must be in the expect_source list or exempt_source list to pass. Similarly, if a rule has an attribute target, all of the member types must be in the expect_target list or exempt_target list to pass.</p>
 <h2>ROLE BASED ACCESS CONTROL ALLOW RULE ASSERTION</h2>
<p>This checks for the nonexistence of role based access control (RBAC) allow rules. The check_type is <b>assert_rbac</b>. It will run the query and any unexpected results from the query, removing any exempted sources or targets, will be listed as failures. Any expected results that are not seen will also be listed as failures.</p>

<p>Criteria options:</p>
<dl> 
<dt>source = &lt;role</dt> 
<dd>The source role criteria for the query.</dd> 
<dt>target = &lt;role&gt;</dt> 
<dd>The target role criteria for the query.  </dd>
</dl>
<p><b>At least one of the above options must be set in this check.</b></p>

<p>Additional Options:</p>

<dl> 
<dt>expect_source = &lt;role&gt;[ ....]</dt> 
<dd>A space-separated list of roles. Each of these roles must be seen as the source of a rule that matches the criteria. At the end of the query, each unseen role in this list will be reported as a failure. This is optional.</dd> 
<dt>expect_target = &lt;role&gt;[ ....]</dt> 
<dd>A space-separated list of roles. Each of these roles must be seen as the target of a rule that matches the criteria. At the end of the query, each unseen role in this list will be reported as a failure. This is optional.</dd> 
<dt>exempt_source = &lt;role&gt;[ ....]</dt> 
<dd>A space-separated list of roles. Rules with these as the source will be ignored. This is optional.</dd> 
<dt>exempt_target = &lt;role&gt;[ ....]</dt> 
<dd>A space-separated list of roles. Rules with these as the target will be ignored. This is optional.  </dd>
</dl> <h2>EMPTY TYPE ATTRIBUTE ASSERTION</h2>
<p>This checks that the specified attribute is empty. This can optionally be set to also pass if the attribute does not exist. The check_type is <b>empty_typeattr</b>.</p>

<p>Options:</p>
<dl> 
<dt>attr = &lt;type attribute&gt;</dt> 
<dd>The type attribute to check. This is required.</dd> 
<dt>missing_ok = &lt;type attribute&gt;</dt> 
<dd>Consider the check passing if the attribute does not exist. This is optional. Default is false.  </dd>
</dl> <h2>READ-ONLY EXECUTABLES ASSERTION</h2>
<p>This checks that all file types that are executable are read-only. The check_type is <b>ro_execs</b>.</p>

<p>Options:</p>
<dl> 
<dt>exempt_file = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. These will not be considered executable. This is optional.</dd> 
<dt>exempt_exec_domain = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the source will be ignored if they allow file execute permission. This is optional.</dd> 
<dt>exempt_write_domain = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the source will be ignored if they allow file write or append permissions on types determined executable. This is optional.  </dd>
</dl> <h2>READ-ONLY KERNEL MODULES ASSERTION</h2>
<p>This checks that all file types that are for kernel modules are read-only. The check_type is <b>ro_kmods</b>.</p>

<p>Options:</p>
<dl> 
<dt>exempt_file = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. These will not be considered kernel modules. This is optional.</dd> 
<dt>exempt_load_domain = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the source will be ignored if they allow kernel module loading permission. This is optional.</dd> 
<dt>exempt_write_domain = &lt;type or type attribute&gt;[ ....]</dt> 
<dd>A space-separated list of types and type attributes. Rules with these as the source will be ignored if they allow file write or append permissions on types determined to be kernel modules. This is optional.  </dd>
</dl> <h2>CONFIGURATION EXAMPLES</h2>
<p><b>Example 1. A check called &quot;no_unconfined&quot; that will determine if the</b> <b>domain_unconfined_type attribute is empty or missing.</b></p>
 <pre>[no_unconfined]
check_type = empty_typeattr
desc = Verify that the domain_unconfined_type attribute is missing or empty.
attr = domain_unconfined_type
missing_ok = True</pre> 
<p><b>Example 2. A check called &quot;ro_execs&quot; that will determine if all</b> <b>executable types are read-only.</b></p>
 <pre>[ro_execs]
check_type = ro_execs
desc = Verify that the all executables and libraries are read-only.</pre> 
<p><b>Example 3. A check called &quot;execheap&quot; that will determine that</b> <b>there are no domains with the execheap permission except for</b> <b>unconfined_execheap_t.</b></p>
 <pre>[execheap]
check_type = assert_te
desc = Verify no domains have executable heap.
tclass = process
perms = execheap
exempt_source = unconfined_execheap_t</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;chpebeni@linux.microsoft.com&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), <a href="/docs/linux/man/1-sediff/">sediff</a>(1), sedta(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), seinfoflow(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
