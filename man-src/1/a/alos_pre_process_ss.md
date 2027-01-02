---
title: "ALOS_pre_process_SS(1)"
name: "alos_pre_process_ss"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alos_pre_process_ss/"
description: "ALOS_pre_process_SS – ALOS_pre_process_SS"
---

<p>ALOS_pre_process_SS – ALOS_pre_process_SS</p> <h2>SYNOPSIS</h2>
<pre><code>ALOS_pre_process_SS imagefile LEDfile [-near near_range] [-radius RE] [-swath swath#] [-burst_skip] [-num_burst] [-swap] [-V] [-debug] [-quiet]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>creates data.raw and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.0 complex file (CEOS format): LEDfile ALOS Level 1.0 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-swath</b> specify swath number 1-5 [default 4] <b>-burst_skip</b> number of burst to skip before starting output (1559 lines/burst) <b>-num_burst</b> number of burst to process [default all]</p>
<dl> 
 
<dd>there are 72 bursts in a WB1 frame</dd>
</dl>
<p><b>-swap</b> do byte-swap (should be automatic) <b>-fd1</b> [DOPP] sets doppler centroid [fd1] to DOPP <b>-V</b> verbose write information) <b>-debug</b> write even more information <b>-quiet</b> don't write any information Example: ALOS_pre_process_SS IMG-HH-ALPSRS049842950-W1.0__D LED-ALPSRS049842950-W1.0__D <b>-near</b> 847916 <b>-radius</b> 6371668.872945 <b>-burst_skip</b> 5 <b>-num_burst</b> 36</p>
<dl> 
<dt>burst #</dt> 
<dd>look_angle #lines_burst</dd> 
<dt>1</dt> 
<dd>20.1 247</dd> 
<dt>2</dt> 
<dd>26.1 356</dd> 
<dt>3</dt> 
<dd>30.6 274</dd> 
<dt>4</dt> 
<dd>34.1 355</dd> 
<dt>5</dt> 
<dd>36.5 327</dd>
</dl>
<p>Usage: ALOS_pre_process_SS imagefile LEDfile [-near near_range] [-radius RE] [-swath swath#] [-burst_skip] [-num_burst] [-swap] [-V] [-debug] [-quiet]</p>
<p>creates data.raw and writes out parameters (PRM format) to stdout</p>
<p>imagefile ALOS Level 1.0 complex file (CEOS format): LEDfile ALOS Level 1.0 LED file (CEOS leaderfile format):</p>
<dl> 
 
<dd>options:</dd>
</dl>
<p><b>-near</b> near_range specify the near_range (m) <b>-radius</b> RE specify the local earth radius (m) <b>-swath</b> specify swath number 1-5 [default 4] <b>-burst_skip</b> number of burst to skip before starting output (1559 lines/burst) <b>-num_burst</b> number of burst to process [default all]</p>
<dl> 
 
<dd>there are 72 bursts in a WB1 frame</dd>
</dl>
<p><b>-swap</b> do byte-swap (should be automatic) <b>-fd1</b> [DOPP] sets doppler centroid [fd1] to DOPP <b>-V</b> verbose write information) <b>-debug</b> write even more information <b>-quiet</b> don't write any information Example: ALOS_pre_process_SS IMG-HH-ALPSRS049842950-W1.0__D LED-ALPSRS049842950-W1.0__D <b>-near</b> 847916 <b>-radius</b> 6371668.872945 <b>-burst_skip</b> 5 <b>-num_burst</b> 36</p>
<dl> 
<dt>burst #</dt> 
<dd>look_angle #lines_burst</dd> 
<dt>1</dt> 
<dd>20.1 247</dd> 
<dt>2</dt> 
<dd>26.1 356</dd> 
<dt>3</dt> 
<dd>30.6 274</dd> 
<dt>4</dt> 
<dd>34.1 355</dd> 
<dt>5</dt> 
<dd>36.5 327</dd>
</dl>
