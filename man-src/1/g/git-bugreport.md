---

title: "git-bugreport(1)"
name: "git-bugreport"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-bugreport/"
description: "git-bugreport – Collect information for user to file a bug report"
---

<p>git-bugreport – Collect information for user to file a bug report</p> <h2>SYNOPSIS</h2>
<pre><code>git bugreport [(-o | --output-directory) &lt;path&gt;]
                [(-s | --suffix) &lt;format&gt; | --no-suffix]
                [--diagnose[=&lt;mode&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>Collects information about the user’s machine, Git client, and repository state, in addition to a form requesting information about the behavior the user observed, and stores it in a single text file which the user can then share, for example to the Git mailing list, in order to report an observed bug.</p>
<p>The following information is requested from the user:</p>

<p>•Reproduction steps</p>

<p>•Expected behavior</p>

<p>•Actual behavior</p>
<p>The following information is captured automatically:</p>

<p>•<i>git version --build-options</i></p>

<p>•uname sysname, release, version, and machine strings</p>

<p>•Compiler-specific info string</p>

<p>•A list of enabled hooks</p>

<p>•$SHELL</p>
<p>Additional information may be gathered into a separate zip archive using the <b>--diagnose</b> option, and can be attached alongside the bugreport document to provide additional context to readers.</p>
<p>This tool is invoked via the typical Git setup process, which means that in some cases, it might not be able to launch - for example, if a relevant config file is unreadable. In this kind of scenario, it may be helpful to manually gather the kind of information listed above when manually asking for help.</p> <h2>OPTIONS</h2>
<p>-o &lt;path&gt;, --output-directory &lt;path&gt;</p>
<p>Place the resulting bug report file in <i>&lt;path&gt;</i> instead of the current directory.</p>
<p>-s &lt;format&gt;, --suffix &lt;format&gt;, --no-suffix</p>
<p>Specify an alternate suffix for the bugreport name, to create a file named <i>git-bugreport-&lt;formatted-suffix&gt;</i>. This should take the form of a <a href="/docs/linux/man/3-strftime/">strftime</a>(3) format string; the current local time will be used. <b>--no-suffix</b> disables the suffix and the file is just named <b>git-bugreport</b> without any disambiguation measure.</p>
<p>--no-diagnose, --diagnose[=&lt;mode&gt;]</p>
<p>Create a zip archive of supplemental information about the user’s machine, Git client, and repository state. The archive is written to the same output directory as the bug report and is named <i>git-diagnostics-&lt;formatted-suffix&gt;</i>.</p><p>Without <b>mode</b> specified, the diagnostic archive will contain the default set of statistics reported by <b>git</b> <b>diagnose</b>. An optional <b>mode</b> value may be specified to change which information is included in the archive. See <b>git-diagnose</b>(1) for the list of valid values for <b>mode</b> and details about their usage.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
