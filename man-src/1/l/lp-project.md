---
title: "lp-project(1)"
name: "lp-project"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-project/"
description: "lp-project – work with projects in Launchpad"
---

<p>lp-project – work with projects in Launchpad</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-project &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-project</b> allows you to quickly create a new project on Launchpad. It automates the creation of management/commiter teams, a -dev mailing list, the project itself, and a bzr branch for trunk.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the possible commands that can be passed to <b>lp-project</b>:</p>
<dl> 
<dt><b>help commands</b></dt> 
<dd>List all supported commands</dd> 
<dt><b>create &lt;<i>projectname</i>&gt;</b></dt> 
<dd>Create a project. This creates two teams - a management/committer team owner by you and a -dev mailing list owned by the mgmt team. It then creates the project, makes it owned by the committer team, creates a new empty bzr branch for trunk and then fires up a web browser pointing at the project for you to fine tune. After running this command you need to set what LP features you are using (https://bugs.launchpad.net/launchpad/+bug/537269), describe your project (title, summary, description), upload your code to lp:PROJECT, and turn on the mailing list by hand (https://bugs.launchpad.net/launchpad/+bug/537258)  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>lp-project</b> was written by Robert Collins &lt;robert.collins@canonical.com&gt;, and this manual page was written by Nathan Handler &lt;nhandler@ubuntu.com&gt;.</p>
