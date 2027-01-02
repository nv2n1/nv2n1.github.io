---
title: "coregpm.doris(1)"
name: "coregpm-doris"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coregpm-doris/"
description: "coregpm.doris – perform step COREGPM iteratively from prompt."
---

<p>coregpm.doris – perform step COREGPM iteratively from prompt.</p> <h2>DESCRIPTION</h2>
<p>coregpm.doris v1.0, FMR software, Rens Swart (c)2001\n</p>
<dl> 
 
<dd>Fit model through the coregistration vectors estimated by FINE;</dd> 
 
<dd>(ii) Select the vector with largest w-test and ask user whether it</dd> 
 
<dd>should be removed. If so, remove it, and re-run Doris (goto (i)). If not, stop.</dd> 
 
<dd>The advantage of this script is that normally the result file needed to be edited after each iteration to fit the model. Note that the inputfile of Doris should contain cards for the resultfiles, run step coregpm, screen info, etc.</dd> 
 
<dd>SYNOPSIS:</dd> 
 
<dd>coregpm.doris [-V] Doris_inputfile</dd> 
 
<dd>OPTIONS:</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Verbose flag, default redirect stdout to file: &quot;.doris.stdout.20:25&quot;</dd> 
<dt>input</dt> 
<dd>Doris input file for step coregpm, if you use run, it is like Inputfiles/input.resample</dd>
<dd>EXAMPLE:</dd> 
 
<dd>To run Doris without messages to the screen, assuming you have a input file named input.cpm, use the following command:</dd> 
 
<dd>coregpm.doris input.cpm</dd> 
 
<dd>BUGS:</dd> 
 
<dd>- Doris input keywords must be in capitals. - Assume section Start_comp_coregpm is not in result file. - Assume plotcpm is not ran from within Doris (CPM_PLOT OFF). - coregpm.doris output interferes with plotcpm output on screen (if CPM_PLOT ON) (?).</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>- http://www.geo.tudelft.nl/doris/ (online user's manual) - phasefilt.fast - helpdoris - run</dd> 
 
<dd>PROGRAM: coregpm.doris <b>--</b> Perform step COREGPM iteratively from prompt.</dd></dl>
<dl> 
<dt>(i)</dt> 
<dd>Fit model through the coregistration vectors estimated by FINE;</dd>
<dd>(ii) Select the vector with largest w-test and ask user whether it</dd> 
 
<dd>should be removed. If so, remove it, and re-run Doris (goto (i)). If not, stop.</dd> 
 
<dd>The advantage of this script is that normally the result file needed to be edited after each iteration to fit the model. Note that the inputfile of Doris should contain cards for the resultfiles, run step coregpm, screen info, etc.</dd> 
 
<dd>SYNOPSIS:</dd> 
 
<dd>coregpm.doris [-V] Doris_inputfile</dd> 
 
<dd>OPTIONS:</dd></dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Verbose flag, default redirect stdout to file: &quot;.doris.stdout.20:25&quot;</dd> 
<dt>input</dt> 
<dd>Doris input file for step coregpm, if you use run, it is like Inputfiles/input.resample</dd>
<dd>EXAMPLE:</dd> 
 
<dd>To run Doris without messages to the screen, assuming you have a input file named input.cpm, use the following command:</dd> 
 
<dd>coregpm.doris input.cpm</dd> 
 
<dd>BUGS:</dd> 
 
<dd>- Doris input keywords must be in capitals. - Assume section Start_comp_coregpm is not in result file. - Assume plotcpm is not ran from within Doris (CPM_PLOT OFF). - coregpm.doris output interferes with plotcpm output on screen (if CPM_PLOT ON) (?).</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>- http://www.geo.tudelft.nl/doris/ (online user's manual) - phasefilt.fast - helpdoris - run</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>?[3J?[H?[2Jcoregpm.doris</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>?[3J?[H?[2Jcoregpm.doris</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ?[3J?[H?[2Jcoregpm.doris</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
