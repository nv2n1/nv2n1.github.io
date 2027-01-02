---
title: "dpt-invite-github(1)"
name: "dpt-invite-github"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-invite-github/"
description: "dpt-invite-github – Invite someone to a GitHub organization"
---

<p>dpt-invite-github – Invite someone to a GitHub organization</p> <h2>SYNOPSIS</h2>
<pre><code>    dpt invite-github [option...] {github-username}</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt invite-github</b> can be used for inviting people to become members of a GitHub organization. You can set the organization name through &quot;DPT_GITHUB_ORGNAME&quot; environment variable (defaults to <i>pkg-perl-tools</i>).</p>
<p>This script needs the &quot;DPT_GITHUB_OAUTH&quot; environment variable, which can be set in <i>~/.dpt.conf</i> or <i>~/.config/dpt.conf</i>. Cf. <b>dpt-github-oauth</b>(1) and <b>dpt-config</b>(5).</p>
<p>You need to have write access to the &quot;admin:org&quot; scope to be able to manage organization memberships. Please, make sure the token you use has that scope in &lt;https://github.com/settings/tokens&gt;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--role</b> <i>name</i></dt> 
<dd>This option sets the role for the user. Valid roles are <i>admin</i> or <i>member</i>, which is the default.</dd> 
<dt><b>--force</b></dt> 
<dd>Use this option if the GitHub user is already a member of the organization and you want to change their role anyway.</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2016 Alex Muntada.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
