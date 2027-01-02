---
title: "glab-auth-status(1)"
name: "glab-auth-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-auth-status/"
description: "glab-auth-status – View authentication status."
---

<p>glab-auth-status – View authentication status.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab auth status [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Verifies and displays information about your authentication state.</p>

<p>This command tests the authentication states of all known GitLab instances in the configuration file and reports issues, if any.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--hostname</b>=&quot;&quot; 	Check a specific instance's authentication status.</p>

<p><b>-t</b>, <b>--show-token</b>[=false] 	Display the authentication token.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>SEE ALSO</h2>
<p><b>glab-auth(1)</b></p>
