---
title: "r.coin(1)"
name: "r-coin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-coin/"
description: "r.coin – Tabulates the mutual occurrence (coincidence) of categories for two raster map layers."
---

<p><i></i><b>r.coin</b> - Tabulates the mutual occurrence (coincidence) of categories for two raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, statistics</p> <h2>SYNOPSIS</h2>
<p>r.coin r.coin --help r.coin [-w] first=name second=name units=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-w</b></dt> 
<dd>Wide report, 132 columns (default: 80)</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>first</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of first input raster map</dd> 
<dt><b>second</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of second input raster map</dd> 
<dt><b>units</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Unit of measure <br/> c(ells), p(ercent), x(percent of category [column]), y(percent of category [row]), a(cres), h(ectares), k(square kilometers), m(square miles) <br/> Options: <i>c, p, x, y, a, h, k, m</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.coin</i> tabulates the mutual occurrence of two raster map layers’ categories with respect to one another. This analysis program respects the current geographic region and mask settings.</p>
<p><i>r.coin</i> tabulates the coincidence of category values among the two map layers and prepares the basic table from which the report is to be created. This tabulation is followed by an indication of how long the coincidence table will be. If the table is extremely long, the user may decide that viewing it is not so important after all, and may cancel the request at this point. Assuming the user continues, <i>r.coin</i> then allows the user to choose one of eight units of measure in which the report results can be given. These units are:</p> <ul> <li>c: cells</li> <li>p: percent cover of region</li> <li>x: percent of &lt;map name&gt; category (column)</li> <li>y: percent of &lt;map name&gt; category (row)</li> <li>a: acres</li> <li>h: hectares</li> <li>k: square kilometers</li> <li>m: square miles</li>
</ul> <p>Note that three of these options give results as percentage values: &quot;p&quot; is based on the grand total number of cells; &quot;x&quot; is based on only column totals; and &quot;y&quot; is based on only row totals. Only one unit of measure can be selected per report output. Type in just one of the letters designating a unit of measure followed by a &lt;RETURN&gt;. The report will be printed to the screen for review. After reviewing the report on the screen, the user is given several options. The report may be saved to a file and/or sent to a printer. If printed, it may be printed with either 80 or 132 columns. Finally, the user is given the option to rerun the coincidence tabulation using a different unit of measurement.</p> <h2>NOTES</h2>
<p>It is <b>not</b> a good idea to run <i>r.coin</i> on a map layer which has a monstrous number of categories (e.g., unreclassed elevation). Because <i>r.coin</i> reports information for each and every category, it is better to reclassify those categories (using <i>r.reclass</i>) into a more manageable number prior to running <i>r.coin</i> on the reclassed raster map layer.</p> <h2>EXAMPLE</h2>
<p>Below is a sample of tabular output produced by <i>r.coin</i>. Here, map output is stated in units of square miles. The report tabulates the coincidence of the Spearfish sample database’s <i>owner</i> and <i>road</i> raster map layers’ categories. The <i>owner</i> categories in this case refer to whether the land is in private hands (category 1) or is owned by the U.S. Forest Service (category 2). The <i>roads</i> map layer categories refer to various types of roads (with the exception of category value &quot;0&quot;, which indicates &quot;no data&quot;; i.e., map locations at which no roads exist). <i>r.coin</i> does not report category labels. The user should run <i>r.report</i> or <i>r.category</i> to obtain this information.</p>
<p>The body of the report is arranged in panels. The map layer with the most categories is arranged along the vertical axis of the table; the other, along the horizontal axis. Each panel has a maximum of 5 categories (9 if printed) across the top. In addition, the last two columns reflect a cross total of each column for each row. All of the categories of the map layer arranged along the vertical axis are included in each panel. There is a total at the bottom of each column representing the sum of all the rows in that column. A second total represents the sum of all the non-zero category rows. A cross total (Table Row Total) of all columns for each row appears in a separate panel.</p>
<p>Note how the following information may be obtained from the sample report.</p>
<p>In the Spearfish data base, in area not owned by the Forest Service, there are 50.63 square miles of land not used for roads. Roads make up 9.27 square miles of land in this area.</p>
<p>Of the total 102.70 square miles in Spearfish, 42.80 square miles is owned by the Forest Service. <br/> In total, there are 14.58 square miles of roads.</p>
<p>There are more category 2 roads outside Forest Service land (2.92 mi. sq.) than there are inside Forest land boundaries (0.72 mi. sq.).</p>
<p>Following is a sample report. <br/>
</p>
<pre>+------------------------------------------------------------+
|                    COINCIDENCE TABULATION REPORT           |
|------------------------------------------------------------|
|Location: spearfish    Mapset: PERMANENT   Date: Wed Jun 1  |
|                                                            |
| Layer 1: owner          -- Ownership                       |
| Layer 2: roads          -- Roads                           |
| Mask:    none                                              |
|                                                            |
| Units:   square miles                                      |
|------------------------------------------------------------|
| Window:                North: 4928000.00                   |
|          West: 590000.00               East: 609000.00     |
|                        South: 4914000.00                   |
+------------------------------------------------------------+
Panel #1 of 1
+--------------------------------------------------------+
|        | owner                 |    Panel Row Total    |
|   cat# |         1 |         2 |   w cat 0 | w/o cat 0 |
|--------------------------------------------------------|
|r     0 |     50.63 |     37.49 |     88.12 |     88.12 |
|o     1 |      1.53 |      0.68 |      2.21 |      2.21 |
|a     2 |      2.92 |      0.72 |      3.64 |      3.64 |
|d     3 |      3.97 |      2.57 |      6.54 |      6.54 |
|s     4 |      0.65 |      1.36 |      2.00 |      2.00 |
|      5 |      0.19 |      0.00 |      0.19 |      0.19 |
|--------------------------------------------------------|
|Total   |           |           |           |           |
|with 0  |     59.90 |     42.80 |    102.70 |    102.70 |
|--------------------------------------------------------|
|w/o 0   |      9.27 |      5.32 |     14.58 |     14.58 |
+--------------------------------------------------------+
+--------------------------------+
|        |    Table Row Total    |
|   cat# |   w cat 0 | w/o cat 0 |
|--------------------------------|
|r     0 |     88.12 |     88.12 |
|o     1 |      2.21 |      2.21 |
|a     2 |      3.64 |      3.64 |
|d     3 |      6.54 |      6.54 |
|s     4 |      2.00 |      2.00 |
|      5 |      0.19 |      0.19 |
|--------------------------------|
|Total   |           |           |
|with 0  |    102.70 |    102.70 |
|--------------------------------|
|w/o 0   |     14.58 |     14.58 |
+--------------------------------+
</pre>
<p><i>r.coin</i> calculates the coincidence of two raster map layers. Although <i>r.coin</i> allows the user to rerun the report using different units, it is not possible to simply rerun the report with different map layers. In order to choose new map layers, it is necessary to rerun <i>r.coin.</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.category,</i> <i>r.describe,</i> <i>r.reclass,</i> <i>r.report,</i> <i>r.stats</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael O’Shea, <br/> Michael Shapiro, <br/> U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.coin source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
