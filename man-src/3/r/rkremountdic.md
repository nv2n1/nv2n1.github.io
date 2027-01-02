---
title: "RkRemountDic(3)"
name: "rkremountdic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkremountdic/"
description: "RkRemountDic – modify the priority order of a dictionary already in the dictionary list"
---

<p><b><i>RkRemountDic</i></b> - modify the priority order of a dictionary already in the dictionary list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkRemountDic(cxnum, dicname, pos)
int cxnum;
char *dicname;
int pos;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkRemountDic</i> modifies the priority order of A dictionary already in the dictionary list. It moves a dictionary already mounted in the dictionary list to the end of the list if <i>pos</i> is 0, otherwise, to the beginning of the list.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise, it returns <b><i>-1</i></b>.</p> <h2>SEE ALSO</h2>
<p><b><i>RkMountDic</i></b>(3)</p>
