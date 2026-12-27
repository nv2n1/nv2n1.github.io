---
title: "git-diagnose(1)"
name: "git-diagnose"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-diagnose/"
description: "git-diagnose – Generate a zip archive of diagnostic information"
---

<p>git-diagnose – Generate a zip archive of diagnostic information</p> <h2>SYNOPSIS</h2>
<pre><code>git diagnose [(-o | --output-directory) &lt;path&gt;] [(-s | --suffix) &lt;format&gt;]
               [--mode=&lt;mode&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Collects detailed information about the user’s machine, Git client, and repository state and packages that information into a zip archive. The generated archive can then, for example, be shared with the Git mailing list to help debug an issue or serve as a reference for independent debugging.</p>
<p>By default, the following information is captured in the archive:</p>

<p>•<i>git version --build-options</i></p>

<p>•The path to the repository root</p>

<p>•The available disk space on the filesystem</p>

<p>•The name and size of each packfile, including those in alternate object stores</p>

<p>•The total count of loose objects, as well as counts broken down by <b>.git/objects</b> subdirectory</p>
<p>Additional information can be collected by selecting a different diagnostic mode using the <b>--mode</b> option.</p>
<p>This tool differs from <b><a href="/docs/linux/man/1-git-bugreport/">git-bugreport</a></b>(1) in that it collects much more detailed information with a greater focus on reporting the size and data shape of repository contents.</p> <h2>OPTIONS</h2>
<p>-o &lt;path&gt;, --output-directory &lt;path&gt;</p>
<p>Place the resulting diagnostics archive in <i>&lt;path&gt;</i> instead of the current directory.</p>
<p>-s &lt;format&gt;, --suffix &lt;format&gt;</p>
<p>Specify an alternate suffix for the diagnostics archive name, to create a file named <i>git-diagnostics-&lt;formatted-suffix&gt;</i>. This should take the form of a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string; the current local time will be used.</p>
<p>--mode=(stats|all)</p>
<p>Specify the type of diagnostics that should be collected. The default behavior of <i>git diagnose</i> is equivalent to <b>--mode=stats</b>.</p><p>The <b>--mode=all</b> option collects everything included in <b>--mode=stats</b>, as well as copies of <b>.git</b>, <b>.git/hooks</b>, <b>.git/info</b>, <b>.git/logs</b>, and <b>.git/objects/info</b> directories. This additional information may be sensitive, as it can be used to reconstruct the full contents of the diagnosed repository. Users should exercise caution when sharing an archive generated with <b>--mode=all</b>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
