---
title: "ppa-wait(1)"
name: "ppa-wait"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-wait/"
description: "ppa wait – Blocks until PPA has finished processing uploads"
---

<p>ppa wait – Blocks until PPA has finished processing uploads</p> <h2>SYNOPSIS</h2>
<pre><code>ppa wait [-h | --help] [-l | --log] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa wait</b> command checks whether packages in the given archive have been built and published. This is done via polling Launchpad, displaying status to the console, and exiting with an appropriate error code once Launchpad has completed processing the package(s).</p>
<p>Typically, this command would be used as part of a workflow or script, where one wishes to delay subsequent steps until the packages in the archive are ready to be downloaded for use. For example, one might upload a package with a proposed fix to a PPA, wait for it to build, and then automatically run tests against it as soon as it is available.</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa wait</b> command.</p>
<p>-h, --help</p>
<p>Prints the usage for <b>ppa wait</b>, and options it supports.</p>
<p>-l, --log</p>
<p>Print ongoing status to console (without screen clearing).</p><p>Normally, the terminal will be cleared between each polling update, resulting in the effect of no visual appearance change in the terminal unless something happened. With this option specified, the screen will not clear, and instead the status of each polling update will be concatenated to the standard output.</p> <h2>EXIT STATUS</h2>
<p><i>ppa</i> exits with status 0 if the package(s) have been successfully built and published, or a non-zero error code otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
