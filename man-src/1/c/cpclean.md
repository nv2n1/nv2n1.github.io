---

title: "cpclean(1)"
name: "cpclean"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpclean/"
description: "cpclean – Remove wrong control points by statistical methods"
---

<p>cpclean – Remove wrong control points by statistical methods</p> <h2>SYNOPSIS</h2>
<pre><code>cpclean [options] input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>cpclean</b> uses statistical methods to remove wrong control points.</p>
<p>Step 1 optimises all images pairs, calculates for each pair mean and standard deviation and removes all control points with error bigger than mean+n*sigma.</p>
<p>Step 2 optimises the whole panorama, calculates mean and standard deviation for all control points and removes all control points with error bigger than mean+n*sigma.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output|-o</b> output.pto</dt> 
<dd>Output Hugin PTO file. Default: '&lt;filename&gt;_clean.pto'.</dd> 
<dt><b>--max-distance|-n</b> num</dt> 
<dd>distance factor for checking (default: 2) (cps with an error &gt; mean + this factor*sigma will be removed)</dd> 
<dt><b>--pairwise-checking|-p</b></dt> 
<dd>do only image pair cp checking (skip step 2)</dd> 
<dt><b>--whole-pano-checking|-w</b></dt> 
<dd>do only whole panorama checking (skip step 1)</dd> 
<dt><b>--dont-optimize|-s</b></dt> 
<dd>skip optimisation step when checking the whole panorama</dd> 
<dt><b>--check-line-cp|-l</b></dt> 
<dd>also include line control points for calculation and filtering in step 2</dd> 
<dt><b>--verbose|-v</b></dt> 
<dd>verbose output during optimisation</dd> 
<dt><b>--help|-h</b></dt> 
<dd>shows help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
