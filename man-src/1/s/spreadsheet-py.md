---
title: "spreadsheet.py(1)"
name: "spreadsheet-py"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spreadsheet-py/"
description: "spreadsheet.py – spreadsheet documentation"
---

<p>spreadsheet.py – spreadsheet documentation</p> <dl> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>LCOV Utilities</dd>
</dl><h2>NAME</h2> <dl> 
<dt><b>spreadsheet.py</b></dt> 
<dd>Convert LCOV profile data to Excel spreadsheet for performance analysis and comparison</dd>
</dl><h2>SYNOPSIS</h2>
<pre><code>spreadsheet.py [-o output.xlsx] [options] data.json [data2.json ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>spreadsheet.py</b> is a utility script that converts JSON profile data from <b>genhtml</b>, <b>geninfo</b>, and <b>lcov</b> into an Excel spreadsheet for easier analysis. The script processes performance timing data and presents it in a tabular format with statistical analysis and conditional formatting.</p>
<p>The spreadsheet includes:</p> <ul> <li><b>Summary sheets</b> for comparing multiple runs</li> <li><b>Per-file timing data</b> for detailed analysis</li> <li><b>Statistical summaries</b> (total, average, standard deviation)</li> <li><b>Conditional formatting</b> to highlight outliers</li>
</ul><h2>COLOR CODING</h2>
<p>The spreadsheet uses conditional formatting to highlight timing anomalies:</p> <ul> <li><b>Yellow</b>: Values between 1.5 and 2.0 standard deviations larger than average (and more than 15% above average)</li> <li><b>Red</b>: Values more than 2.0 standard deviations larger than average (and more than 15% above average)</li> <li><b>Green</b>: Values more than 2.0 standard deviations smaller than average (significantly better performance)</li>
</ul><h2>SUPPORTED TOOLS</h2>
<p>The script processes profile data from:</p> <ul> <li><b>geninfo</b>: Chunk timing, file processing, filter operations</li> <li><b>genhtml</b>: Source parsing, HTML generation, annotation, categorization</li> <li><b>lcov</b>: Tracefile merging, parsing, segment processing</li>
</ul><h2>OPTIONS</h2> <dl> 
<dt><b><b>-o</b> <i>file</i>, <b>--out</b> <i>file</i></b></dt> 
<dd>Save Excel output to specified file. Default: <b>stats.xlsx</b>.</dd> 
<dt><b><b>--threshold</b> <i>percent</i></b></dt> 
<dd>Minimum percentage difference from average to trigger colorization. Differences smaller than this threshold are not highlighted. Default: 15.0%.</dd> 
<dt><b><b>--low</b> <i>multiplier</i></b></dt> 
<dd>Standard deviation multiplier for yellow highlighting. Values between <b>--low</b> and <b>--high</b> standard deviations above average are colored yellow. Default: 1.5.</dd> 
<dt><b><b>--high</b> <i>multiplier</i></b></dt> 
<dd>Standard deviation multiplier for red highlighting. Values more than <b>--high</b> standard deviations above average are colored red. Default: 2.0.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Increase verbosity of the report. Includes additional timing data such as read and translate operations.</dd> 
<dt><b><b>--show-filter</b></b></dt> 
<dd>Include filter operation timing data in the spreadsheet. Filter data shows time spent in filter chunk processing, queue operations, and merging.</dd> 
<dt><b><i>files</i></b></dt> 
<dd>One or more JSON profile data files to process. Files should be generated using the <b>--profile</b> option of <b>geninfo</b>, <b>genhtml</b>, or <b>lcov</b>.</dd>
</dl><h2>EXAMPLES</h2>
<p>Basic usage with a single profile file:</p> 
<pre>$ spreadsheet.py -o report.xlsx geninfo_profile.json
</pre>
<p>Compare multiple profile runs:</p> 
<pre>$ spreadsheet.py -o comparison.xlsx run1.json run2.json run3.json
</pre>
<p>Include filter timing data with verbose output:</p> 
<pre>$ spreadsheet.py --show-filter -v -o detailed.xlsx profile.json
</pre>
<p>Adjust sensitivity for outlier detection:</p> 
<pre>$ spreadsheet.py --threshold 10 --low 1.0 --high 1.5 -o sensitive.xlsx data.json
</pre>
<h2>GENERATING PROFILE DATA</h2>
<p>To generate profile data for analysis, use the <b>--profile</b> option:</p> 
<pre>$ geninfo --profile geninfo_profile.json -o coverage.info ./build
$ genhtml --profile genhtml_profile.json -o html coverage.info
$ lcov --profile lcov_profile.json -a a.info -a b.info -o merged.info
</pre>
<h2>AUTHOR</h2>
<p>Henry Cox &lt;&lt;henry.cox@mediatek.com&gt;&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b></p> <dl> 
<dt>•</dt> 
<dd>xlsxwriter documentation: &lt;https://xlsxwriter.readthedocs.io&gt;</dd>
</dl><h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
