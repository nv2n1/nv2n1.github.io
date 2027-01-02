---
title: "git-ubuntu-tag(1)"
name: "git-ubuntu-tag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-tag/"
description: "git-ubuntu-tag – Create Git tags respecting DEP14 and debian/changelog"
---

<p>git-ubuntu-tag – Create Git tags respecting DEP14 and debian/changelog</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu tag [--logical | --split | --reconstruct | --upload | --format &lt;format&gt;] [--bug &lt;bug&gt;] [-d | --directory &lt;directory&gt;] [-f | --force] [--print-name-only] [&lt;commitish&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>git-ubuntu-merge</b>(1) and potentially other commands expect to use and resolve specific tags including source package versions. However, debian/changelog and Git conflict on the use of certain reserved characters, such as &quot;~&quot;, &quot;:&quot; and &quot;.&quot;. To resolve this, Debian has a standard DEP14 <a href="http://dep.debian.net/deps/dep14/">http://dep.debian.net/deps/dep14/</a> which covers the appropriate transformations for versions. <b>git-ubuntu</b> follows this convention for &quot;version mangling&quot; but not necessarily any others.</p> <h2>OPTIONS</h2>
<p>--logical, --split, --reconstruct, --upload, --format &lt;format&gt;</p>
<p>Specify a format for the created tag. The first four forms are standardized for <b>git-ubuntu</b> usage and generate tags, respectively, &quot;logical/%(version)s&quot;, &quot;split/%(version)s&quot;, &quot;reconstruct/%(version)s&quot;, &quot;upload/%(versions)s&quot;, where &quot;%(versions)&quot; will be replaced by the DEP14 mangling of the last version in debian/changelog as present in <b>&lt;commitish&gt;</b>. The last form allows free-form formatting. If none of these options are given, an upload tag will be created.</p>
<p>--bug &lt;bug&gt;</p>
<p>Launchpad bug to use to namespace the tags. If specified, this will prefix the tag with &quot;lp<b>&lt;bug&gt;</b>/&quot;.</p>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to tag in. If not specified, the current directory is used.</p>
<p>-f, --force</p>
<p>Overwrite existing tags, if necessary.</p>
<p>--print-name-only</p>
<p>Only print the name of the specified tag, but do not create. This can be useful for use by other scripts.</p>
<p>[&lt;commitish&gt;]</p>
<p>The commitish in the repository to tag. If not specified, HEAD is tagged.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu tag</i> exits with status 0 if the command completes successfully. <i>git ubuntu tag</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
