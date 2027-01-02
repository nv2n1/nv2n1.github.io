---
title: "ALOS_pre_process_SLC(1)"
name: "alos_pre_process_slc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alos_pre_process_slc/"
description: "ALOS_pre_process_SLC – ALOS_pre_process_SLC"
---

<p>ALOS_pre_process_SLC – ALOS_pre_process_SLC</p> <h2>SYNOPSIS</h2>
<pre><code>ALOS_pre_process_SLC imagefile LEDfile [-radius RE] [-swap] [-V] [-debug] [-quiet]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>creates data.SLC and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.1 complex file (CEOS format): LEDfile ALOS Level 1.1 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-SLC_factor</b> fact scale factor to convert float to int SLC [1.0] <b>-swap</b> do byte-swap (should be automatic) <b>-ALOS1</b> ALOS2 L1.1 data format <b>-ALOS2</b> ALOS2 L1.1 data format (default) <b>-LED</b> write generic LED file <b>-noLED</b> oldstyle use ldr file for orbits directlyn-V verbose write information <b>-debug</b> write even more information <b>-quiet</b> don't write any information <b>-tbias</b> tbias correct the clock bias (positive value means plus) <b>-rbias</b> tbias correct the range bias (positive value means increase near range) Example: ALOS_pre_process_SLC IMG-HH-ALOS2011986990-140813-HBQR1.1__A LED-ALOS2011986990-140813-HBQR1.1__A <b>-SLC_factor</b> 1. <b>-rbias</b> <b>-70</b>.0000 <b>-tbias</b> 0.068759</p>
<p>Usage: ALOS_pre_process_SLC imagefile LEDfile [-radius RE] [-swap] [-V] [-debug] [-quiet]</p>
<p>creates data.SLC and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.1 complex file (CEOS format): LEDfile ALOS Level 1.1 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-SLC_factor</b> fact scale factor to convert float to int SLC [1.0] <b>-swap</b> do byte-swap (should be automatic) <b>-ALOS1</b> ALOS2 L1.1 data format <b>-ALOS2</b> ALOS2 L1.1 data format (default) <b>-LED</b> write generic LED file <b>-noLED</b> oldstyle use ldr file for orbits directlyn-V verbose write information <b>-debug</b> write even more information <b>-quiet</b> don't write any information <b>-tbias</b> tbias correct the clock bias (positive value means plus) <b>-rbias</b> tbias correct the range bias (positive value means increase near range) Example: ALOS_pre_process_SLC IMG-HH-ALOS2011986990-140813-HBQR1.1__A LED-ALOS2011986990-140813-HBQR1.1__A <b>-SLC_factor</b> 1. <b>-rbias</b> <b>-70</b>.0000 <b>-tbias</b> 0.068759</p>
