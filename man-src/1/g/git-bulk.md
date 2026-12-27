---
title: "git-bulk(1)"
name: "git-bulk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-bulk/"
description: "git-bulk – Run git commands on multiple repositories"
---

<p><b>git-bulk</b> - Run git commands on multiple repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git-bulk [-q|--quiet] [-g] [--no-follow-symlinks] [--no-follow-hidden] ([-a]|[-w WS-NAME]) GIT-COMMAND
git-bulk --addworkspace WS-NAME WS-ROOT-DIRECTORY (--from URL-OR-FILE)
git-bulk --removeworkspace WS-NAME
git-bulk --addcurrent WS-NAME
git-bulk --purge
git-bulk --listall</code></pre><h2>DESCRIPTION</h2>
<p>git bulk adds convenient support for operations that you want to execute on multiple git repositories.</p>
<ul> <li>simply register workspaces that contain multiple git repos in their directory structure</li> <li>run any git command on the repositories of the registered workspaces in one command to <b>git bulk</b></li> <li>use the &quot;guarded mode&quot; to check on each execution</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<p>-a</p>
<p>Run a git command on all workspaces and their repositories.</p>
<p>-g</p>
<p>Ask the user for confirmation on every execution.</p>
<p>--no-follow-symlinks</p>
<p>Do not traverse symbolic links under the workspace when searching for git repositories.</p>
<p>--no-follow-hidden</p>
<p>Do not traverse hidden (dotted) directories under the workspace when searching for git repositories.</p>
<p>-w WS-NAME</p>
<p>Run the git command on the specified workspace. The workspace must be registered.</p>
<p>GIT-COMMAND</p>
<p>Any git Command you wish to execute on the repositories.</p>
<p>--addworkspace WS-NAME WS-ROOT-DIRECTORY (--from URL-OR-FILE)</p>
<p>Register a workspace for bulk operations. All repositories in the directories below WS-ROOT-DIRECTORY get registered under this workspace with the name WS-NAME. WS-ROOT-DIRECTORY must be an absolute path.</p>
<p>With option '--from' the URL to a single repository or a file containing multiple URLs can be added and they will be cloned directly into the workspace. Suitable for the initial setup of a multi-repo project.</p>
<p>--removeworkspace WS-NAME</p>
<p>Remove the workspace with the logical name WS-NAME.</p>
<p>--addcurrent WS-NAME</p>
<p>Adds the current directory as workspace to git bulk operations. The workspace is referenced with its logical name WS-NAME.</p>
<p>git bulk --purge</p>
<p>Removes all defined repository locations.</p>
<p>git bulk --listall</p>
<p>List all registered repositories.</p> <h2>EXAMPLES</h2>
<pre>Register a workspace so that git bulk knows about it using an absolute path:
$ git bulk --addworkspace personal ~/workspaces/personal
Or register a workspace using an environment variable pointing to an absolute path:
$ git bulk --addworkspace personal '$PERSONAL_WORKSPACE'
Use option --from in order to directly clone a repository or multiple repositories
$ git bulk --addworkspace personal ~/workspaces/personal --from https://github.com/tj/git-extras.git
$ git bulk --addworkspace personal ~/workspaces/personal --from ~/repositories.txt
repositories.txt
----------------------------------
https://host-of-git/repo-1.git
https://host-of-git/repo-2.git
https://host-of-git/repo-3.git
Register the current directory as a workspace to git bulk:
$ git bulk --addcurrent personal
List all registered workspaces:
$ git bulk --listall
Run a git command on the repositories of the current workspace:
$ git bulk fetch
Run a git command on the specified workspace and its repositories:
$ git bulk -w personal fetch
Run a git command but ask the user for confirmation on every execution (guarded mode):
$ git bulk -g fetch
Remove a registered workspace:
$ git bulk --removeworkspace personal
Remove all registered workspaces:
$ git bulk --purge</pre> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd><b>.gitconfig</b>: Store the <b>git-bulk</b> registered workspaces under the <b>bulkworkspaces</b> key.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Niklas Schlimm &lt;<i>ns103@hotmail.de</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;https://github.com/nschlimm/git-bulk&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
