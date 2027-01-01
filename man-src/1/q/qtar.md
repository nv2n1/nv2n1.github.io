---
title: "qtar(1)"
name: "qtar"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtar/"
description: "qtar – a somewhat shorter tar invocation"
---

<p>qtar – a somewhat shorter tar invocation</p> <h2>Syntax</h2>
<p><b>qtar</b> [<b>-x</b>] [<b>--ext</b>|<b>--svn</b>] <i>archive_file</i> [<i>tar-options</i>...] <i>files</i>...</p> <h2>Options</h2>
<dl> 
<dt><b>-x</b></dt> 
<dd>Exclude SCM directories like &quot;CVS&quot;, &quot;.svn&quot;, &quot;.hg&quot; and &quot;.git&quot;.</dd> 
<dt><b>--ext</b></dt> 
<dd>Sort files by extension</dd> 
<dt><b>--svn</b></dt> 
<dd>Sort files such that file.c and .svn/file.c are next to each other, to yield better compression of SVN checkout tar archives where the .svn file is often a copy of the former.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
