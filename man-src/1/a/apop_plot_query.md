---
title: "apop_plot_query(1)"
name: "apop_plot_query"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apop_plot_query/"
description: "apop_plot_query – command line utility to take in a query and put out a Gnuplot table file"
---

<p>apop_plot_query – command line utility to take in a query and put out a Gnuplot table file</p> <h2>SYNOPSIS</h2>
<pre><code>apop_plot_query [opts] dbname query</code></pre><h2>DESCRIPTION</h2>
<p>Runs a query, and pipes the output directly to gnuplot. Use <b>-f</b> to dump to stdout or a file.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>database to use (mandatory)</dd> 
<dt><b>-q</b></dt> 
<dd>query to run (mandatory or use <b>-Q</b>)</dd> 
<dt><b>-Q</b></dt> 
<dd>file from which to read the query</dd> 
<dt><b>-n</b></dt> 
<dd>no plot: just run the query and display results to stdout</dd> 
<dt><b>-t</b></dt> 
<dd>plot type (points, bars, ...) (default: &quot;lines&quot;)</dd> 
<dt><b>-H</b></dt> 
<dd>plot histogram with this many bins (e.g., <b>-H100</b>) (to let the system auto-select bin sizes, use <b>-H0</b>)</dd> 
<dt><b>-f</b></dt> 
<dd>file to dump to. If <b>-f-</b> then use stdout (default: pipe to Gnuplot)</dd> 
<dt><b>-h</b></dt> 
<dd>display this help and exit</dd>
</dl>
