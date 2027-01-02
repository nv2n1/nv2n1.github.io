---
title: "ppa-tests(1)"
name: "ppa-tests"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-tests/"
description: "ppa tests – Summarizes autopkgtest results for the PPA, with links to trigger new test runs."
---

<p>ppa tests – Summarizes autopkgtest results for the PPA, with links to trigger new test runs.</p> <h2>SYNOPSIS</h2>
<pre><code>ppa tests [-h | --help] [-a | --architectures &lt;ARCHITECTURE[,...]&gt;] [-r | --releases &lt;CODENAME[,...]&gt;] [-p | --packages &lt;PACKAGE[,...]&gt;] [-L | --show-urls] [--show-rdepends] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa tests</b> command provides clickable links (or URLs) for triggering DEP8 autopkgtest runs for package(s) in an archive. It also shows currently in-process tests, and summarizes the results of tests that have completed.</p>
<p>Note that running autopkgtests is restricted to those with package upload capabilities, so those without will need to print the URLs (via the --show-urls argument), and then request a core dev or other uploader to trigger them.</p> <h2>OPTIONS</h2>
<p>The following options can be used with the <b>ppa tests</b> command.</p>
<p>-h, --help</p>
<p>Shows the <b>ppa tests</b> command's basic usage and options.</p>
<p>-a, --architectures &lt;ARCH[,ARCH]&gt;</p>
<p>Comma-separated list of hardware architectures to include in the display. Architectures not in this list will not be displayed.</p>
<p>-r, --releases &lt;RELEASE[,RELEASE]&gt;</p>
<p>Comma-separated list of Ubuntu release series codenames to include display of <b>autopkgtest</b> triggers and results. If releases are specified that do not have published packages in the archive, they will be skipped in the output.</p><p>If this argument is not specified, <b>ppa tests</b> will default to all supported releases, including both &quot;standard&quot; and &quot;expanded security maintenance&quot; support.</p>
<p>Note that while it is possible to specify any valid release codename to <b>ppa tests</b>, the <b>autopkgtest</b> service's testing and results may not be available for unsupported releases.</p> <p>-p, --packages &lt;PACKAGE[,PACKAGE]&gt;</p>
<p>Comma-separated list of source package names to include in the display of autopkgtest triggers and results. If packages are specified that do not have publications in the archive, no triggers or results will be displayed.</p><p>If this argument is not specified, <b>ppa tests</b> will default to all packages in the archive that have been published for the selected (or default) releases when displaying autopkgtest triggers and results.</p> <p>-L, --show-urls</p>
<p>By default, <b>ppa tests</b> will display output to the terminal using clickable hyperlinks using ANSI codes. This option disables this feature for situations it is not desired, such as if the terminal program lacks support for these kinds of ANSI codes, or if the trigger URLs are preferred. For instance, if one does not (yet) have authorization to run autopkgtests themselves, this option allows copying and pasting the URLs for another packager to run.</p>
<p>--show-rdepends</p>
<p>Normally autopkgtest triggers are displayed for the package in the specified archive or PPA. With this option, triggers are also printed for the &quot;reverse dependencies&quot; of the package. This enables checking that the newly updated package does not break any other packages dependent on it.</p><p>For example, if modifying a database package such as Postgres, this would enable re-testing all applications built on top of that database, to identify if any API/ABI changes or deprecated functionality would create issues for other packages.</p> <h2>EXIT STATUS</h2>
<p><i>ppa</i> exits with status 0 if a command completes successfully, and nonzero on errors.</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
