---
title: "gh(1)"
name: "gh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh/"
description: "gh – GitHub CLI"
---

<p>gh – GitHub CLI</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh &lt;command&gt; &lt;subcommand&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work seamlessly with GitHub from the command line.</p>

 <h2>CORE COMMANDS</h2>
<dl> 
<dt><b>gh-auth(1)</b></dt> 
<dd>Authenticate gh and git with GitHub  </dd> 
<dt><b>gh-browse(1)</b></dt> 
<dd>Open the repository in the browser  </dd> 
<dt><b>gh-codespace(1)</b></dt> 
<dd>Connect to and manage codespaces  </dd> 
<dt><b>gh-gist(1)</b></dt> 
<dd>Manage gists  </dd> 
<dt><b>gh-issue(1)</b></dt> 
<dd>Manage issues  </dd> 
<dt><b>gh-org(1)</b></dt> 
<dd>Manage organizations  </dd> 
<dt><b>gh-pr(1)</b></dt> 
<dd>Manage pull requests  </dd> 
<dt><b>gh-project(1)</b></dt> 
<dd>Work with GitHub Projects.  </dd> 
<dt><b>gh-release(1)</b></dt> 
<dd>Manage releases  </dd> 
<dt><b>gh-repo(1)</b></dt> 
<dd>Manage repositories   </dd>
</dl> <h2>GITHUB ACTIONS COMMANDS</h2>
<dl> 
<dt><b>gh-cache(1)</b></dt> 
<dd>Manage Github Actions caches  </dd> 
<dt><b>gh-run(1)</b></dt> 
<dd>View details about workflow runs  </dd> 
<dt><b>gh-workflow(1)</b></dt> 
<dd>View details about GitHub Actions workflows   </dd>
</dl> <h2>ADDITIONAL COMMANDS</h2>
<dl> 
<dt><b>gh-alias(1)</b></dt> 
<dd>Create command shortcuts  </dd> 
<dt><b>gh-api(1)</b></dt> 
<dd>Make an authenticated GitHub API request  </dd> 
<dt><b>gh-completion(1)</b></dt> 
<dd>Generate shell completion scripts  </dd> 
<dt><b>gh-config(1)</b></dt> 
<dd>Manage configuration for gh  </dd> 
<dt><b>gh-extension(1)</b></dt> 
<dd>Manage gh extensions  </dd> 
<dt><b>gh-gpg-key(1)</b></dt> 
<dd>Manage GPG keys  </dd> 
<dt><b>gh-label(1)</b></dt> 
<dd>Manage labels  </dd> 
<dt><b>gh-ruleset(1)</b></dt> 
<dd>View info about repo rulesets  </dd> 
<dt><b>gh-search(1)</b></dt> 
<dd>Search for repositories, issues, and pull requests  </dd> 
<dt><b>gh-secret(1)</b></dt> 
<dd>Manage GitHub secrets  </dd> 
<dt><b>gh-ssh-key(1)</b></dt> 
<dd>Manage SSH keys  </dd> 
<dt><b>gh-status(1)</b></dt> 
<dd>Print information about relevant issues, pull requests, and notifications across repositories  </dd> 
<dt><b>gh-variable(1)</b></dt> 
<dd>Manage GitHub Actions variables   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show gh version   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh issue create
$ gh repo clone cli/cli
$ gh pr checkout 321
</pre>
