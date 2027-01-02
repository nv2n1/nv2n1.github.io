---
title: "dbverify(1)"
name: "dbverify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbverify/"
description: "dbverify – Check a Lifelines database"
---

<p>dbverify – Check a Lifelines database</p> <h2>SYNOPSIS</h2>
<pre><code>dbverify [ options ] file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dbverify</b> command.</p>
<p>The dbverify program is a companion program of the <i>Lifelines</i> genealogy software, and is used to check an existing lifelines database for errors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Perform all checks (does not include fixes)</dd> 
<dt><b>-g</b></dt> 
<dd>Check for ghosts (names/refns)</dd> 
<dt><b>-G</b></dt> 
<dd>Check for &amp; fix ghosts (names/refns)</dd> 
<dt><b>-i</b></dt> 
<dd>Check individuals</dd> 
<dt><b>-f</b></dt> 
<dd>Check families</dd> 
<dt><b>-F</b></dt> 
<dd>Alter any bad family lineage pointers (to _badptr)</dd> 
<dt><b>-h</b></dt> 
<dd>command-line help</dd> 
<dt><b>-s</b></dt> 
<dd>Check sours</dd> 
<dt><b>-e</b></dt> 
<dd>Check events</dd> 
<dt><b>-x</b></dt> 
<dd>Check others</dd> 
<dt><b>-l</b></dt> 
<dd>Check database structure</dd> 
<dt><b>-m</b></dt> 
<dd>Check for records missing data entries</dd> 
<dt><b>-M</b></dt> 
<dd>Fix records missing data entries</dd> 
<dt><b>-D</b></dt> 
<dd>Fix bad delete entries</dd> 
<dt><b>-n</b></dt> 
<dd>Noisy (echo every record processed)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Perrier &lt;bubulle@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
