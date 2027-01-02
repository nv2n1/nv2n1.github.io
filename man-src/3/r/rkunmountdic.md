---
title: "RkUnmountDic(3)"
name: "rkunmountdic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkunmountdic/"
description: "RkUnmountDic – unmount a dictionary from the dictionary list"
---

<p><b><i>RkUnmountDic</i></b> - unmount a dictionary from the dictionary list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkUnmountDic(cxnum, dicname)
int cxnum;
char *dicname;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkUnmountDic</i> unmounts the dictionary named by <i>dicname</i> from the dictionary list. The dictionary thus unmounted is removed from the next run of kana-kanji conversion.</p>
<p>The dictionary to be unmounted must have already been mounted in the present context.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise it returns <b><i>-1</i></b>.</p> <h2>SEE ALSO</h2>
<p><b><i>RkMountDic</i></b>(3)</p>
