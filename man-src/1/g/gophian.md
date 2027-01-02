---
title: "gophian(1)"
name: "gophian"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian/"
description: "gophian – Tools to help with Debianizing Go software"
---

<p>gophian – Tools to help with Debianizing Go software</p> <h2>SYNOPSIS</h2>
<pre><code>gophian &lt;SUBCOMMAND&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Gophian is a featureful and intelligent tool to assist developers in packaging Go software for the Debian distribution.</p>
<p>So you want to package some nifty piece of software you found, and it's written in Go? Look no further than Gophian! To start out, make sure that it hasn't already been packaged using <i>https://packages.debian.org</i> or &quot;apt search&quot;. Ensure that there isn't already an existing effort by checking for any open Intent to Package (ITP) bugs using <i><a href="/docs/linux/man/1-wnpp-check/">wnpp-check</a></i>(1).</p>
<p>Next, you'll want to use <i>gophian-estimate</i>(1) to estimate the amount of work that will be needed to package this software for Debian. This subcommand will list any dependencies that are not available as packages in Debian yet in a tree format. <i>gophian-estimate-graphviz</i>(1) may also be useful to create a visual tree with Graphviz, especially for large or complex dependency graphs.</p>
<p>Then, you can use <i>gophian-make</i>(1) to prepare some initial Debian packaging for the software, including setting up a Git repo, importing the latest upstream version, and creating some packaging templates, inferring and filling in values for you when available. Refer to <i>gophian-make</i>(1) for an in-depth explanation of this subcommand's use.</p>
<p>Refer to the individual subcommand manual pages for more detailed information.</p> <h2>SUBCOMMANDS</h2>
<p><b>create-salsa-repo</b> - See <i>gophian-create-salsa-repo</i>(1)</p>
<p><b>estimate</b> - See <i>gophian-estimate</i>(1)</p>
<p><b>estimate-graphviz</b> - See <i>gophian-estimate-graphviz</i>(1)</p>
<p><b>license-text</b> - See <i>gophian-license-text</i>(1)</p>
<p><b>make</b> - See <i>gophian-make</i>(1)</p>
<p><b>search</b> - See <i>gophian-search</i>(1)</p>
<p><b>show</b> - See <i>gophian-show</i>(1)</p> <h2>OPTIONS</h2>
<p><b>--version</b> - Print version and exit.</p>
<p><b>--copyright</b> - Print copyright notice and exit.</p>
<p><b>--help</b> - Show help message and exit.</p> <h2>ENVIRONMENT</h2>
<p>The Gophian utility supports the standard <i>DEBFULLNAME</i> and <i>DEBEMAIL</i> environment variables. See <i>devscripts</i>(1) for more information about these variables.</p> <h2>AUTHORS</h2>
<p>Maintained by Maytham Alsudany &lt;maytham@debian.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Please submit bugs to https://codeberg.org/Maytha8/gophian/issues. Alternatively, you may send an email directly to the author, see <b>AUTHORS</b>.</p> <h2>SEE ALSO</h2>
<p><i>gophian-create-salsa-repo</i>(1), <i>gophian-estimate</i>(1), <i>gophian-estimate-graphviz</i>(1), <i>gophian-license-text</i>(1), <i>gophian-make</i>(1), <i>gophian-search</i>(1), <i>gophian-show</i>(1)</p>
