---
title: "mkarv(1)"
name: "mkarv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkarv/"
description: "mkarv – Turns ataqv results into a web app"
---

<p>mkarv – Turns ataqv results into a web app</p> <h2>DESCRIPTION</h2>
<p>usage: mkarv [-h] [-c CONCURRENCY] [-d DESCRIPTION] [-f] [-i] [-l]</p>
<dl> 
 
<dd>[-m MAXIMUM_FRAGMENT_LENGTH] [-p PEAK_REFERENCE] [-r REFERENCE] [-t TEMPLATE_DIRECTORY] [-v] [--version] directory [metrics ...]</dd>
</dl>
<p>Given one or more ataqv metrics files in JSON format, creates an instance of the ataqv result visualization tool. The web application is copied into the named directory, and the JSON results are translated for it. The resulting directory can be loaded into a web browser locally by opening the index.html file, or published with a web server like Apache or nginx.</p> <h3>positional arguments:</h3>
<dl> 
<dt>directory</dt> 
<dd>The path to the directory where the web app will be created.</dd> 
<dt>metrics</dt> 
<dd>One or more ataqv metrics files in JSON format. (default: None)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--concurrency</b> CONCURRENCY</dt> 
<dd>The number of concurrent processes to use (default: 1). (default: 1)</dd> 
<dt><b>-d</b>, <b>--description</b> DESCRIPTION</dt> 
<dd>A description for the viewer instance. (default: None)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite the output directory if it exists. (default: False)</dd> 
<dt><b>-i</b>, <b>--indent</b></dt> 
<dd>If indent is given, JSON output will be pretty-printed and indented. (default: False)</dd> 
<dt><b>-l</b>, <b>--less-redundant</b></dt> 
<dd>Produce a viewer with fewer metrics (metrics that are expected to be largely redundant will not be displayed. (default: False)</dd> 
<dt><b>-m</b>, <b>--maximum-fragment-length</b> MAXIMUM_FRAGMENT_LENGTH</dt> 
<dd>The maximum fragment length for which the distance to the reference fragment length count distribution will be measured. (default: 1000)</dd> 
<dt><b>-p</b>, <b>--peak-reference</b> PEAK_REFERENCE</dt> 
<dd>A reference set of peak metrics to plot. The default value is &quot;SRR891268&quot;, the peak metrics of that sample in the ATAC-seq paper, as generated with MACS2 in our pipeline. It can be specified as &quot;calculate&quot;, in which case these metrics will be averaged from the given metrics. It can also be the name of a JSON file, which must contain an object with two keys, &quot;cumulative_fraction_of_hqaa&quot; and &quot;cumulative_fraction_of_territory&quot;, the value of each being an array of fractions of high-quality autosomal alignments (HQAA) or total peak territory, respectively. A tab- or comma-separated value file may also be given, in which each line contains two fractions, of HQAA and peak territory. All of these arrays should represent values at percentiles from 1-100. (default: SRR891268)</dd> 
<dt><b>-r</b>, <b>--reference</b> REFERENCE</dt> 
<dd>How to make the reference fragment length count distribution. The default value is &quot;SRR891268&quot;, the fragment length distribution of that sample in the ATAC-seq paper. It can be specified as &quot;calculate&quot;, in which case a distance will be calculated for each set of metrics from a reference distribution constructed from the rest of the given metrics. It can also be the name of a file containing a reference distribution. This file may be in JSON format, containing an object mapping fragment lengths to counts (e.g. &quot;{0: 0, 1: 10, 2: 17}&quot;, or it may be a tab- or comma-separated value file in which each line contains a fragment length and count. It may (default: SRR891268)</dd> 
<dt><b>-t</b>, <b>--template-directory</b> TEMPLATE_DIRECTORY</dt> 
<dd>The location of the web app directory template. (default: auto)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Talk more. (default: False)</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
