---
title: "RkGetLex(3)"
name: "rkgetlex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgetlex/"
description: "RkGetLex – get morphemic information on each word that makes up the current candidate"
---

<p><b><i>RkGetLex</i></b> - get morphemic information on each word that makes up the current candidate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGetLex(cxnum, lex, maxlex)
int cxnum;
RkLex *lex;
int maxlex;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGetLex</i> gets morphemic information on each word that makes up the current candidate, and stores it in the array <i>lex</i> in sequence from the left. Right-side word information is truncated when the number of words exceeds <i>maxlex</i>.</p>
<p>The fields of the structure <i>lex</i> are loaded with the following:</p>
 <dl> 
<dt><b><i>ylen</i></b></dt> 
<dd>Byte length of the reading of a word</dd> 
<dt><b><i>klen</i></b></dt> 
<dd>Byte length of the kanji of the word</dd> 
<dt><b><i>rownum</i></b></dt> 
<dd>Row number of the word</dd> 
<dt><b><i>coldnum</i></b></dt> 
<dd>Column number of the word</dd> 
<dt><b><i>dicnum</i></b></dt> 
<dd>Not used</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>-1</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
