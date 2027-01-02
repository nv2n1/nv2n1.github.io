---
title: "RkGetDicList(3)"
name: "rkgetdiclist"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgetdiclist/"
description: "RkGetDicList – get the name of a dictionary that can be added to the dictionary list"
---

<p><b><i>RkGetDicList</i></b> - get the name of a dictionary that can be added to the dictionary list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGetDicList(cxnum, dics, maxdics)
int cxnum;
char *dics;
int maxdics;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGetDicList</i> gets the name of a dictionary that can be added to the dictionary list.</p>
<p>Multiple dictionaries can be simultaneously used during kana-kanji conversion. The simultaneously available dictionaries are chained to the dictionary list in the conversion context. The dictionary named at the beginning of the dictionary list is referenced first of all and candidates generated from it are also treated on a priority basis. Dictionaries are identified by the dictionary name in the dictionary table.</p>
<p>Dictionary names are got in the area <i>dics</i> in the following format:</p>

<p>dictionary-name-1 ¡ï0 dictionary-name-2 ¡ï0 ... dictionary-name-n ¡ï0 ¡ï0</p>
<p>The size of the area <i>dics</i> is given in bytes by <i>maxdics</i>. The dictionary list is truncated in character strings when it exceeds this size.</p> <h2>RETURN VALUE</h2>
<p>This function returns number of dictionary names, or returns <b><i>-1</i></b> if the context is invalid.</p>
