---
title: "cwhois(3)"
name: "cwhois"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cwhois/"
description: "CWHOIS – whois client"
---

<p>CWHOIS – whois client</p>
 <h2>SYNOPSIS</h2>
<p>cwhois [-a|-F|-L|-m|-M|-r|-S|-R] [-h hostname] [-s source[[,source]...]] [-T type[[,type]...]] [-i attr[[,attr]...]] keys</p><p>cwhois [-t type]</p><p>cwhois [-v type]</p><h2>DESCRIPTION</h2>
<p><b>cwhois</b> Simple whois client that gives you back output, compatiable with RIPE DB v2, if you'll ask it to.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>search all databases</dd> 
<dt><b>-F</b></dt> 
<dd>fast raw output</dd> 
<dt><b>-L</b></dt> 
<dd>find all Less specific matches</dd> 
<dt><b>-m</b></dt> 
<dd>find first level more specific matches</dd> 
<dt><b>-M</b></dt> 
<dd>find all More specific matches</dd> 
<dt><b>-r</b></dt> 
<dd>turn off recursive lookups</dd> 
<dt><b>-S</b></dt> 
<dd>tell server to leave out 'syntactic sugar'</dd> 
<dt><b>-R</b></dt> 
<dd>force to show local copy of the domain object even if it contains referral</dd> 
<dt><b>-h hostname</b></dt> 
<dd>search alternate server</dd> 
<dt><b>-s source[[,source]...]</b></dt> 
<dd>search databases with source 'source'</dd> 
<dt><b>-T type[[,type]...]</b></dt> 
<dd>only look for objects of type 'type'</dd> 
<dt><b>-i attr[[,attr]...]</b></dt> 
<dd>do an inverse lookup for specified attributes</dd> 
<dt><b>-t type</b></dt> 
<dd>requests template for object of type 'type'</dd> 
<dt><b>-v type</b></dt> 
<dd>requests verbose template for object of type 'type'  </dd>
</dl> <h2>HINT</h2>
<p>Please note that most of these flags are NOT understood by non RIPE whois servers!</p>
 <h2>SEE ALSO</h2>
<p><b>Website</b> &lt;http://www.ripe.net/tools/&gt;</p>
 <h2>AUTHOR</h2>
<p>CWHOIS was written by Timur Bakeyev &lt;timur@ripe.net&gt;.</p>
<p>This manual page was written by Jan Wagner &lt;waja@cyconet.org&gt;, for the Debian project (but may be used by others).</p>
