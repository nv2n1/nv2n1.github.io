---
title: "git-annex-log(1)"
name: "git-annex-log"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-log/"
description: "git-annex-log – shows location log information"
---

<p>git-annex-log – shows location log information</p> <h2>SYNOPSIS</h2>
<pre><code>git annex log [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays information from the history of the git-annex branch.</p>
<p>Several things can prevent that information being available to display. When git-annex-forget is used, old historical data gets cleared from the branch. When annex.private or remote.name.annex-private is configured, git-annex does not write information to the branch at all. And when annex.alwayscommit is set to false, information may not have been committed to the branch yet.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[path ...]</b></dt> 
 
 
<dd>Displays the location log for the specified file or files, showing each repository they were added to (&quot;+&quot;) and removed from (&quot;-&quot;). Note that it displays information about the file content currently at these paths, not for any different content that was there in earlier commits.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what to act on when displaying the location log for specified files.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Shows location log changes to all content, with the most recent changes first. In this mode, the names of files are not available and keys are displayed instead.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Displays the location log for the specified key.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Displays the location log for the files in the specified branch or treeish.</dd> 
<dt><b>--unused</b></dt> 
<dd>Displays the location log for files found by last run of git-annex unused.</dd> 
<dt><b>--sizesof=repository</b></dt> 
<dd>Displays a history of the total size of the annexed files in a repository over time from the creation of the repository to the present.</dd> 
 
<dd>The repository can be &quot;here&quot; for the current repository, or the name of a remote, or a repository description or uuid.</dd> 
 
<dd>Note that keys that do not have a known size are not included in the total.</dd> 
<dt><b>--sizes</b></dt> 
<dd>This is like --sizesof, but rather than display the size of a single repository, it displays the sizes of all known repositories.</dd> 
 
<dd>The output is a CSV formatted table.</dd> 
<dt><b>--totalsizes</b></dt> 
<dd>This is like <b>--sizesof</b>, but it displays the total size of all known repositories.</dd> 
<dt><b>--interval=time</b></dt> 
<dd>When using <b>--sizesof</b>, <b>--sizes</b>, and <b>--totalsizes</b>, this controls the minimum interval between displays of the size. The default is to display each new recorded size.</dd> 
 
<dd>The time is of the form &quot;30d&quot; or &quot;1y&quot;.</dd> 
<dt><b>--received</b></dt> 
<dd>Combine this option with <b>--sizesof</b> or <b>--sizes</b> to display the amount of data received into repositories since the last line was output.</dd> 
<dt><b>--gnuplot</b></dt> 
<dd>Combine this option with <b>--sizesof</b> or <b>--sizes</b> or <b>--totalsizes</b> to use <a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1) to graph the data. The gnuplot file will be left on disk for you to reuse.</dd> 
 
<dd>For example, to graph the sizes of all repositories:</dd> 
 
<dd>git-annex log --sizes --interval=1d --gnuplot</dd> 
 
<dd>To graph the amount of new data received into each repository every 30 days:</dd> 
 
<dd>git-annex log --sizes --interval=30d --gnuplot --recieved</dd> 
<dt><b>--bytes</b></dt> 
<dd>Show sizes in bytes, disabling the default nicer units.</dd> 
<dt><b>--raw-date</b></dt> 
<dd>Rather than the normal display of a date in the local time zone, displays seconds since the unix epoch.</dd> 
<dt><b>--since=date</b>, <b>--after=date</b>, <b>--until=date</b>, <b>--before=date</b>, <b>--max-count=N</b></dt> 
<dd>These options are passed through to <b>git log</b>, and can be used to limit how far back to search for location log changes.</dd> 
 
<dd>For example: <b>--since &quot;1 month ago&quot;</b></dd> 
 
<dd>These options do not have an affect when using <b>--sizesof</b>, <b>--sizes</b>, and <b>--totalsizes</b>.</dd> 
<dt><b>--gource</b></dt> 
<dd>Generates output suitable for the <b>gource</b> visualization program.</dd> 
 
<dd>This option does not have an affect when using <b>--sizesof</b>, <b>--sizes</b>, and <b>--totalsizes</b>.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
 
<dd>This option does not have an affect when using <b>--sizesof</b>, <b>--sizes</b>, and <b>--totalsizes</b>.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
 
<dd>This option does not have an affect when using <b>--sizesof</b>, <b>--sizes</b>, and <b>--totalsizes</b>.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-forget(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
