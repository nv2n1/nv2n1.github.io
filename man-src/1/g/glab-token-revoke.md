---
title: "glab-token-revoke(1)"
name: "glab-token-revoke"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-token-revoke/"
description: "glab-token-revoke – Revoke user, group or project access tokens"
---

<p>glab-token-revoke – Revoke user, group or project access tokens</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab token revoke [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Revoke an user, group or project access token. If multiple tokens with the same name exist, you can specify the ID of the token.</p>

<p>The output format can be either &quot;JSON&quot; or &quot;text&quot;. The JSON output will show the meta information of the revoked token. The normal text output is a description of the revoked token name and ID.</p>

<p>Administrators can revoke personal access tokens belonging to other users.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Revoke group access token. Ignored if a user or repository argument is set.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json. 'text' provides the name and ID of the revoked token; 'json' outputs the token with metadata.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-U</b>, <b>--user</b>=&quot;&quot; 	Revoke personal access token. Use @me for the current user.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Revoke a project access token of current project
glab token revoke my-project-token
# Revoke a project access token of a specific project
glab token revoke --repo user/my-repo my-project-token
# Revoke a group access token
glab token revoke --group group/sub-group my-group-token
# Revoke my personal access token
glab token revoke --user @me my-personal-token
# Revoke a personal access token of another user (administrator only)
glab token revoke --user johndoe johns-personal-token
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-token(1)</b></p>
