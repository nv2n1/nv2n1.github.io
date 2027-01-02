---
title: "datalad-check-dates(1)"
name: "datalad-check-dates"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-check-dates/"
description: "datalad check-dates – find repository dates that are more recent than a reference date."
---

<p><b>datalad check-dates</b> - find repository dates that are more recent than a reference date.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad check-dates [-h] [-D DATE] [--rev REVISION] [--annex {all|tree|none}] [--no-tags] [--older] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this tool is to find &quot;leaked&quot; real dates in repositories that are configured to use fake dates. It checks dates from three sources: (1) commit timestamps (author and committer dates), (2) timestamps within files of the &quot;git-annex&quot; branch, and (3) the timestamps of annotated tags.</p> <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>Root directory in which to search for Git repositories. The current working directory will be used by default. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-D</b> DATE, <b>--reference-date</b> DATE</dt> 
<dd>Compare dates to this date. If dateutil is installed, this value can be any format that its parser recognizes. Otherwise, it should be a unix timestamp that starts with a &quot;@&quot;. The default value corresponds to 01 Jan, 2018 00:00:00 -0000. Constraints: value must be a string [Default: '@1514764800']</dd> 
<dt><b>--rev</b> REVISION</dt> 
<dd>Search timestamps from commits that are reachable from REVISION. Any revision specification supported by git log, including flags like --all and --tags, can be used. This option can be given multiple times.</dd> 
<dt><b>--annex</b> {all|tree|none}</dt> 
<dd>Mode for &quot;git-annex&quot; branch search. If 'all', all blobs within the branch are searched. 'tree' limits the search to blobs that are referenced by the tree at the tip of the branch. 'none' disables search of &quot;git-annex&quot; blobs. Constraints: value must be one of ('all', 'tree', 'none') [Default: 'all']</dd> 
<dt><b>--no-tags</b></dt> 
<dd>Don't check the dates of annotated tags.</dd> 
<dt><b>--older</b></dt> 
<dd>Find dates which are older than the reference date rather than newer.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
