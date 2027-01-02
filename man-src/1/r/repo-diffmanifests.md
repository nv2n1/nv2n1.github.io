---
title: "repo-diffmanifests(1)"
name: "repo-diffmanifests"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-diffmanifests/"
description: "repo – repo diffmanifests – manual page for repo diffmanifests"
---

<p>repo – repo diffmanifests - manual page for repo diffmanifests</p> <h2>SYNOPSIS</h2>
<pre><code>repo diffmanifests manifest1.xml [manifest2.xml] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Manifest diff utility</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--raw</b></dt> 
<dd>display raw diff</dd> 
<dt><b>--no-color</b></dt> 
<dd>does not display the diff in color</dd> 
<dt><b>--pretty-format=</b>&lt;FORMAT&gt;</dt> 
<dd>print the log using a custom git pretty format string</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl>
<p>Run `repo help diffmanifests` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The repo diffmanifests command shows differences between project revisions of manifest1 and manifest2. if manifest2 is not specified, current manifest.xml will be used instead. Both absolute and relative paths may be used for manifests. Relative paths start from project's &quot;.repo/manifests&quot; folder.</p>
<p>The <b>--raw</b> option Displays the diff in a way that facilitates parsing, the project pattern will be &lt;status&gt; &lt;path&gt; &lt;revision from&gt; [&lt;revision to&gt;] and the commit pattern will be &lt;status&gt; &lt;onelined log&gt; with status values respectively :</p>
<dl> 
 
<dd>A = Added project R = Removed project C = Changed project U = Project with unreachable revision(s) (revision(s) not found)</dd>
</dl>
<p>for project, and</p>
<dl> 
 
<dd>A = Added commit R = Removed commit</dd>
</dl>
<p>for a commit.</p>
<p>Only changed projects may contain commits, and commit status always starts with a space, and are part of last printed project. Unreachable revisions may occur if project is not up to date or if repo has not been initialized with all the groups, in which case some projects won't be synced and their revisions won't be found.</p>
