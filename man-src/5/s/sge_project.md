---
title: "sge_project(5)"
name: "sge_project"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_project/"
description: "project – Grid Engine project entry file format"
---

<p>project – Grid Engine project entry file format</p> <h2>DESCRIPTION</h2>
<p>Jobs can be submitted to projects, and a project can be assigned with a certain level of importance, via the functional or the override policy. This level of importance is then inherited by the jobs executing under that project.</p>
<p>A list of currently configured projects can be displayed via the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) <b>-sprjl</b> option. The contents of each listed project definition can be shown via the <b>-sprj</b> switch. The output follows the <i>project</i> format description. New projects can be created, and existing ones can be modified, via the <b>-aprj</b>, <b>-mprj</b> and <b>-dprj</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>A project definition contains the following parameters:</p> <h3><b>name</b></h3>
<p>The project name in the format for <i>project_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h3><b>oticket</b></h3>
<p>The number of override tickets currently assigned to the project.</p> <h3><b>fshare</b></h3>
<p>The current functional share of the project.</p> <h3><b>acl</b></h3>
<p>A list of user access lists (ACLs - see <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5)) referring to those users allowed to submit jobs to the project.</p>
<p>If the <b>acl</b> parameter is set to NONE, all users are allowed to submit jobs to the project except for those listed in the <b>xacl</b> parameter described below.</p> <h3><b>xacl</b></h3>
<p>A list of user access lists (ACLs - see <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5)) referring to those users not allowed to submit jobs to the project.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-sge_types/">sge_types</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
