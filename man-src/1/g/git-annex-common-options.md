---
title: "git-annex-common-options(1)"
name: "git-annex-common-options"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-common-options/"
description: "git-annex-common-options – options supported by many git-annex commands"
---

<p>git-annex-common-options – options supported by many git-annex commands</p> <h2>DESCRIPTION</h2>
<p>These common options are accepted by many git-annex commands, and may not be explicitly listed on their individual man pages. Most of these options are accepted by all git-annex commands. (Many commands also accept the git-annex-matching-options(1).)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
 
 
<dd>Force unsafe actions, such as dropping a file's content when no other source of it can be verified to still exist, or adding ignored files. Use with care.</dd> 
<dt><b>--fast</b></dt> 
<dd>Avoid some expensive operations normally performed by a command. What is avoided depends on the command, see individual command's man pages for details.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Avoid the default verbose display of what is done; only show errors.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose display. On by default but can be disabled by --quiet.</dd> 
<dt><b>--explain</b></dt> 
<dd>Display explanations of what git-annex takes into account when deciding what to do. The explanations will be inside square brackets. For example, &quot;[foo is not present here]&quot;</dd> 
 
<dd>This includes explanations of why preferred content expressions and other similar expressions like annex.largefiles match or fail to match. In these explanations, the expression is displayed, with each term followed by &quot;[TRUE]&quot; or &quot;[FALSE]&quot; to indicate the value. Irrelevant terms will be ommitted from the explanation, for example <b>&quot;exclude=* and copies=1&quot;</b> will be displayed as <b>&quot;exclude=*[FALSE]&quot;</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Display debug messages to standard error.</dd> 
<dt><b>--no-debug</b></dt> 
<dd>Disable display of debug messages.</dd> 
<dt><b>--debugfilter=name[,name..]</b></dt> 
<dd>When debug message display has been enabled by <b>--debug</b>, this filters the debug messages that are displayed to ones coming from modules with the specified names.</dd> 
 
<dd>To find the names of modules, see the full debug output, which includes the module name, eg &quot;(Utility.Process)&quot;</dd> 
 
<dd>The full module name does not need to be specified when using this, a substring of the name will do.</dd> 
 
<dd>For example, <b>--debugfilter=Process,External</b> will display debugging output when git-annex runs processes, and when it communicates with external special remotes.</dd> 
<dt><b>--numcopies=n</b></dt> 
<dd>Overrides the numcopies setting.</dd> 
<dt><b>--mincopies=n</b></dt> 
<dd>Overrides the mincopies setting.</dd> 
<dt><b>--rebalance</b></dt> 
<dd>Changes the behavior of the &quot;balanced&quot; preferred content expression to be the same as &quot;fullbalanced&quot; and the &quot;sizebalanced&quot; expression to be the same as &quot;fullsizebalanced&quot;. When those expressions are used, this can cause a lot of work to be done to rebalance repositories.</dd> 
<dt><b>--time-limit=time</b></dt> 
<dd>Limits how long a git-annex command runs. The time can be something like &quot;5h&quot;, or &quot;30m&quot; or even &quot;45s&quot; or &quot;10d&quot;.</dd> 
 
<dd>Note that git-annex may continue running for some time past the specified time limit, in order to finish processing files it started before the time limit was reached. That and a cleaner shutdown are the differences between using this option and a command like <b><a href="/docs/linux/man/1-timeout/">timeout</a>(1)</b>.</dd> 
 
<dd>When the time limit prevents git-annex from doing all it was asked to, it will exit with a special code, 101.</dd> 
<dt><b>--size-limit=size</b></dt> 
<dd>Limits the total size of annexed files that a git-annex command can process.</dd> 
 
<dd>The size can be specified with any commonly used units, for example, &quot;50gb&quot;.</dd> 
 
<dd>In some cases, an annexed file's size is not known. This option will prevent git-annex from processing such files.</dd> 
 
<dd>When the size limit prevents git-annex from acting on any files, it will exit with a special code, 101.</dd> 
<dt><b>--semitrust=repository</b></dt> 
 
<dt><b>--untrust=repository</b></dt> 
<dd>Overrides trust settings for a repository. May be specified more than once.</dd> 
 
<dd>The repository should be specified using the name of a configured remote, or the UUID or description of a repository.</dd> 
<dt><b>--trust=repository</b></dt> 
<dd>This used to override trust settings for a repository, but now will not do so, because trusting a repository can lead to data loss, and data loss is now only enabled when using the <b>--force</b> option.</dd> 
<dt><b>--trust-glacier</b></dt> 
<dd>This used to override trust settings for Glacier special remotes, but now will not do so, because it could lead to data loss, and data loss is now only enabled when using the <b>--force</b> option.</dd> 
<dt><b>--user-agent=value</b></dt> 
<dd>Overrides the User-Agent to use when downloading files from the web, or otherwise accessing web services.</dd> 
<dt><b>--notify-finish</b></dt> 
<dd>Caused a desktop notification to be displayed after each successful file download and upload.</dd> 
 
<dd>(Only supported on some platforms, e.g. Linux with dbus. A no-op when not supported.)</dd> 
<dt><b>--notify-start</b></dt> 
<dd>Caused a desktop notification to be displayed when a file upload or download has started, or when a file is dropped.</dd> 
<dt><b>-c name=value</b></dt> 
<dd>Overrides git configuration settings. May be specified multiple times.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
