---
title: "ALOS_pre_process(1)"
name: "alos_pre_process"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alos_pre_process/"
description: "ALOS_pre_process – ALOS_pre_process"
---

<p>ALOS_pre_process – ALOS_pre_process</p> <h2>SYNOPSIS</h2>
<pre><code>ALOS_pre_process imagefile LEDfile [-near near_range] [-radius RE] [-swap] [-V] [-debug] [-quiet]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>creates data.raw and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.0 complex file (CEOS format): LEDfile ALOS Level 1.0 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-swap</b> do byte-swap (should be automatic) <b>-nodopp</b> does not calculate doppler (sets fd1 to zero!) <b>-npatch</b> set the number of patches <b>-fd1</b> [DOPP] sets doppler centroid [fd1] to DOPP <b>-quad</b> adjust parameters for quad pol mod (PRF/2) <b>-ALOSE</b> use ERSDAC format <b>-ALOS</b> use AUIG format (default) <b>-LED</b> write GMTSAR generic LED format output and update PRM (default) <b>-noLED</b> do not write GMTSAR generic LED format output <b>-roi</b> write roi_pac format output <b>-V</b> verbose write information) <b>-debug</b> write even more information <b>-quiet</b> don't write any information <b>-force_slope</b> chirp_slope force a value for the chirp slope <b>-chirp_ext</b> chirp_ext force a value for the chirp extension (integer) <b>-tbias</b> tbias correct the clock bias (positive value means plus) Example: ALOS_pre_process IMG-HH-ALPSRP050420840-H1.0__A LED-ALPSRP050420840-H1.0__A</p>
<p>Usage: ALOS_pre_process imagefile LEDfile [-near near_range] [-radius RE] [-swap] [-V] [-debug] [-quiet]</p>
<p>creates data.raw and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.0 complex file (CEOS format): LEDfile ALOS Level 1.0 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-swap</b> do byte-swap (should be automatic) <b>-nodopp</b> does not calculate doppler (sets fd1 to zero!) <b>-npatch</b> set the number of patches <b>-fd1</b> [DOPP] sets doppler centroid [fd1] to DOPP <b>-quad</b> adjust parameters for quad pol mod (PRF/2) <b>-ALOSE</b> use ERSDAC format <b>-ALOS</b> use AUIG format (default) <b>-LED</b> write GMTSAR generic LED format output and update PRM (default) <b>-noLED</b> do not write GMTSAR generic LED format output <b>-roi</b> write roi_pac format output <b>-V</b> verbose write information) <b>-debug</b> write even more information <b>-quiet</b> don't write any information <b>-force_slope</b> chirp_slope force a value for the chirp slope <b>-chirp_ext</b> chirp_ext force a value for the chirp extension (integer) <b>-tbias</b> tbias correct the clock bias (positive value means plus) Example: ALOS_pre_process IMG-HH-ALPSRP050420840-H1.0__A LED-ALPSRP050420840-H1.0__A</p>
