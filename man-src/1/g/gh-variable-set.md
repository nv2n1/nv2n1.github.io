---
title: "gh-variable-set(1)"
name: "gh-variable-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-variable-set/"
description: "gh-variable-set – Create or update variables"
---

<p>gh-variable-set – Create or update variables</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh variable set &lt;variable-name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Set a value for a variable on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs or Dependabot within an organization</p>

<p>Organization variable can optionally be restricted to only be available to specific repositories.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>The value for the variable (reads from standard input if not specified)  </dd> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;environment&gt;</b></dt> 
<dd>Set deployment environment variable  </dd> 
<dt><b>-f</b>, <b>--env-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Load variable names and values from a dotenv-formatted file  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;organization&gt;</b></dt> 
<dd>Set organization variable  </dd> 
<dt><b>-r</b>, <b>--repos</b> <b>&lt;repositories&gt;</b></dt> 
<dd>List of repositories that can access an organization variable  </dd> 
<dt><b>-v</b>, <b>--visibility</b> <b>&lt;string&gt; (default &quot;private&quot;)</b></dt> 
<dd>Set visibility for an organization variable: {all|private|selected}   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Add variable value for the current repository in an interactive prompt
$ gh variable set MYVARIABLE
# Read variable value from an environment variable
$ gh variable set MYVARIABLE --body &quot;$ENV_VALUE&quot;
# Read variable value from a file
$ gh variable set MYVARIABLE &lt; myfile.txt
# Set variable for a deployment environment in the current repository
$ gh variable set MYVARIABLE --env myenvironment
# Set organization-level variable visible to both public and private repositories
$ gh variable set MYVARIABLE --org myOrg --visibility all
# Set organization-level variable visible to specific repositories
$ gh variable set MYVARIABLE --org myOrg --repos repo1,repo2,repo3
# Set multiple variables imported from the &quot;.env&quot; file
$ gh variable set -f .env
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-variable(1)</b></p>
