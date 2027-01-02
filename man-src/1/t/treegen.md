---
title: "treeGen(1)"
name: "treegen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-treegen/"
description: "treeGen – Enumerate rooted tree topologies, subject to constraints on"
---

<p>treeGen – Enumerate rooted tree topologies, subject to constraints on</p> <h2>DESCRIPTION</h2>
<p>Enumerate rooted tree topologies, subject to constraints on monophyletic groups. An outgroup is assumed to be specified.</p> <h2>SYNOPSIS</h2>
<p>treeGen spec1,spec2,spec3,... [group1,group2,...] &gt; outfile OR</p><dl> 
 
<dd>treeGen '*speciesFile' ['*groupFile'] &gt; outfile</dd> 
 
<dd>(where speciesFile/groupFile contain whitespace-delimited names) The last species listed is assumed to be the outgroup.</dd> 
 
<dd>The optional &quot;groups&quot; classification can be used to define monophyletic groups. Each species may be assigned a nonnegative integer indicating its group, with 0 indicating no group assignment. The integers should appear in the same order as the species names. For example,</dd> 
 
<dd>treeGen human,chimp,macaque,mouse,rat,dog,horse,fugu 1,1,1,2,2,0,0,0</dd> 
 
<dd>could be used to generate all topologies of the specified vertebrate species such that the primates (human, chimp, and macaque) and the rodents (mouse and rat) appear as monophyletic groups. The outgroup should always be assigned a group of 0 (a nonzero value will be ignored).</dd>
</dl><h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
