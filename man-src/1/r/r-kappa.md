---
title: "r.kappa(1)"
name: "r-kappa"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-kappa/"
description: "r.kappa – Calculates error matrix and kappa parameter for accuracy assessment of classification result."
---

<p><i></i><b>r.kappa</b> - Calculates error matrix and kappa parameter for accuracy assessment of classification result.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, classification</p> <h2>SYNOPSIS</h2>
<p>r.kappa r.kappa --help r.kappa [-whm] classification=name reference=name [output=name] [title=string] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-w</b></dt> 
<dd>Wide report <br/> 132 columns (default: 80)</dd> 
<dt><b>-h</b></dt> 
<dd>No header in the report</dd> 
<dt><b>-m</b></dt> 
<dd>Print Matrix only</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>classification</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map containing classification result</dd> 
<dt><b>reference</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map containing reference classes</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file containing error matrix and kappa <br/> If not given write to standard output</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for error matrix and kappa <br/> Default: <i>ACCURACY ASSESSMENT</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.kappa</i> tabulates the error matrix of classification result by crossing classified map layer with respect to reference map layer. Both overall <i>kappa</i> (accompanied by its <i>variance</i>) and conditional <i>kappa</i> values are calculated. This analysis program respects the current geographic region and mask settings.</p>
<p><i>r.kappa</i> calculates the error matrix of the two map layers and prepares the table from which the report is to be created. <i>kappa</i> values for overall and each classes are computed along with their variances. Also percent of commission and omission error, total correct classified result by pixel counts, total area in pixel counts and percentage of overall correctly classified pixels are tabulated.</p>
<p>The report will be written to an output file which is in plain text format and named by user at prompt of running the program. To obtain machine readable version, specify a <i>json</i> output format.</p>
<p>The body of the report is arranged in panels. The classified result map layer categories is arranged along the vertical axis of the table, while the reference map layer categories along the horizontal axis. Each panel has a maximum of 5 categories (9 if wide format) across the top. In addition, the last column of the last panel reflects a cross total of each column for each row. All of the categories of the map layer arranged along the vertical axis, i.e., the reference map layer, are included in each panel. There is a total at the bottom of each column representing the sum of all the rows in that column.</p> <h2>OUTPUT VARIABLES</h2>
<p>All output variables (except kappa variance) have been validated to produce correct values in accordance to formulas given by Rossiter, D.G., 2004. &quot;Technical Note: Statistical methods for accuracy assessment of classified thematic maps&quot;.</p>
<dl> 
<dt>Observations</dt> 
<dd>Overall count of observed cells (sum of both correct and incorrect ones).</dd> 
<dt>Correct</dt> 
<dd>Overall count of correct cells (cells with equal value in reference and classification maps).</dd> 
<dt>Overall accuracy</dt> 
<dd>Number of correct cells divided by overall cell count (expressed in percent).</dd> 
<dt>User’s accuracy</dt> 
<dd>Share of correctly classified cells out of all cells classified as belonging to specified class (expressed in percent). Inverse of commission error.</dd> 
<dt>Commission</dt> 
<dd>Commission error = 100 - user’s accuracy.</dd> 
<dt>Producer’s accuracy</dt> 
<dd>Share of correctly classified cells out of all cells known to belong to specified class (expressed in percent). Inverse of omission error.</dd> 
<dt>Omission</dt> 
<dd>Omission error = 100 - producer’s accuracy.</dd> 
<dt>Kappa</dt> 
<dd>Choen’s kappa index value.</dd> 
<dt>Kappa variance</dt> 
<dd>Variance of kappa index. Correctness needs to be validated.</dd> 
<dt>Conditional kappa</dt> 
<dd>Conditional user’s kappa for specified class.</dd> 
<dt>MCC</dt> 
<dd>Matthews (Mattheus) Correlation Coefficient is implemented according to Grandini, M., Bagli, E., Visani, G. 2020. &quot;Metrics for multi-class classification: An overview.&quot;</dd>
</dl> <h2>NOTES</h2>
<p>It is recommended to reclassify categories of classified result map layer into a more manageable number before running <i>r.kappa</i> on the classified raster map layer. Because <i>r.kappa</i> calculates and then reports information for each and every category.</p>
<p><i>NA</i>’s in output mean it was not possible to calculate the value (e.g. calculation would involve division by zero). In JSON output <i>NA</i>’s are represented with value <i>null</i>. If there is no overlap between both maps, a warning is printed and output values are set to 0 or <i>null</i> respectively.</p>
<p>The <b>Estimated kappa value</b> in <i>r.kappa</i> is the value only for one class, i.e. the observed agreement between the classifications for those observations that have been classified by classifier 1 into the class i. In other words, here the choice of reference is important.</p>
<p>It is calculated as:</p>
<p>kpp[i] = (pii[i] - pi[i] * pj[i]) / (pi[i] - pi[i] * pj[i]);</p>
<p>where=</p> <ul> <li>pii[i] is the probability of agreement (i.e. number of pixels for which there is agreement divided by total number of assessed pixels)</li> <li>Pi[i] is the probability of classification i having classified the point as i</li> <li>Pj[i] is the probability of classification j having classified the point as i.</li>
</ul> <p>Some of reported values (overall accuracy, Choen’s kappa, MCC) can be misleading if cell count among classes is not balanced. See e.g. Powers, D.M.W., 2012. &quot;The Problem with Kappa&quot;; Zhu, Q., 2020. &quot;On the performance of Matthews correlation coefficient (MCC) for imbalanced dataset&quot;.</p> <h2>EXAMPLE</h2>
<p>Example for North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=landclass96 -p
r.kappa -w classification=landuse96_28m reference=landclass96
# export Kappa matrix as CSV file &quot;kappa.csv&quot;
r.kappa classification=landuse96_28m reference=landclass96 output=kappa.csv -m -h
</pre>
<p>Verification of classified LANDSAT scene against training areas: <br/>
</p>
<pre>r.kappa -w classification=lsat7_2002_classes reference=training
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.category,</i> <i>r.mask,</i> <i>r.reclass,</i> <i>r.report,</i> <i>r.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Tao Wen, University of Illinois at Urbana-Champaign, Illinois <br/> Maris Nartiss, University of Latvia (JSON output, MCC)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.kappa source code (history)</p>
<p>Latest change: Wednesday Feb 04 22:04:13 2026 in commit: 0aa5df790136477dd3209409135afabda18a67a7</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
