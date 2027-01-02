---
title: "RkMountDic(3)"
name: "rkmountdic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkmountdic/"
description: "RkMountDic – mount a dictionary in the dictionary list"
---

<p><b><i>RkMountDic</i></b> - mount a dictionary in the dictionary list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkMountDic(cxnum, dicname, mode)
int cxnum;
char *dicname;
int mode;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkMountDic</i> mounts a dictionary in the dictionary list. The dictionary name is got with <i>RkGetDicList(3)</i>. <i>RkMountDic</i> appends the named dictionary to the dictionary list. The dictionary thus mounted can be used from the next run of kana-kanji conversion. <i>mode</i> is meaningless at this moment.</p>
<p>The dictionary to be mounted must not have already been mounted in the present context.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise, it returns <b><i>-1</i></b>.</p> <h2>SEE ALSO</h2>
<p><b><i>RkUnmountDic</i></b>(3)</p>
