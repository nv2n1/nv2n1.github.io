---
title: "gitmodules(5)"
name: "gitmodules"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitmodules/"
description: "gitmodules – Defining submodule properties"
---

<p>gitmodules – Defining submodule properties</p> <h2>SYNOPSIS</h2>
<pre><code>$GIT_WORK_TREE/.gitmodules</code></pre><h2>DESCRIPTION</h2>
<p>The <b>.gitmodules</b> file, located in the top-level directory of a Git working tree, is a text file with a syntax matching the requirements of <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>The file contains one subsection per submodule, and the subsection value is the name of the submodule. The name is set to the path where the submodule has been added unless it was customized with the <b>--name</b> option of <i>git submodule add</i>. Each submodule section also contains the following required keys:</p>
<p>submodule.&lt;name&gt;.path</p>
<p>Defines the path, relative to the top-level directory of the Git working tree, where the submodule is expected to be checked out. The path name must not end with a <b>/</b>. All submodule paths must be unique within the <b>.gitmodules</b> file.</p>
<p>submodule.&lt;name&gt;.url</p>
<p>Defines a URL from which the submodule repository can be cloned. This may be either an absolute URL ready to be passed to <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) or (if it begins with <b>./</b> or <b>..</b><b>/</b>) a location relative to the superproject’s origin repository.</p>
<p>In addition, there are a number of optional keys:</p>
<p>submodule.&lt;name&gt;.update</p>
<p>Defines the default update procedure for the named submodule, i.e. how the submodule is updated by the <b>git</b> <b>submodule</b> <b>update</b> command in the superproject. This is only used by <b>git</b> <b>submodule</b> <b>init</b> to initialize the configuration variable of the same name. Allowed values here are <i>checkout</i>, <i>rebase</i>, <i>merge</i> or <i>none</i>, but not <i>!command</i> (for security reasons). See the description of the <i>update</i> command in <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1) for more details.</p>
<p>submodule.&lt;name&gt;.branch</p>
<p>A remote branch name for tracking updates in the upstream submodule. If the option is not specified, it defaults to the remote <b>HEAD</b>. A special value of . is used to indicate that the name of the branch in the submodule should be the same name as the current branch in the current repository. See the <b>--remote</b> documentation in <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1) for details.</p>
<p>submodule.&lt;name&gt;.fetchRecurseSubmodules</p>
<p>This option can be used to control recursive fetching of this submodule. If this option is also present in the submodule’s entry in <b>.git/config</b> of the superproject, the setting there will override the one found in <b>.gitmodules</b>. Both settings can be overridden on the command line by using the <b>--</b>[<b>no-</b>]<b>recurse-submodules</b> option to <b>git</b> <b>fetch</b> and <b>git</b> <b>pull</b>.</p>
<p>submodule.&lt;name&gt;.ignore</p>
<p>Defines under what circumstances <b>git</b> <b>status</b> and the diff family show a submodule as modified. The following values are supported:</p><p>all</p>
<p>The submodule will never be considered modified (but will nonetheless show up in the output of status and commit when it has been staged). Adding a submodule with (<b>new</b> <b>commits</b>) can be overridden using <b>git</b> <b>add</b> <b>--force</b> <i>&lt;submodule.path&gt;</i>. This setting affects <b>status</b>, <b>update-index</b>, <b>diff</b> and <b>log</b> (due to underlying <b>diff</b>).</p>
<p>dirty</p>
<p>All changes to the submodule’s work tree will be ignored, only committed differences between the <b>HEAD</b> of the submodule and its recorded state in the superproject are taken into account.</p>
<p>untracked</p>
<p>Only untracked files in submodules will be ignored. Committed differences and modifications to tracked files will show up.</p>
<p>none</p>
<p>No modifications to submodules are ignored, all of committed differences, and modifications to tracked and untracked files are shown. This is the default option.</p>
<p>If this option is also present in the submodule’s entry in <b>.git/config</b> of the superproject, the setting there will override the one found in <b>.gitmodules</b>.</p>
<p>Both settings can be overridden on the command line by using the <b>--ignore-submodules</b> option. The <b>git</b> <b>submodule</b> commands are not affected by this setting.</p> <p>submodule.&lt;name&gt;.shallow</p>
<p>When set to true, a clone of this submodule will be performed as a shallow clone (with a history depth of 1) unless the user explicitly asks for a non-shallow clone.</p> <h2>NOTES</h2>
<p>Git does not allow the <b>.gitmodules</b> file within a working tree to be a symbolic link, and will refuse to check out such a tree entry. This keeps behavior consistent when the file is accessed from the index or a tree versus from the filesystem, and helps Git reliably enforce security checks of the file contents.</p> <h2>EXAMPLES</h2>
<p>Consider the following <b>.gitmodules</b> file:</p>
 <pre>[submodule &quot;libfoo&quot;]
        path = include/foo
        url = git://foo.com/git/lib.git
[submodule &quot;libbar&quot;]
        path = include/bar
        url = git://bar.com/git/lib.git</pre> 
<p>This defines two submodules, <b>libfoo</b> and <b>libbar</b>. These are expected to be checked out in the paths <b>include/foo</b> and <b>include/bar</b>, and for both submodules a URL is specified which can be used for cloning the submodules.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1), <b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
