---
title: "compareECL(1)"
name: "compareecl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compareecl/"
description: "compareECL – Comparator for Eclipse files"
---

<p>compareECL – Comparator for Eclipse files</p> <h2>SYNOPSIS</h2>
<pre><code>convertECL [OPTIONS] ECL_DECK_FILENAME_1 ECL_DECK_FILENAME_2 ABSOLUTE_TOLERANCE RELATIVE_TOLERANCE</code></pre><h2>DESCRIPTION</h2>
<p>compareECL compares ECLIPSE files (restart (.RST), unified restart (.UNRST), initial (.INIT), summary (.SMRY), unified summary (.UNSMRY) or .RFT) and gridsizes (from .EGRID or .GRID file) from two simulations. The program takes four arguments:</p>

<pre>- ECL_DECK_FILENAME_1, path to first reference case, but without extension.
- ECL_DECK_FILENAME_2, path to second reference case, but without extension.
- ABSOLUTE_TOLERANCE, the absolute tolerance to use for coparison
- RELATIVE_TOLERANCE, the relative tolerance (between 0 and 1) to use for comparison</pre> <h2>OPTIONS</h2>
<p>In addition, the program takes these options (which must be given before the arguments):</p>
<p><b>-a</b> Run a full analysis of errors.</p>
<dl> 
<dt><b>-h</b> Print help and exit.</dt> 
 
<dt><b>-d</b> Use report steps only when comparing results from summary files.</dt> 
 
<dt><b>-i</b> Execute integration test (regression test is default).</dt> 

<dd>The integration test compares SGAS, SWAT and PRESSURE in unified restart files, and WOPR, WGPR, WWPR and WBHP (all wells) in summary file.</dd></dl>
<p><b>-k</b> Specify specific keyword to compare (capitalized), for examples <b>-k</b> PRESSURE or <b>-k</b> WOPR:A-1H</p>
<dl> 
<dt><b>-l</b> Only do comparison for the last Report Step. This option is only valid for restart files.</dt> 
 
<dt><b>-n</b> Do not throw on errors.</dt> 
 
<dt><b>-p</b> Print keywords in both cases and exit.</dt> 
 
<dt><b>-r</b> compare a specific report time step number in a restart file.</dt> 
 
<dt><b>-t</b> Specify ECLIPSE filetype to compare, (default behaviour is that all files are compared if found). Different possible arguments are:</dt> 

<dd><b>-t</b> UNRST Compare two unified restart files (.UNRST). This the default value, so it is the same as not passing option <b>-t</b>.</dd> 
 
<dd><b>-t</b> EGRID Compare two EGrid files (.EGRID).</dd> 
 
<dd><b>-t</b> INIT Compare two initial files (.INIT).</dd> 
 
<dd><b>-t</b> RFT Compare two RFT files (.RFT).</dd> 
 
<dd><b>-t</b> SMRY Compare two cases consistent of (unified) summary files.</dd> 
 
<dd><b>-t</b> RSM Compare RSM file against a summary file.</dd></dl>
<p><b>-x</b> Allow extra keywords in case number 2. These additional keywords (not found in case number1) will be ignored in the comparison.</p>
<p><b>-y</b> Allow extra keywords for both cases. The additional keywords will be ignored in the comparison.</p> <h2>Example usage of the program:</h2>
<p>compareECL <b>-k</b> PRESSURE &lt;path to first casefile&gt; &lt;path to second casefile&gt; 1e-3 1e-5</p>
<p>compareECL <b>-t</b> INIT <b>-k</b> PORO &lt;path to first casefile&gt; &lt;path to second casefile&gt; 1e-3 1e-5</p>
<p>compareECL <b>-i</b> &lt;path to first casefile&gt; &lt;path to second casefile&gt; 0.01 1e-6</p>
<p>Exceptions are thrown (and hence program exits) when deviations are larger than the specified tolerances, or when the number of cells does not match <b>--</b> either in the grid file or for a specific keyword. Information about the keyword, keyword occurrence (zero based) and cell coordinate is printed when an exception is thrown. For more information about how the cases are compared, see the documentation of the EclFilesComparator class.</p>
