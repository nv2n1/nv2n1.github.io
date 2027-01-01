---
title: "gh-status(1)"
name: "gh-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-status/"
description: "gh-status – Print information about relevant issues, pull requests, and notifications across repositories"
---

<p>gh-status – Print information about relevant issues, pull requests, and notifications across repositories</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh status [flags]</code></pre><h2>DESCRIPTION</h2>
<p>The status command prints information about your work on GitHub across all the repositories you're subscribed to, including:</p>
<ul> <li>Assigned Issues</li> <li>Assigned Pull Requests</li> <li>Review Requests</li> <li>Mentions</li> <li>Repository Activity (new issues/pull requests, comments)   </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--exclude</b> <b>&lt;strings&gt;</b></dt> 
<dd>Comma separated list of repos to exclude in owner/name format  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>Report status within an organization   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh status -e cli/cli -e cli/go-gh # Exclude multiple repositories
$ gh status -o cli # Limit results to a single organization
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
