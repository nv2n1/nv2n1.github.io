---
title: "lp-milestones(1)"
name: "lp-milestones"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-milestones/"
description: "lp-milestones – work with milestones in Launchpad"
---

<p>lp-milestones – work with milestones in Launchpad</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-milestones &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-milestones</b> allows you to create, delete, and rename milestones, as well as create a release from a milestone.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the possible commands that can be passed to <b>lp-milestones</b>:</p>
<dl> 
<dt><b>help commands</b></dt> 
<dd>List all supported commands</dd> 
<dt><b>create &lt;<i>projectname</i>&gt;/&lt;<i>seriesname</i>&gt;/&lt;<i>milestonename</i>&gt;</b></dt> 
<dd>Create a milestone.</dd> 
<dt><b>delete &lt;<i>projectname</i>&gt;/&lt;<i>milestonename</i>&gt;</b></dt> 
<dd>Delete a milestone. Note that this cannot delete a milestone with releases on it (yet).</dd> 
<dt><b>release &lt;<i>projectname</i>&gt;/&lt;<i>milestonename</i>&gt;</b></dt> 
<dd>Create a release from a milestone.</dd> 
<dt><b>rename &lt;<i>projectname</i>&gt;/&lt;<i>milestonename</i>&gt; &lt;<i>newname</i>&gt;</b></dt> 
<dd>Rename a milestone.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>lp-milestones</b> was written by Robert Collins &lt;robert.collins@canonical.com&gt;, and this manual page was written by Nathan Handler &lt;nhandler@ubuntu.com&gt;.</p>
