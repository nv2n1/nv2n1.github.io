---
title: "gh-secret-set(1)"
name: "gh-secret-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-secret-set/"
description: "gh-secret-set – Create or update secrets"
---

<p>gh-secret-set – Create or update secrets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh secret set &lt;secret-name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Set a value for a secret on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs, Dependabot, or Codespaces within an organization - user: available to Codespaces for your user</p>

<p>Organization and user secrets can optionally be restricted to only be available to specific repositories.</p>

<p>Secret values are locally encrypted before being sent to GitHub.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--app</b> <b>&lt;string&gt;</b></dt> 
<dd>Set the application for a secret: {actions|codespaces|dependabot}  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>The value for the secret (reads from standard input if not specified)  </dd> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;environment&gt;</b></dt> 
<dd>Set deployment environment secret  </dd> 
<dt><b>-f</b>, <b>--env-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Load secret names and values from a dotenv-formatted file  </dd> 
<dt><b>--no-store</b></dt> 
<dd>Print the encrypted, base64-encoded value instead of storing it on Github  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;organization&gt;</b></dt> 
<dd>Set organization secret  </dd> 
<dt><b>-r</b>, <b>--repos</b> <b>&lt;repositories&gt;</b></dt> 
<dd>List of repositories that can access an organization or user secret  </dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Set a secret for your user  </dd> 
<dt><b>-v</b>, <b>--visibility</b> <b>&lt;string&gt; (default &quot;private&quot;)</b></dt> 
<dd>Set visibility for an organization secret: {all|private|selected}   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Paste secret value for the current repository in an interactive prompt
$ gh secret set MYSECRET
# Read secret value from an environment variable
$ gh secret set MYSECRET --body &quot;$ENV_VALUE&quot;
# Read secret value from a file
$ gh secret set MYSECRET &lt; myfile.txt
# Set secret for a deployment environment in the current repository
$ gh secret set MYSECRET --env myenvironment
# Set organization-level secret visible to both public and private repositories
$ gh secret set MYSECRET --org myOrg --visibility all
# Set organization-level secret visible to specific repositories
$ gh secret set MYSECRET --org myOrg --repos repo1,repo2,repo3
# Set user-level secret for Codespaces
$ gh secret set MYSECRET --user
# Set repository-level secret for Dependabot
$ gh secret set MYSECRET --app dependabot
# Set multiple secrets imported from the &quot;.env&quot; file
$ gh secret set -f .env
# Set multiple secrets from stdin
$ gh secret set -f - &lt; myfile.txt
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-secret(1)</b></p>
