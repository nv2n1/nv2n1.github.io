---
title: "glab-token-rotate(1)"
name: "glab-token-rotate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-token-rotate/"
description: "glab-token-rotate – Rotate user, group, or project access tokens"
---

<p>glab-token-rotate – Rotate user, group, or project access tokens</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab token rotate [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Rotate user, group, or project access token, then print the new token on stdout. If multiple tokens with the same name exist, you can specify the ID of the token.</p>

<p>The expiration date of the token will be calculated by adding the duration (default 30 days) to the current date. Alternatively you can specify a different duration or an explicit end date.</p>

<p>The output format can be either &quot;JSON&quot; or &quot;text&quot;. The JSON output will show the meta information of the rotated token.</p>

<p>Administrators can rotate personal access tokens belonging to other users.</p>

 <h2>OPTIONS</h2>
<p><b>-D</b>, <b>--duration</b>=720h0m0s 	Sets the token duration, in hours. Maximum of 8760. Examples: 24h, 168h, 504h.</p>

<p><b>-E</b>, <b>--expires-at</b>=0001-01-01 	Sets the token's expiration date and time, in YYYY-MM-DD format. If not specified, --duration is used.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Rotate group access token. Ignored if a user or repository argument is set.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json. 'text' provides the new token value; 'json' outputs the token with metadata.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-U</b>, <b>--user</b>=&quot;&quot; 	Rotate personal access token. Use @me for the current user.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Rotate project access token of current project
glab token rotate  my-project-token
# Rotate project access token of another project, set to expiration date
glab token rotate --repo user/repo my-project-token --expires-at 2024-08-08
# Rotate group access token
glab token rotate --group group/sub-group my-group-token
# Rotate personal access token and extend duration to 7 days
glab token rotate --user @me --duration $((7 * 24))h my-personal-token
# Rotate a personal access token of another user (administrator only)
glab token rotate --user johndoe johns-personal-token
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-token(1)</b></p>
