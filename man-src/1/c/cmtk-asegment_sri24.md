---
title: "cmtk-asegment_sri24(1)"
name: "cmtk-asegment_sri24"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-asegment_sri24/"
description: "asegment_sri24 – Segmentation using SRI24 atlas"
---

<p>asegment_sri24 – Segmentation using SRI24 atlas</p> <h2>SYNOPSIS</h2>
<pre><code>asegment_sri24 TargetImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>Register a target image to a selected channel of the SRI24 human brain atlas, then reformat one of the atlas label maps to the target image. Note: it is assume that the target image is skull-stripped, i.e., contains only the brain.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--xml</b></dt> 
<dd>Write command line syntax specification in XML markup (for Slicer integration).</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Main Options</h3>
<dl> 
<dt><b>--fast</b>, <b>-f</b></dt> 
<dd>Fast mode.</dd> 
<dt><b>--registration-channel</b></dt> 
<dd>The SRI24 channel used for registration to the target image. Supported values: &quot;spgr&quot;, &quot;early-fse&quot;, &quot;late-fse&quot;, &quot;fa&quot;, where the default is &quot;spgr&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--spgr</b></dt> 
<dd>SPGR (T1-weighted) structural channel <b>[This is the default]</b></dd> 
<dt><b>--early-fse</b></dt> 
<dd>Early-echo (PD-weighted) fast spin echo channel</dd> 
<dt><b>--late-fse</b></dt> 
<dd>Late-echo (T2-weighted) fast spin echo channel</dd> 
<dt><b>--fa</b></dt> 
<dd>Fractional anisotropy channel, derived from diffusion tensor images</dd>
</dl> <dl> 
<dt><b>--label-map</b></dt> 
<dd>The SRI24 label map that is reformatted to the target image. Supported values: &quot;tzo116plus&quot;, &quot;lpba40&quot;, &quot;tissue&quot;, where the default is &quot;tzo116plus&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--tzo116plus</b></dt> 
<dd>Extended cortical parcellation template based on Tzourio-Mazoyer AAL 116 region template. <b>[This is the default]</b></dd> 
<dt><b>--lpba40</b></dt> 
<dd>Template based on the 40 subject LONI Probabilistic Brain Atlas segmentation.</dd> 
<dt><b>--tissue</b></dt> 
<dd>SRI24 maximum likelihood three compartment (GM, WM, CSF) tissue segmentation map.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
