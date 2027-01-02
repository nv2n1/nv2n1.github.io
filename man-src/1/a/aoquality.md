---
title: "aoquality(1)"
name: "aoquality"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aoquality/"
description: "AOQuality – Handle AOFlagger measurement set quality statistics"
---

<p>AOQuality – Handle AOFlagger measurement set quality statistics</p> <h2>SYNOPSIS</h2>
<pre><code>aoquality &lt;action&gt; [options]</code></pre><h2>ACTIONS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>Get more info about an action (usage: 'aoquality help &lt;action&gt;')</dd> 
<dt><b>collect</b> [-c/-tf/-h] &lt;ms&gt; [quack timesteps] [list of antennae]</dt> 
<dd>The collect action will go over a whole measurement set and collect the default statistics. It will write the results in the quality subtables of the main measurement set.</dd>
<dd>Currently, the default statistics are: RFIRatio, Count, Mean, SumP2, DCount, DMean, DSumP2.</dd> 
 
<dd>The subtables that will be updated are: QUALITY_KIND_NAME, QUALITY_TIME_STATISTIC, QUALITY_FREQUENCY_STATISTIC and QUALITY_BASELINE_STATISTIC.</dd> 
 
<dd><b>-c</b> will use the CORRECTED_DATA column. and writes them in the quality tables.</dd></dl>
<dl> 
<dt><b>combine</b> &lt;target_ms&gt; [&lt;in_ms&gt; [&lt;in_ms&gt; ..]</dt> 
<dd>This will read all given input measurement sets, combine the statistics and write the results to a target measurement set. The target measurement set should not exist beforehand.</dd> 
<dt><b>histogram</b> &lt;query&gt; &lt;ms&gt;</dt> 
<dd>Various histogram actions.</dd>
<dd>Query can be: rfislope - performs linear regression on the part of the histogram that should contain the RFI. Reports one value per polarisation.</dd></dl>
<dl> 
<dt><b>liststats</b></dt> 
<dd>Display a list of possible statistic kinds.</dd> 
<dt><b>query_b</b> &lt;kind&gt; &lt;ms&gt;</dt> 
<dd>Prints the given statistic for each baseline.</dd> 
<dt><b>query_t</b> &lt;kind&gt; &lt;ms&gt;</dt> 
<dd>Print the given statistic for each time step.</dd> 
<dt><b>query_f</b> &lt;kind&gt; &lt;ms&gt;</dt> 
<dd>Print the given statistic for each frequency.</dd> 
<dt><b>query_g</b> &lt;kind&gt; &lt;ms&gt;</dt> 
<dd>Print the given statistic for this measurement set.</dd> 
<dt><b>remove</b> [ms]</dt> 
<dd>Completely remove all quality tables from the measurement set.</dd> 
<dt><b>summarize</b> &lt;ms&gt;</dt> 
<dd>Gives a summary of the statistics in the measurement set.</dd> 
<dt><b>summarizerfi</b></dt> 
<dd>Give a summary of the rfi statistics.</dd>
</dl>
<p>A few actions take a statistic kind. Some common statistic kinds are: StandardDeviation, Variance, Mean, RFIPercentage, RFIRatio, Count. These are case sensitive. Run 'aoquality liststats' for a full list.</p>
