---
title: "assemble_tops(1)"
name: "assemble_tops"
section: "1"
letter: "a"
url: "/docs/linux/man/1-assemble_tops/"
description: "assemble_tops – Assemble TOPSAR data"
---

<p>assemble_tops – Assemble TOPSAR data</p> <h2>SYNOPSIS</h2>
<pre><code>assemble_tops azi_1 azi_2 name_stem1 name_stem2 ... output_stem</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>Example: <br/> assemble_tops 1685 9732 \ <br/> s1a-iw1-slc-vv-20150706t135900-20150706t135925-006691-008f28-001 \ <br/> s1a-iw1-slc-vv-20150706t135925-20150706t135950-006691-008f28-001 \ <br/> s1a-iw1-slc-vv-20150706t135900-20150706t135950-006691-008f28-001</p>
<p>Output: <br/> s1a-iw1-slc-vv-20150706t135900-20150706t135950-006691-008f28-001.xml <br/> s1a-iw1-slc-vv-20150706t135900-20150706t135950-006691-008f28-001.tiff</p>
<p>Note: output files are bursts that covers area between azi_1 and azi_2, set them to 0s to output all bursts</p>
