---
title: "RkDeleteDic(3)"
name: "rkdeletedic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkdeletedic/"
description: "RkDeleteDic – delete specified candidates from a dictionary"
---

<p><b><i>RkDeleteDic</i></b> - delete specified candidates from a dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkDeleteDic(cxnum, dicname, wordrec)
int cxnum;
char *dicname;
char *wordrec;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkDeleteDic</i> deletes specified candidates from the dictionary named by <i>dicname</i>. Specify the word to delete in the character string <i>wordrec</i>, which is written in the format:</p>

<p>reading part-of-speech information kanji candidate</p>
<p>Writing <i>wordrec</i>, for example, as</p>

<p>(HIRAGANA) #T35 (KANJI) ...</p>
<p>will specify a candidate whose part of speech #T35 is defined by the reading &quot;(HIRAGANA)&quot; and whose spelling matches &quot;(KANJI)&quot;.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise it returns <b><i>-1</i></b>. It also returns <b><i>-1</i></b>, without doing anything, if it has been run in a conversion mode context.</p>
