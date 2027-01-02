---
title: "RkDefineDic(3)"
name: "rkdefinedic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkdefinedic/"
description: "RkDefineDic – define specified candidates in the dictionary"
---

<p><b><i>RkDefineDic</i></b> - define specified candidates in the dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkDefineDic(cxnum, dicname, wordrec)
int cxnum;
char *dicname;
char *wordrec;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkDefineDic</i> defines specified candidates in the dictionary named by <i>dicname</i>. Specify the word to add in the character string <i>wordrec</i>, which is written in the format:</p>

<p>reading part-of-speech information kanji candidate</p>
<p>Writing <i>wordrec</i>, for example, as</p>

<p>(HIRAGANA) #T35 (KANJI) ...</p>
<p>will specify a candidate whose part of speech #T35 is defined by the reading &quot;(HIRAGANA)&quot; and whose spelling matches &quot;(KANJI)&quot;.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b> if successful; otherwise it returns <b><i>-1</i></b>. It also returns <b><i>-1</i></b>, without doing anything, if it has been run in a conversion mode context.</p>
