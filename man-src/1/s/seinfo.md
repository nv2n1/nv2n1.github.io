---

title: "seinfo(1)"
name: "seinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seinfo/"
description: "seinfo – SELinux policy information tool"
---

<p>seinfo – SELinux policy information tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>seinfo [OPTIONS] [EXPRESSION] [POLICY]</code></pre><h2>DESCRIPTION</h2>
<p><b>seinfo</b> allows the user to query the components of a SELinux policy.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If no policy file is provided, <b>seinfo</b> will search for the policy running on the current system. If no policy can be found, <b>seinfo</b> will print an error message and exit.</p>
 <h2>EXPRESSIONS</h2>
<p>One or more of the following component types can be queried. If no expressions are provided, policy statistics will be printed.</p>
<dl> 
<dt>-a [ATTR], --attribute [ATTR]</dt> 
<dd>Print a list of type attributes or, if ATTR is provided, print the named attribute. With <i>-x</i>, print a list of types assigned to each displayed attribute.</dd> 
<dt>-b [BOOL], --bool [BOOL]</dt> 
<dd>Print a list of Booleans or, if BOOL is provided, print the named boolean. With <i>-x</i>, print the statement of each displayed conditional boolean.</dd> 
<dt>-c [CLASS], --class [CLASS]</dt> 
<dd>Print a list of object classes or, if CLASS is provided, print the named object class. With <i>-x</i>, print a list of permissions for each displayed object class.</dd> 
<dt>-r [ROLE], --role [ROLE]</dt> 
<dd>Print a list of roles or, if NAME is provided, print the named role. With <i>-x</i>, print the statement for each displayed role.</dd> 
<dt>-t [TYPE], --type [TYPE]</dt> 
<dd>Print a list of types or, if TYPE is provided, print the named type. With <i>-x</i>, print a list of attributes which include each displayed type.</dd> 
<dt>-u [USER], --user [USER]</dt> 
<dd>Print a list of users or, if USER is provided, print the named user. With <i>-x</i>, print a list of statement for each displayed user.</dd> 
<dt>--category [CAT]</dt> 
<dd>Print a list of categories or, if CAT is provided, print the named category. With <i>-x</i>, print a list of sensitivities with which each displayed category may be associated.</dd> 
<dt>--common [COMMON]</dt> 
<dd>Print a list of common permission sets or, if COMMON is provided, print the named common. With <i>-x</i>, print a list of permissions in the set.</dd> 
<dt>--constrain [CLASS]</dt> 
<dd>Print a list of constraints and MLS constraints statements or, if CLASS is provided, print all constraints for the named object class. There is no expanded information for this component.</dd> 
<dt>--default [CLASS]</dt> 
<dd>Print a list of default_* statements or, if CLASS is provided, print all default_* statements for the named object class. There is no expanded information for this component.</dd> 
<dt>--fs_use [FS_TYPE]</dt> 
<dd>Print a list of fs_use_* statements or, if FS_TYPE is provided, print the statement for the named filesystem type. There is no expanded information for this component.</dd> 
<dt>--genfscon [FS_TYPE]</dt> 
<dd>Print a list of genfscon statements or, if FS_TYPE is provided, print the statement for the named filesystem type. There is no expanded information for this component.</dd> 
<dt>--ibpkeycon [PKEY[-PKEY]]</dt> 
<dd>Print a list of InfiniBand partition key contexts.</dd> 
<dt>--ibendportcon [NAME]</dt> 
<dd>Print a list of InfiniBand endport contexts.</dd> 
<dt>--initialsid [NAME]</dt> 
<dd>Print a list of initial SIDs or, if NAME is provided, print the named initial SID. With <i>-x</i>, print the context assigned to each displayed SID.</dd> 
<dt>--netifcon [DEVICE]</dt> 
<dd>Print a list of netif contexts or, if DEVICE is provided, print the named statement for the interface. There is no expanded information for this component.</dd> 
<dt>--nodecon [ADDR]</dt> 
<dd>Print a list of node contexts or, if ADDR is provided, print the named statement for the node with address. There is no expanded information for this component.</dd> 
<dt>--permissive [TYPE]</dt> 
<dd>Print permissive types or, if TYPE is specified, print the named statement if it is permissive. There is no expanded information for this component.</dd> 
<dt>--polcap [NAME]</dt> 
<dd>Print policy capabilities or, if NAME is specified, print the named capability, if enabled. With <i>-x</i>, print the statement.</dd> 
<dt>--portcon [PORTNUM[-PORTNUM]]</dt> 
<dd>Print a list of port contexts or, if PORT or PORT range is provided, print the named statement for the port/port range. There is no expanded information for this component.</dd> 
<dt>--sensitivity [SENS]</dt> 
<dd>Print a list of sensitivities or, if SENS is provided, print the named sensitivity. With <i>-x</i>, print the statement for each sensitivity.</dd> 
<dt>--typebounds [BOUND_TYPE]</dt> 
<dd>Print a list of typebounds statements or, if BOUND_TYPE is provided, print the statement for the named bound type. There is no expanded information for this component.</dd> 
<dt>--validatetrans [CLASS]</dt> 
<dd>Print a list of validatetrans and MLS validatetrans rules or, if CLASS is provided, print all constraints for the named object class. There is no expanded information for this component.</dd> 
<dt>--all</dt> 
<dd>Print all components.  </dd> 
<dt><b> Xen Component Queries: </b></dt> 
 
<dt>--ioportcon</dt> 
<dd>Print all ioportcon statements.</dd> 
<dt>--iomemcon</dt> 
<dd>Print all iomemcon statements.</dd> 
<dt>--pcidevicecon</dt> 
<dd>Print all pcidevicecon statements.</dd> 
<dt>--pirqcon</dt> 
<dd>Print all pirqcon statements.</dd> 
<dt>--devicetreecon</dt> 
<dd>Print all devicetreecon statements.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-x, --expand</dt> 
<dd>Print additional details for each component matching the expression. See the description of each component for the details this option will provide.</dd> 
<dt>--flat</dt> 
<dd>Exclude headers and indentation in output.</dd> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List aliases of and attributes assigned to type httpd_t
# seinfo -t httpd_t -x
List all executable types (all types assigned to &quot;exec_type&quot; attribute)
# seinfo -a exec_type -x
List all constrains and mlsconstrains for class &quot;file&quot;
# seinfo --constrain file
</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), <a href="/docs/linux/man/1-sediff/">sediff</a>(1), sedta(1), seinfoflow(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
