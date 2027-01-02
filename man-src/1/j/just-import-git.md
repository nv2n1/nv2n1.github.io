---
title: "just-import-git(1)"
name: "just-import-git"
section: "1"
letter: "j"
url: "/docs/linux/man/1-just-import-git/"
description: "just-import-git – import one Git repository to a multi-repository configuration"
---

<p>just-import-git – import one Git repository to a multi-repository configuration</p> <h2>SYNOPSIS</h2>
<pre><code>just-import-git [OPTION]... URL [foreign repository name]</code></pre><h2>DESCRIPTION</h2>
<p>Extend an existing <b></b><b>just-mr-repository-config</b><b></b>(5) by adding one Git repository. In doing so, the dependencies declared in the imported repository are added as well and <i></i><i>&quot;file&quot;</i><i></i> repositories are transformed to <i></i><i>&quot;subdir&quot;</i><i></i> parts of the imported repository. This solves the problem, that a repository can refer to itself only as <i></i><i>&quot;.&quot;</i><i></i> in a portable way. The importing party, however, always knows the URL it is importing from.</p>
<p>The imported repositories are renamed in a way that no conflicts with already present repositories arise. The repositories pulled in as dependencies are named in a way to remind for which repositories they came as a dependency. This renaming is taken into account at all places repositories are referred to, i.e., the <i></i><i>&quot;bindings&quot;</i><i></i> field, as well as roots defined by reference to other repositories.</p>
<p>Only the main parts of repositories are imported (<i></i><i>&quot;repository&quot;</i><i></i>, <i></i><i>&quot;bindings&quot;</i><i></i>, names, and roots). The <i></i><i>&quot;pragma&quot;</i><i></i> part, as well as unknown fields are dropped.</p>
<p>The repository to import is specified by its URL.</p>
<p>The resulting configuration is printed on standard output.</p> <h2>OPTIONS</h2>
<p><b></b><b>--as</b><b></b> <i></i><i>NAME</i><i></i></p>
<p>Specify the name the imported repository should have in the final configuration. If not specified, default to the name the repository has in the configuration file of the repository imported. In any case, the name is amended if it conflicts with an already existing name.</p>
<p><b></b><b>-b</b><b></b> <i></i><i>BRANCH</i><i></i></p>
<p>The branch in the imported repository to use; this branch is also recorded as the branch to follow. Defaults to <i></i><i>&quot;master&quot;</i><i></i>.</p>
<p><b></b><b>-C</b><b></b> <i></i><i>CONFIGFILE</i><i></i></p>
<p>Use the specified file as the configuration to import into. The string <i></i><i>-</i><i></i> is treated as a request to take the config from stdin; so a file called <i></i><i>-</i><i></i> has to be described as <i></i><i>.</i><i></i>/<i></i><i>-</i><i></i>, or similar. If not specified, a config file is searched for in the same way as <b></b><b>just-mr</b><b></b> does when invoked with <b></b><b>--norc</b><b></b>.</p>
<p><b></b><b>-h</b><b></b>, <b></b><b>--help</b><b></b></p>
<p>Output a usage message and exit.</p>
<p><b></b><b>--map</b><b></b> <i></i><i>THEIRS</i><i></i> <i></i><i>OURS</i><i></i></p>
<p>Map repositories from the imported configuration to already existing ones. Those repositories are not imported (and the search for their transitive dependency is omitted) and instead the specified already existing repository is used. This is useful, if a sufficiently compatible repository already exists in the configuration.</p>
<p><b></b><b>-R</b><b></b> <i></i><i>RELPATH</i><i></i></p>
<p>Use the file, specified by path relative to the repository root, as multi-repository specification in the imported repository. If not specified, for a config file is searched in the same way as <b></b><b>just-mr</b><b></b> does, when invoked with <b></b><b>--no-rc</b><b></b>, however leaving out searches relative to global roots (<i></i><i>&quot;home&quot;</i><i></i> and <i></i><i>&quot;system&quot;</i><i></i>). In other words, <i></i><i>repos.json</i><i></i> and <i></i><i>etc/repos.json</i><i></i> are tried if this option is not given.</p>
<p><b></b><b>--plain</b><b></b></p>
<p>Pretend the foreign multi-repository specification is the canonical one for a single repository. Useful, if the repository to be imported does not have a repository configuration or should be imported without dependencies.</p>
<p><b></b><b>--absent</b><b></b></p>
<p>Add the pragma {&quot;absent&quot;: true} to all imported repositories.</p>
<p><b></b><b>--mirror</b><b></b> <i></i><i>URL</i><i></i></p>
<p>Provides an alternative fetch location for the imported repository. Specifying this option multiple times will accumulate URLs in the order they appear on the command line. These URLs will not be used during the import, but instead will be recorded as the value of the &quot;mirrors&quot; key in the resulting configuration of the imported repository. See <b></b><b>just-mr-repository-config</b><b></b>(5).</p>
<p><b></b><b>--inherit-env</b><b></b> <i></i><i>VAR</i><i></i></p>
<p>Specify, for the imported repository, environment variables to be inherited when fetching the repository by calling git. These variables will not be taken into account during the import (where the whole environment is inherited), but instead will be recorded as the value for the &quot;inherit env&quot; key in the resulting configuration of the imported repository. See <b></b><b>just-mr-repository-config</b><b></b>(5).</p> <h2>See also</h2>
<p><b></b><b>git</b><b></b>(1), <b></b><b>just-deduplicate-repos</b><b></b>(1), <b></b><b>just-mr-repository-config</b><b></b>(5), <b></b><b>just-mr</b><b></b>(1)</p>
