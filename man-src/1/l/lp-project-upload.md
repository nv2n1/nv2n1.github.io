---
title: "lp-project-upload(1)"
name: "lp-project-upload"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-project-upload/"
description: "lp-project-upload – Upload a release tarball to a Launchpad project."
---

<p>lp-project-upload – Upload a release tarball to a Launchpad project.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-project-upload &lt;project name&gt; &lt;version&gt; &lt;tarball&gt; [new milestone] [changelog file] [releasenotes file]</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-project-upload</b> uploads a tarball release of a project to Launchpad. It can create milestones and releases on the fly after confirmation.</p>
<p>If there is a file <i>tarball</i><b>.asc</b>, it is uploaded as the signature of the tarball.</p>
<p>You can optionally provide the name of the next milestone, which will be created if specified.</p>
<p>You can optionally provide filename(s) specifying the changelog and release notes entries for this release. Note that these might be /dev/null, if you do not want to provide changelog or release notes information. If these are not specified, an interactive editor will allow you to compose these.</p>
 <h2>AUTHORS</h2>
<p><b>lp-project-upload</b> was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt; and enhanced by Dustin Kirkland &lt;kirkland@ubuntu.com&gt;.</p>
<p>It is released under the terms of the GNU General Public License, version 2 or (at your option) any later version.</p>
