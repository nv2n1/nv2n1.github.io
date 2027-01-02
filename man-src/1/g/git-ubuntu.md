---
title: "git-ubuntu(1)"
name: "git-ubuntu"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu/"
description: "git-ubuntu – use Git with a Launchpad hosted source package repository"
---

<p>git-ubuntu – use Git with a Launchpad hosted source package repository</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu [-h] [-v | --verbose] [--retries &lt;num_retries&gt;] [--retry-backoffs &lt;backoff,...&gt;] [--proto &lt;proto&gt;] [-P | --parentfile &lt;parentfile&gt;] [-L | --pullfile &lt;pullfile&gt;] &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Ubuntu packages often have changes relative to their Debian bases, referred to as the &quot;Ubuntu delta&quot;. <i>git ubuntu</i> represents a collection of tools for dealing with these deltas, implemented as <i><a href="/docs/linux/man/1-git/">git</a></i>(1) subcommands.</p>
<p>Part of this work is performed automatically by the &quot;importer&quot;, which relies on the <i>Launchpad</i> repository as its source of truth about a given source package's publishing history. The remainder of the work needs to be handled manually, and <i>git ubuntu</i> provides a set of commands (detailed below) for doing so.</p>
<p>A key concept to understand for the git ubuntu workflow is the formalized use of git tags to track version states. These tags will look something like &quot;logical/1%2.3.4.1-1ubuntu3&quot;. (Git and debian/changelog conflict on the use of certain reserved characters, such as &quot;~&quot;, &quot;:&quot; and &quot;.&quot;. These are resolved following the Debian DEP14 version number transformation standard.)</p>
<p>The tag types used by git ubuntu are &quot;logical/&quot;, &quot;split/&quot;, The first four forms are standardized for git-ubuntu usage and generate tags, respectively, &quot;logical/%(version)s&quot;, &quot;split/%(version)s&quot;, &quot;reconstruct/%(version)s&quot;, &quot;upload/%(versions)s&quot;, where &quot;%(versions)&quot; will be replaced by the DEP14 mangling of the last version in debian/changelog as present in &lt;commitish&gt;. The last form allows free-form formatting.</p>
<p>The benefit of using these tools and this formalized tagging system is to simplify future merges from Debian, allowing them to be done as straightforward <i>git rebase</i> operations.</p>
 <h2>OPTIONS</h2>
<p>The following options are common to all <b>git-ubuntu</b> subcommands.</p>
<p>-h, --help</p>
<p>Prints the synopsis and a list of the most commonly used commands.</p>
<p>-v, --verbose</p>
<p>Makes <i>git ubuntu</i> verbose. Useful for debugging and seeing what underlying commands are run.</p>
<p>--retries &lt;num_retries&gt;</p>
<p>Number of retries to attempt for network interactions with Launchpad. The default is 5 retry attempts.</p>
<p>--retry-backoffs &lt;backoff,...&gt;</p>
<p>Comma-separated list of backoff durations (in seconds) to use between retry attempts. The default is exponential backoff (with the default --retries value, this corresponds to 1, 2 and 4 seconds between subsequent retry attempts).</p>
<p>--proto &lt;proto&gt;</p>
<p>Protocol to use when fetching the configured repositories. &quot;git&quot;, &quot;http&quot; and &quot;https&quot; are valid options, with &quot;https&quot; the default.</p>
<p>-p &lt;parentfile&gt;, --parentfile &lt;parentfile&gt;</p>
<p>Path to a parent overrides file. The import algorithm cannot always correctly determine the parenting relationship between source package publications, particularly for older historical publications. <i>git ubuntu</i> needs a mechanism to be told what the parents of a publication are when they cannot be correctly deduced. The parentfile specifies this information in the following format:</p><p>&lt;pkgname&gt; &lt;child version&gt; &lt;publish parent version&gt; &lt;changelog parent version&gt;</p><p>with one override per line. A default override file is provided with <i>git ubuntu</i> and end-users generally do not need to provide this option.</p>
<p>-l &lt;pullfile&gt;, --pullfile &lt;pullfile&gt;</p>
<p>Path to a pull overrides file. If the Launchpad source package data is inaccurate for a publish (this happens, for example, when a same-versioned source package is published multiple times with different orig tarballs), <i>git ubuntu</i> needs a mechanism to be told where to obtain accurate sources from. The pullfile specifies this information in the following format:</p><p>&lt;pkgname&gt; &lt;version&gt; &lt;url of dsc file&gt; &lt;urls of orig files&gt;</p><p>with one package per line. &quot;-&quot; for the dsc file indicates to use the one from launchpad. A default override file is provided with <i>git ubuntu</i> and end-users generally do not need to provide this option.</p> <h2>GIT UBUNTU COMMANDS</h2>
<p><b>git-ubuntu-clone</b>(1)</p>
<p>Clone a repository into a new directory.</p>
<p><b>git-ubuntu-export-orig</b>(1)</p>
<p>Export orig tarballs from the Git repository.</p>
<p><b>git-ubuntu-import</b>(1)</p>
<p>Import the Launchpad publishing history of a source package into a repository.</p>
<p><b>git-ubuntu-merge</b>(1)</p>
<p>Perform an Ubuntu merge.</p>
<p><b>git-ubuntu-queue</b>(1)</p>
<p>Interact with the unapproved queue.</p>
<p><b>git-ubuntu-remote</b>(1)</p>
<p>Manage tracked repositories.</p>
<p><b>git-ubuntu-submit</b>(1)</p>
<p>Submit changes to a repository as a Launchpad Merge Proposal.</p>
<p><b>git-ubuntu-tag</b>(1)</p>
<p>Create a tag object, respecting DEP14.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu</i> exits with status 0 if a command completes successfully. <i>git ubuntu</i> exits with nonzero exit status on errors.</p> <h2>FILES</h2>
<p>$GIT_DIR/.gitconfig, $HOME/.gitconfig</p>
<p>Some <i>git ubuntu</i> configuration is stored via <i>git config</i> in both the global user and repository local level files. Specificially:</p><p>gitubuntu.lpuser</p><p>Stores the Launchpad user name for authentication in the global user file.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a> .</p> <h2>AUTHORS</h2>
<p><i>git ubuntu</i> was started conceptually by Robie Basak, and is currently maintained by the Ubuntu Server team. Numerous contributions have been made over the years by those listed in the AUTHORS file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1)</p>
<p><a href="https://wiki.ubuntu.com/UbuntuDevelopment/Merging/GitWorkflow">https://wiki.ubuntu.com/UbuntuDevelopment/Merging/GitWorkflow</a></p>
<p><a href="http://www.justgohome.co.uk/blog/2017/07/developing-ubuntu-using-git.html">http://www.justgohome.co.uk/blog/2017/07/developing-ubuntu-using-git.html</a></p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
