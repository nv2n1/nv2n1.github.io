---
title: "sge_access_list(5)"
name: "sge_access_list"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_access_list/"
description: "access_list – Grid Engine access list file format"
---

<p>access_list – Grid Engine access list file format</p> <h2>DESCRIPTION</h2>
<p>Access lists are used in Grid Engine to define access permissions of users to queues (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)), parallel environments (see <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5)), execution hosts (see <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5)), or the whole cluster ( see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)). A list of currently configured access lists can be displayed via the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) <b>-sul</b> option. The contents of each access list can shown via the <b>-su</b> switch. The output follows the <i>access_list</i> format description. New access lists can be created and existing ones can be modified via the <b>-au</b> and <b>-du</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>Departments are a special form of access list that additionally allow assignment of functional shares and override tickets.</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>The following list of <i>access_list</i> parameters specifies the <i>access_list</i> content:</p> <h3><b>name</b></h3>
<p>The name of the access list in the format for <i>userset_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h3><b>type</b></h3>
<p>The type of the access list, currently one of <i>ACL,</i> or <i>DEPT</i> or a combination of both in a comma-separated list. Depending on this parameter, the access list can be used as an access list only, or as a department.</p> <h3><b>oticket</b></h3>
<p>The number of override tickets currently assigned to the department.</p> <h3><b>fshare</b></h3>
<p>The current functional share of the department.</p> <h3><b>entries</b></h3>
<p>A comma-separated list of those UNIX users (see <i>user_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5)) or those primary UNIX groups that are assigned to the access list or the department. Only a user's primary UNIX group is used; secondary groups are ignored. Only symbolic names are allowed. A group is differentiated from a user name by prefixing the group name with a '@' sign. Pure access lists allow listing any user or group in any access list.</p>
<p>When using departments, each user or group may only be listed in one department, in order to ensure a unique assignment of jobs to departments. If the <i>defaultdepartment</i> is defined, it is assigned to jobs whose users do not match with any of the users or groups listed under <i>entries</i>.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
