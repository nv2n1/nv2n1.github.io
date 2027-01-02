---
title: "glab-repo-clone(1)"
name: "glab-repo-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-clone/"
description: "glab-repo-clone – Clone a GitLab repository or project."
---

<p>glab-repo-clone – Clone a GitLab repository or project.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo clone [flags] [] [-- ...] glab repo clone -g [flags] [] [-- ...]</code></pre><h2>DESCRIPTION</h2>
<p>Clone supports these shorthand references:</p>
<ul> <li>repo</li> <li>namespace/repo</li> <li>org/group/repo</li> <li>project ID   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--group</b>=&quot;&quot; 	Specify the group to clone repositories from.</p>

<p><b>-p</b>, <b>--preserve-namespace</b>[=false] 	Clone the repository in a subdirectory based on namespace.</p>

<p><b>-a</b>, <b>--archived</b>[=false] 	Limit by archived status. Use with '-a=false' to exclude archived repositories. Used with the --group flag.</p>

<p><b>-G</b>, <b>--include-subgroups</b>[=true] 	Include projects in subgroups of this group. Default is true. Used with the --group flag.</p>

<p><b>-m</b>, <b>--mine</b>[=false] 	Limit by projects in the group owned by the current authenticated user. Used with the --group flag.</p>

<p><b>-v</b>, <b>--visibility</b>=&quot;&quot; 	Limit by visibility: public, internal, private. Used with the --group flag.</p>

<p><b>-I</b>, <b>--with-issues-enabled</b>[=false] 	Limit by projects with the issues feature enabled. Default is false. Used with the --group flag.</p>

<p><b>-M</b>, <b>--with-mr-enabled</b>[=false] 	Limit by projects with the merge request feature enabled. Default is false. Used with the --group flag.</p>

<p><b>-S</b>, <b>--with-shared</b>[=true] 	Include projects shared to this group. Default is true. Used with the --group flag.</p>

<p><b>--paginate</b>[=false] 	Make additional HTTP requests to fetch all pages of projects before cloning. Respects --per-page.</p>

<p><b>--page</b>=1 	Page number.</p>

<p><b>--per-page</b>=30 	Number of items to list per page.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab repo clone profclems/glab
$ glab repo clone https://gitlab.com/profclems/glab
# Clones repository into 'mydirectory'
$ glab repo clone profclems/glab mydirectory
# Clones repository 'glab' for current user
$ glab repo clone glab
# Finds the project by the ID provided and clones it
$ glab repo clone 4356677
# Clones all repos in a group
$ glab repo clone -g everyonecancontribute --paginate
# Clones all non-archived repos in a group
$ glab repo clone -g everyonecancontribute --archived=false --paginate
# Clones from a self-hosted instance
$ GITLAB_HOST=salsa.debian.org glab repo clone myrepo
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
