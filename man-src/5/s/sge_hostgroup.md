---
title: "sge_hostgroup(5)"
name: "sge_hostgroup"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_hostgroup/"
description: "hostgroup – host group entry file format"
---

<p>hostgroup – host group entry file format</p> <h2>DESCRIPTION</h2>
<p>A host group entry is used to merge host names to groups. Each host group entry file defines one group. Inside a group definition file you can also reference groups. These groups are called subgroups. A subgroup is referenced by the sign &quot;@&quot; as first character of the name.</p>
<p>A list of currently-configured host group entries can be displayed via the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) <b>-shgrpl</b> option. The contents of each listed host group entry can be shown via the <b>-shgrp</b> switch. The output follows the <i>hostgroup</i> format description. New host group entries can be created and existing can be modified via the <b>-ahgrp</b>, <b>-mhgrp</b>, <b>-dhgrp</b> and <b>-?attr</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>A host group entry contains the following parameters:</p> <h3><b>group_name</b></h3>
<p>The group_name defines the host group name. Host group names have to begin with an '@' character as explained for <i>hostgroup_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h3><b>hostlist</b></h3>
<p>The names of all hosts and host groups (see <i>host_identifier</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5)) which are members of the group. Only whitespace is allowed as list separators. The default value for this parameter is NONE.</p>
<p>Note, if the first character of the <i>host_identifier</i> is an &quot;@&quot; sign the name is used to reference a <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5) which is taken as a subgroup of this group.</p>
 <h2>EXAMPLE</h2>
<p>This is a typical host group entry:</p>

<p>group_name @bigMachines</p>
<p>hostlist @solaris64 @solaris32 fangorn balrog</p>
<p>The entry will define a new host group called <b>@bigMachines</b>. In this host group are the host <b>fangorn</b>, <b>balrog</b> and all members of the host groups <b>@solaris64</b> and <b>@solaris32</b>.</p>

 <h2>SEE ALSO</h2>
<p><i>sge__types</i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
