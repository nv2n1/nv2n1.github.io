---
title: "sqitchcommands(3)"
name: "sqitchcommands"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchcommands/"
description: "sqitchcommands – List of common sqitch commands"
---

<p>sqitchcommands - List of common sqitch commands</p> <h2>Usage</h2>
<pre>  sqitch [--etc-path | --help | --man | --version]
  sqitch &lt;command&gt; [--chdir &lt;path&gt;] [--no-pager] [--quiet] [--verbose]
         [&lt;command-options&gt;] [&lt;args&gt;]
</pre> <h2>Common Commands</h2>
<p>The most commonly used sqitch commands are:</p>

<pre>  add        Add a new change to the plan
  bundle     Bundle a Sqitch project for distribution
  checkout   Revert, checkout another VCS branch, and re-deploy changes
  config     Get and set local, user, or system options
  deploy     Deploy changes to a database
  engine     Manage database engine configuration
  help       Display help information about Sqitch commands
  init       Initialize a project
  log        Show change logs for a database
  plan       Show the contents of a plan
  rebase     Revert and redeploy database changes
  revert     Revert changes from a database
  rework     Duplicate a change in the plan and revise its scripts
  show       Show information about changes and tags, or change script contents
  status     Show the current deployment status of a database
  tag        Add or list tags in the plan
  target     Manage target database configuration
  upgrade    Upgrade the registry to the current version
  verify     Verify changes to a database
</pre>
<p>See &quot;sqitch help &lt;command&gt;&quot; or &quot;sqitch help &lt;concept&gt;&quot; to read about a specific command or concept. See &quot;sqitch help --guide&quot; for a list of conceptual guides.</p>
