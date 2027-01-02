---
title: "glab-changelog-generate(1)"
name: "glab-changelog-generate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-changelog-generate/"
description: "glab-changelog-generate – Generate a changelog for the repository or project."
---

<p>glab-changelog-generate – Generate a changelog for the repository or project.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab changelog generate [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a changelog for the repository or project.</p>

 <h2>OPTIONS</h2>
<p><b>--config-file</b>=&quot;&quot; 	Path of the changelog configuration file in the project's Git repository. Defaults to '.gitlab/changelog_config.yml'.</p>

<p><b>--date</b>=&quot;&quot; 	Date and time of the release. Uses ISO 8601 (<b>2016-03-11T03:45:40Z</b>) format. Defaults to the current time.</p>

<p><b>--from</b>=&quot;&quot; 	Start of the range of commits (as a SHA) to use when generating the changelog. This commit itself isn't included in the list.</p>

<p><b>--to</b>=&quot;&quot; 	End of the range of commits (as a SHA) to use when generating the changelog. This commit is included in the list. Defaults to the HEAD of the project's default branch.</p>

<p><b>--trailer</b>=&quot;&quot; 	The Git trailer to use for including commits. Defaults to 'Changelog'.</p>

<p><b>-v</b>, <b>--version</b>=&quot;&quot; 	Version to generate the changelog for. Must follow semantic versioning. Defaults to the version of the local checkout, like using 'git describe'.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>glab changelog generate
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-changelog(1)</b></p>
