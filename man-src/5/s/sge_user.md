---
title: "sge_user(5)"
name: "sge_user"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_user/"
description: "user – Grid Engine user entry file format"
---

<p>user – Grid Engine user entry file format</p> <h2>DESCRIPTION</h2>
<p>A user entry is used to store ticket and usage information on a per-user basis. Maintaining user entries for all users participating in a Grid Engine system is required if Grid Engine is operated under a user share tree policy.</p>
<p>If the <b>enforce_user</b> cluster configuration parameter is set to <i>auto</i>, a user object for the submitting user will be created automatically during job submission, if one does not already exist. The <b>auto_user_oticket</b>, <b>auto_user_fshare</b>, <b>auto_user_default_project</b>, and <b>auto_user_delete_time</b> cluster configuration parameters will be used as default attributes of the new user object.</p>
<p>A list of currently configured user entries can be displayed via the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) <b>-suserl</b> option. The contents of each listed user entry can be shown via the <b>-suser</b> switch. The output follows the <i>user</i> format description. New user entries can be created, and existing ones can be modified, via the <b>-auser</b>, <b>-muser</b> and <b>-duser</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>A user entry contains four parameters:</p> <h3><b>name</b></h3>
<p>The user name in the format for <i>user_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h3><b>oticket</b></h3>
<p>The number of override tickets currently assigned to the user.</p> <h3><b>fshare</b></h3>
<p>The current functional share of the user.</p> <h3><b>default_project</b></h3>
<p>The default project of the user.</p> <h3><b>delete_time</b></h3>
<p><b>Note:</b> Deprecated, may be removed in future release. <br/> The wall-clock time when this user will be deleted, expressed as the number of seconds elapsed since January 1, 1970. If set to zero, the affected user is a permanent user. If set to one, the user currently has active jobs. For additional information about automatically created users, see the <b>enforce_user</b> and <b>auto_user_delete_time</b> parameters in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-sge_types/">sge_types</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1). <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
