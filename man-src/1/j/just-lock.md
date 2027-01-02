---
title: "just-lock(1)"
name: "just-lock"
section: "1"
letter: "j"
url: "/docs/linux/man/1-just-lock/"
description: "just-lock – generate and maintain a multi-repository configuration file"
---

<p>just-lock – generate and maintain a multi-repository configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>just-lock [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Just-Lock is a tool that encompasses several functionalities related to generating and maintaining the <b></b><b>just-mr-repository-config</b><b></b>(5) of a Just project, centered around multi-repository configuration composition.</p>
<p>The main functionality of the tool is to import declared dependencies from other Just projects and generate a repository configuration which can directly be used by <b></b><b>just-mr</b><b></b>(1). The imported repositories are renamed in a way that no conflicts arise and in a way to remind for which repositories they come as a dependency. This mirrors the capabilities of existing tools such as <b></b><b>just-import-git</b><b></b>(1) and extends them by features such as implicitly allowing multiple imports to take place and supporting imports from sources other than Git repositories (e.g., distfiles, local clones, repositories under arbitrary version control systems).</p>
<p>By default, the final configuration has the repositories deduplicated, by merging indistinguishable repositories, other than the &quot;main&quot; repository and explicitly stated ones, to a single entry. This mirrors the capability available standalone in <b></b><b>just-deduplicate-repos</b><b></b>(1).</p>
<p>The tool performs these operations based on a provided <b></b><b>just-lock-config</b><b></b>(5) input file and outputs the resulting configuration file at either an explicitly given location or at a location expected by <b></b><b>just-mr</b><b></b>(5).</p> <h2>OPTIONS</h2>
<p><b></b><b>-h</b><b></b>, <b></b><b>--help</b><b></b></p>
<p>Output a usage message and exit.</p>
<p><b></b><b>-C</b><b></b> <i></i><i>CONFIGFILE</i><i></i></p>
<p>Use the specified file as the input <b></b><b>just-lock-config</b><b></b>(5) file. If not specified, a file with filename repos.in.json is searched for in the same <i>directories</i> as <b></b><b>just-mr</b><b></b> does when invoked with <b></b><b>--norc</b><b></b> when searching for its configuration file.</p>
<p><b></b><b>-o</b><b></b> <i></i><i>CONFIGFILE</i><i></i></p>
<p>Use the specified file as the output <b></b><b>just-mr-repository-config</b><b></b>(5) file. If not specified, a file is searched for in the same way <b></b><b>just-mr</b><b></b> does when invoked with <b></b><b>--norc</b><b></b>. If none found, it is a file with filename repos.json in the parent directory of the input configuration file.</p>
<p><b></b><b>--local-build-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Root for local CAS, cache, and build directories. The path will be created if it does not exist already.</p>
<p>Default: path <i></i><i>&quot;.cache/just&quot;</i><i></i> in user’s home directory.</p>
<p><b></b><b>--just</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the <b></b><b>justbuild</b><b></b> binary in <i></i><i>PATH</i><i></i> or path to the <b></b><b>justbuild</b><b></b> binary. Default: <i></i><i>&quot;/usr/bin/justbuild&quot;</i><i></i>.</p>
<p><b></b><b>-L</b><b></b>, <b></b><b>--local-launcher</b><b></b> <i></i><i>JSON_ARRAY</i><i></i></p>
<p>JSON array with the list of strings representing the launcher to prepend any commands being executed locally.</p>
<p>Default: <i></i><i>[&quot;env&quot;, &quot;--&quot;]</i><i></i>.</p>
<p><b></b><b>--git</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the git binary in <i></i><i>PATH</i><i></i> or path to the git binary. Used when shelling out to git is needed.</p>
<p>Default: <i></i><i>&quot;git&quot;</i><i></i>.</p>
<p><b></b><b>--clone</b><b></b> <i></i><i>JSON_MAP</i><i></i></p>
<p>JSON map from filesystem path to pair of repository name and list of bindings.</p>
<p>For each map entry, the target repository, found by following the bindings from a given start repository, after all repositories have been imported, will have its workspace root cloned in the specified filesystem directory and its description in the output configuration made to point to this clone.</p>
<p>The start repository names must be known, i.e., an initial repository or declared import, and both the start and target repositories will be kept during deduplication.</p> <h2>See also</h2>
<p><b></b><b>git</b><b></b>(1), <b></b><b>just-lock-config</b><b></b>(5), <b></b><b>just-import-git</b><b></b>(1), <b></b><b>just-deduplicate-repos</b><b></b>(1), <b></b><b>just-mr-repository-config</b><b></b>(5), <b></b><b>just-mr</b><b></b>(1)</p>
