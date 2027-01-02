---
title: "glab-repo-create(1)"
name: "glab-repo-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-create/"
description: "glab-repo-create – Create a new GitLab project/repository."
---

<p>glab-repo-create – Create a new GitLab project/repository.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo create [path] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new GitLab project/repository.</p>

 <h2>OPTIONS</h2>
<p><b>--defaultBranch</b>=&quot;&quot; 	Default branch of the project. Defaults to <b>master</b> if not provided.</p>

<p><b>-d</b>, <b>--description</b>=&quot;&quot; 	Description of the new project.</p>

<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Namespace or group for the new project. Defaults to the current user's namespace.</p>

<p><b>--internal</b>[=false] 	Make project internal: visible to any authenticated user. Default.</p>

<p><b>-n</b>, <b>--name</b>=&quot;&quot; 	Name of the new project.</p>

<p><b>-p</b>, <b>--private</b>[=false] 	Make project private: visible only to project members.</p>

<p><b>-P</b>, <b>--public</b>[=false] 	Make project public: visible without any authentication.</p>

<p><b>--readme</b>[=false] 	Initialize project with <b>README.md</b>.</p>

<p><b>--remoteName</b>=&quot;origin&quot; 	Remote name for the Git repository you're in. Defaults to <b>origin</b> if not provided.</p>

<p><b>-t</b>, <b>--tag</b>=[] 	The list of tags for the project.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Create a repository under your account using the current directory name.
$ glab repo create
# Create a repository under a group using the current directory name.
$ glab repo create --group glab-cli
# Create a repository with a specific name.
$ glab repo create my-project
# Create a repository for a group.
$ glab repo create glab-cli/my-project
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
