---
title: "gh-browse(1)"
name: "gh-browse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-browse/"
description: "gh-browse – Open the repository in the browser"
---

<p>gh-browse – Open the repository in the browser</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh browse [&lt;number&gt; | &lt;path&gt; | &lt;commit-SHA&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Open the GitHub repository in the web browser.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>Select another branch by passing in the branch name  </dd> 
<dt><b>-c</b>, <b>--commit</b> <b>&lt;string&gt;</b></dt> 
<dd>Select another commit by passing in the commit SHA, default is the last commit  </dd> 
<dt><b>-n</b>, <b>--no-browser</b></dt> 
<dd>Print destination URL instead of opening the browser  </dd> 
<dt><b>-p</b>, <b>--projects</b></dt> 
<dd>Open repository projects  </dd> 
<dt><b>-r</b>, <b>--releases</b></dt> 
<dd>Open repository releases  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format  </dd> 
<dt><b>-s</b>, <b>--settings</b></dt> 
<dd>Open repository settings  </dd> 
<dt><b>-w</b>, <b>--wiki</b></dt> 
<dd>Open repository wiki   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh browse
#=&gt; Open the home page of the current repository
$ gh browse script/
#=&gt; Open the script directory of the current repository
$ gh browse 217
#=&gt; Open issue or pull request 217
$ gh browse 77507cd94ccafcf568f8560cfecde965fcfa63
#=&gt; Open commit page
$ gh browse --settings
#=&gt; Open repository settings
$ gh browse main.go:312
#=&gt; Open main.go at line 312
$ gh browse main.go --branch bug-fix
#=&gt; Open main.go with the repository at head of bug-fix branch
$ gh browse main.go --commit=77507cd94ccafcf568f8560cfecde965fcfa63
#=&gt; Open main.go with the repository at commit 775007cd
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
