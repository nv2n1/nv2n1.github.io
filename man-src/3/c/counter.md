---
title: "counter(3)"
name: "counter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-counter/"
description: "counter – Procedures for counters and histograms"
---

<p>counter – Procedures for counters and histograms</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require counter ?2.0.6?</p><p>::counter::init tag args</p><p>::counter::count tag ?delta? ?instance?</p><p>::counter::start tag instance</p><p>::counter::stop tag instance</p><p>::counter::get tag args</p><p>::counter::exists tag</p><p>::counter::names</p><p>::counter::histHtmlDisplay tag args</p><p>::counter::reset tag args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>counter</b> package provides a counter facility and can compute statistics and histograms over the collected data.</p>
<dl> 
<dt><b>::counter::init</b> <i>tag args</i></dt> 
<dd>This defines a counter with the name <i>tag</i>. The <i>args</i> determines the characteristics of the counter. The <i>args</i> are</dd>
</dl> <dl> 
<dt><b>-group</b> <i>name</i></dt> 
<dd>Keep a grouped counter where the name of the histogram bucket is passed into <b>::counter::count</b>.</dd> 
<dt><b>-hist</b> <i>bucketsize</i></dt> 
<dd>Accumulate the counter into histogram buckets of size <i>bucketsize</i>. For example, if the samples are millisecond time values and <i>bucketsize</i> is 10, then each histogram bucket represents time values of 0 to 10 msec, 10 to 20 msec, 20 to 30 msec, and so on.</dd> 
<dt><b>-hist2x</b> <i>bucketsize</i></dt> 
<dd>Accumulate the statistic into histogram buckets. The size of the first bucket is <i>bucketsize</i>, each other bucket holds values 2 times the size of the previous bucket. For example, if <i>bucketsize</i> is 10, then each histogram bucket represents time values of 0 to 10 msec, 10 to 20 msec, 20 to 40 msec, 40 to 80 msec, and so on.</dd> 
<dt><b>-hist10x</b> <i>bucketsize</i></dt> 
<dd>Accumulate the statistic into histogram buckets. The size of the first bucket is <i>bucketsize</i>, each other bucket holds values 10 times the size of the previous bucket. For example, if <i>bucketsize</i> is 10, then each histogram bucket represents time values of 0 to 10 msec, 10 to 100 msec, 100 to 1000 msec, and so on.</dd> 
<dt><b>-lastn</b> <i>N</i></dt> 
<dd>Save the last <i>N</i> values of the counter to maintain a &quot;running average&quot; over the last <i>N</i> values.</dd> 
<dt><b>-timehist</b> <i>secsPerMinute</i></dt> 
<dd>Keep a time-based histogram. The counter is summed into a histogram bucket based on the current time. There are 60 per-minute buckets that have a size determined by <i>secsPerMinute</i>, which is normally 60, but for testing purposes can be less. Every &quot;hour&quot; (i.e., 60 &quot;minutes&quot;) the contents of the per-minute buckets are summed into the next hourly bucket. Every 24 &quot;hours&quot; the contents of the per-hour buckets are summed into the next daily bucket. The counter package keeps all time-based histograms in sync, so the first <i>secsPerMinute</i> value seen by the package is used for all subsequent time-based histograms.</dd>
</dl> <dl> 
<dt><b>::counter::count</b> <i>tag</i> ?<i>delta</i>? ?<i>instance</i>?</dt> 
<dd>Increment the counter identified by <i>tag</i>. The default increment is 1, although you can increment by any value, integer or real, by specifying <i>delta</i>. You must declare each counter with <b>::counter::init</b> to define the characteristics of counter before you start to use it. If the counter type is <b>-group</b>, then the counter identified by <i>instance</i> is incremented.</dd> 
<dt><b>::counter::start</b> <i>tag instance</i></dt> 
<dd>Record the starting time of an interval. The <i>tag</i> is the name of the counter defined as a <b>-hist</b> value-based histogram. The <i>instance</i> is used to distinguish this interval from any other intervals that might be overlapping this one.</dd> 
<dt><b>::counter::stop</b> <i>tag instance</i></dt> 
<dd>Record the ending time of an interval. The delta time since the corresponding <b>::counter::start</b> call for <i>instance</i> is recorded in the histogram identified by <i>tag</i>.</dd> 
<dt><b>::counter::get</b> <i>tag args</i></dt> 
<dd>Return statistics about a counter identified by <i>tag</i>. The <i>args</i> determine what value to return:</dd>
</dl> <dl> 
<dt><b>-total</b></dt> 
<dd>Return the total value of the counter. This is the default if <i>args</i> is not specified.</dd> 
<dt><b>-totalVar</b></dt> 
<dd>Return the name of the total variable. Useful for specifying with -textvariable in a Tk widget.</dd> 
<dt><b>-N</b></dt> 
<dd>Return the number of samples accumulated into the counter.</dd> 
<dt><b>-avg</b></dt> 
<dd>Return the average of samples accumulated into the counter.</dd> 
<dt><b>-avgn</b></dt> 
<dd>Return the average over the last <i>N</i> samples taken. The <i>N</i> value is set in the <b>::counter::init</b> call.</dd> 
<dt><b>-hist</b> <i>bucket</i></dt> 
<dd>If <i>bucket</i> is specified, then the value in that bucket of the histogram is returned. Otherwise the complete histogram is returned in array get format sorted by bucket.</dd> 
<dt><b>-histVar</b></dt> 
<dd>Return the name of the histogram array variable.</dd> 
<dt><b>-histHour</b></dt> 
<dd>Return the complete hourly histogram in array get format sorted by bucket.</dd> 
<dt><b>-histHourVar</b></dt> 
<dd>Return the name of the hourly histogram array variable.</dd> 
<dt><b>-histDay</b></dt> 
<dd>Return the complete daily histogram in array get format sorted by bucket.</dd> 
<dt><b>-histDayVar</b></dt> 
<dd>Return the name of the daily histogram array variable.</dd> 
<dt><b>-resetDate</b></dt> 
<dd>Return the clock seconds value recorded when the counter was last reset.</dd> 
<dt><b>-all</b></dt> 
<dd>Return an array get of the array used to store the counter. This includes the total, the number of samples (N), and any type-specific information. This does not include the histogram array.</dd>
</dl> <dl> 
<dt><b>::counter::exists</b> <i>tag</i></dt> 
<dd>Returns 1 if the counter is defined.</dd> 
<dt><b>::counter::names</b></dt> 
<dd>Returns a list of all counters defined.</dd> 
<dt><b>::counter::histHtmlDisplay</b> <i>tag args</i></dt> 
<dd>Generate HTML to display a histogram for a counter. The <i>args</i> control the format of the display. They are:</dd>
</dl> <dl> 
<dt><b>-title</b> <i>string</i></dt> 
<dd>Label to display above bar chart</dd> 
<dt><b>-unit</b> <i>unit</i></dt> 
<dd>Specify <b>minutes</b>, <b>hours</b>, or <b>days</b> for the time-base histograms. For value-based histograms, the <i>unit</i> is used in the title.</dd> 
<dt><b>-images</b> <i>url</i></dt> 
<dd>URL of /images directory.</dd> 
<dt><b>-gif</b> <i>filename</i></dt> 
<dd>Image for normal histogram bars. The <i>filename</i> is relative to the <b>-images</b> directory.</dd> 
<dt><b>-ongif</b> <i>filename</i></dt> 
<dd>Image for the active histogram bar. The <i>filename</i> is relative to the <b>-images</b> directory.</dd> 
<dt><b>-max</b> <i>N</i></dt> 
<dd>Maximum number of value-based buckets to display.</dd> 
<dt><b>-height</b> <i>N</i></dt> 
<dd>Pixel height of the highest bar.</dd> 
<dt><b>-width</b> <i>N</i></dt> 
<dd>Pixel width of each bar.</dd> 
<dt><b>-skip</b> <i>N</i></dt> 
<dd>Buckets to skip when labeling value-based histograms.</dd> 
<dt><b>-format</b> <i>string</i></dt> 
<dd>Format used to display labels of buckets.</dd> 
<dt><b>-text</b> <i>boolean</i></dt> 
<dd>If 1, a text version of the histogram is dumped, otherwise a graphical one is generated.</dd>
</dl> <dl> 
<dt><b>::counter::reset</b> <i>tag args</i></dt> 
<dd>Resets the counter with the name <i>tag</i> to an initial state. The <i>args</i> determine the new characteristics of the counter. They have the same meaning as described for <b>::counter::init</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>counter</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>counting, histogram, statistics, tallying</p> <h2>CATEGORY</h2>
<p>Data structures</p>
