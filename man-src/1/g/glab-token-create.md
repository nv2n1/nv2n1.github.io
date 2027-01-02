---
title: "glab-token-create(1)"
name: "glab-token-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-token-create/"
description: "glab-token-create – Creates user, group, or project access tokens."
---

<p>glab-token-create – Creates user, group, or project access tokens.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab token create [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new access token for a user, group, or project. Defaults to a project access token, unless user or group name is specified.</p>

<p>The expiration date of the token is calculated by adding the duration (default: 30 days) to the current date. You can specify a different duration, or an explicit end date.</p>

<p>The name of the token must be unique. The token is printed to stdout.</p>

<p>Administrators can create full-featured personal access tokens for themselves and for other users. Non-administrators can create personal access tokens only for themselves (@me) with the scope 'k8s_proxy'.</p>

 <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--access-level</b>=no 	Access level of the token: one of 'guest', 'reporter', 'developer', 'maintainer', 'owner'.</p>

<p><b>-D</b>, <b>--duration</b>=720h0m0s 	Sets the token duration, in hours. Maximum of 8760. Examples: 24h, 168h, 504h.</p>

<p><b>-E</b>, <b>--expires-at</b>=0001-01-01 	Sets the token's expiration date and time, in YYYY-MM-DD format. If not specified, --duration is used.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Create a group access token. Ignored if a user or repository argument is set.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as 'text' for the token value, 'json' for the actual API token structure.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-S</b>, <b>--scope</b>=[read_repository] 	Scopes for the token. For a list, see https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html#personal-access-token-scopes.</p>

<p><b>-U</b>, <b>--user</b>=&quot;&quot; 	Create a personal access token. For the current user, use @me.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Create project access token for current project
glab token create --access-level developer --scope read_repository --scope read_registry my-project-token
# Create project access token for a specific project
glab token create --repo user/my-repo --access-level owner --scope api my-project-token
# Create a group access token
glab token create --group group/sub-group --access-level owner --scope api my-group-token
# Create a personal access token for current user
glab token create --user @me --scope k8s_proxy my-personal-token
# (administrator only) Create a personal access token for another user
glab token create --user johndoe --scope api johns-personal-token
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-token(1)</b></p>
