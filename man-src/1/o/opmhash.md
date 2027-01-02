---
title: "opmhash(1)"
name: "opmhash"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opmhash/"
description: "opmhash – Hasher for summary keywords in Eclipse files"
---

<p>opmhash – Hasher for summary keywords in Eclipse files</p> <h2>SYNOPSIS</h2>
<pre><code>opmhash [OPTIONS] ECL_DECK_FILENAME [ECL_DECK_FILENAME_2] [ECL_DECK_FILENAME_3] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the opmhash program is to load a deck and create a summary, by diffing two such summaries it is simple to determine if two decks are similar. For each keyword a hash of the normalized content is calculated. The output of the program will look like this:</p>
<dl> 
<dt>RUNSPEC</dt> 
<dd>: 13167205945009276792</dd> 
<dt>TITLE</dt> 
<dd>: 16047371705964514902</dd> 
<dt>DIMENS</dt> 
<dd>: 1264233216877515756</dd> 
<dt>NONNC</dt> 
<dd>: 10052807539267647959</dd> 
<dt>OIL</dt> 
<dd>: 6013609912232720008</dd> 
<dt>WATER</dt> 
<dd>: 14106203893673265964</dd> 
<dt>Total</dt> 
<dd>: 7362809723723482303</dd>
</dl>
<p>Where the 'random' integer following each keyword is the hash of the content of that keyword. The hashing is insensitive to changes in white-space and comments and file location. At the bottom comes a total hash of the complete content. The hash of each keyword is insensitive to shuffling of keywords, but the total hash depends on the keyword order.</p> <h2>OPTIONS</h2>
<p><b>-l</b> : Add filename and linenumber information to each keyword.</p>
<p><b>-s</b> : Short form - only print the hash of the complete deck.</p>
<p><b>-S</b> : Silent form - will not print any deck output.</p>
<p>It is possible to add multiple deck arguments, they are then scanned repeatedly, and the decks are compared. In the case of multiple deck arguments the exit status of the program will be zero if all are equal and nonzero in case of differences.</p>
