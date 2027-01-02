---
title: "repo-status(1)"
name: "repo-status"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-status/"
description: "repo – repo status – manual page for repo status"
---

<p>repo – repo status - manual page for repo status</p> <h2>SYNOPSIS</h2>
<pre><code>repo status [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Show the working tree status</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>-o</b>, <b>--orphans</b></dt> 
<dd>include objects in working directory outside of repo projects</dd>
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
<p>Run `repo help status` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>'repo status' compares the working tree to the staging area (aka index), and the most recent commit on this branch (HEAD), in each project specified. A summary is displayed, one line per file where there is a difference between these three states.</p>
<p>The <b>-j</b>/--jobs option can be used to run multiple status queries in parallel.</p>
<p>The <b>-o</b>/--orphans option can be used to show objects that are in the working directory, but not associated with a repo project. This includes unmanaged top-level files and directories, but also includes deeper items. For example, if dir/subdir/proj1 and dir/subdir/proj2 are repo projects, dir/subdir/proj3 will be shown if it is not known to repo.</p>
<p>Status Display</p>
<p>The status display is organized into three columns of information, for example if the file 'subcmds/status.py' is modified in the project 'repo' on branch 'devwork':</p>
<dl> 
<dt>project repo/</dt> 
<dd>branch devwork</dd> 
<dt><b>-m</b></dt> 
<dd>subcmds/status.py</dd>
</dl>
<p>The first column explains how the staging area (index) differs from the last commit (HEAD). Its values are always displayed in upper case and have the following meanings:</p>
<dl> 
<dt>-:</dt> 
<dd>no difference</dd> 
<dt>A:</dt> 
<dd>added (not in HEAD, in index )</dd> 
<dt>M:</dt> 
<dd>modified ( in HEAD, in index, different content )</dd> 
<dt>D:</dt> 
<dd>deleted ( in HEAD, not in index )</dd> 
<dt>R:</dt> 
<dd>renamed (not in HEAD, in index, path changed )</dd> 
<dt>C:</dt> 
<dd>copied (not in HEAD, in index, copied from another)</dd> 
<dt>T:</dt> 
<dd>mode changed ( in HEAD, in index, same content )</dd> 
<dt>U:</dt> 
<dd>unmerged; conflict resolution required</dd>
</dl>
<p>The second column explains how the working directory differs from the index. Its values are always displayed in lower case and have the following meanings:</p>
<dl> 
<dt>-:</dt> 
<dd>new / unknown (not in index, in work tree )</dd> 
<dt>m:</dt> 
<dd>modified ( in index, in work tree, modified )</dd> 
<dt>d:</dt> 
<dd>deleted ( in index, not in work tree )</dd>
</dl>
