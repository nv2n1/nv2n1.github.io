---
title: "glab-repo-list(1)"
name: "glab-repo-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-list/"
description: "glab-repo-list – Get list of repositories."
---

<p>glab-repo-list – Get list of repositories.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get list of repositories.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	List all projects on the instance.</p>

<p><b>--archived</b>[=false] 	Limit by archived status. Use 'false' to exclude archived repositories. Used with the '--group' flag.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Return repositories in only the given group.</p>

<p><b>-G</b>, <b>--include-subgroups</b>[=false] 	Include projects in subgroups of this group. Default is false. Used with the '--group' flag.</p>

<p><b>--member</b>[=false] 	List only projects of which you are a member.</p>

<p><b>-m</b>, <b>--mine</b>[=false] 	List only projects you own. Default if no filters are provided.</p>

<p><b>-o</b>, <b>--order</b>=&quot;last_activity_at&quot; 	Return repositories ordered by id, created_at, or other fields.</p>

<p><b>-F</b>, <b>--output</b>=&quot;text&quot; 	Format output as: text, json.</p>

<p><b>-p</b>, <b>--page</b>=1 	Page number.</p>

<p><b>-P</b>, <b>--per-page</b>=30 	Number of items to list per page.</p>

<p><b>-s</b>, <b>--sort</b>=&quot;&quot; 	Return repositories sorted in asc or desc order.</p>

<p><b>--starred</b>[=false] 	List only starred projects.</p>

<p><b>-u</b>, <b>--user</b>=&quot;&quot; 	List user projects.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab repo list
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
