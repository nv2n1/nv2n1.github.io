---
title: "RkGetStat(3)"
name: "rkgetstat"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgetstat/"
description: "RkGetStat – get analysis information about the current candidate"
---

<p><b><i>RkGetStat</i></b> - get analysis information about the current candidate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGetStat(cxnum, stat)
int cxnum;
Rkstat *stat;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGetStat</i> gets analysis information about the current candidate. The fields of the structure <i>stat</i> are loaded with the following:</p>
 <dl> 
<dt><b><i>bunnum</i></b></dt> 
<dd>Current clause number</dd> 
<dt><b><i>candnum</i></b></dt> 
<dd>Current candidate number</dd> 
<dt><b><i>maxcand</i></b></dt> 
<dd>Number of candidates for the current clause</dd> 
<dt><b><i>diccand</i></b></dt> 
<dd><b><i>maxcand</i></b> less the mode specification of <b><i>RkBgnBun</i></b>(3)</dd> 
<dt><b><i>ylen</i></b></dt> 
<dd>Byte length of the reading of the current candidate</dd> 
<dt><b><i>klen</i></b></dt> 
<dd>Byte length of the kanji of the current candidate</dd> 
<dt><b><i>tlen</i></b></dt> 
<dd>Number of words making up the current candidate</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This function returns <b><i>0</i></b>, or returns <b><i>-1</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
