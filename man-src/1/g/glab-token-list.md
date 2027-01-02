---
title: "glab-token-list(1)"
name: "glab-token-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-token-list/"
description: "glab-token-list – List user, group, or project access tokens."
---

<p>glab-token-list – List user, group, or project access tokens.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab token list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List all tokens of a user, group, or project.</p>

<p>The output contains the token's meta information, not the actual token value. The output format can be &quot;JSON&quot; or &quot;text&quot;. The access level property is printed in human-readable form in the text output, but displays the integer value in JSON.</p>

<p>Administrators can list tokens of other users.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--active</b>[=false] 	List only the active tokens.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	List group access tokens. Ignored if a user or repository argument is set.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json. text provides a readable table, json outputs the tokens with metadata.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

<p><b>-U</b>, <b>--user</b>=&quot;&quot; 	List personal access tokens. Use @me for the current user.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># List the current project's access tokens
glab token list
glab token list --output json
# List the project access tokens of a specific project
glab token list --repo user/my-repo
# List group access tokens
glab token list --group group/sub-group
# List my personal access tokens
glab token list --user @me
# Administrators only: list the personal access tokens of another user
glab token list --user johndoe
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-token(1)</b></p>
