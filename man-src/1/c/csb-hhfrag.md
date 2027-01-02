---
title: "csb-hhfrag(1)"
name: "csb-hhfrag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-hhfrag/"
description: "csb-hhfrag – build a dynamic variable-length fragment library for protein structure"
---

<p>csb-hhfrag – build a dynamic variable-length fragment library for protein structure</p> <h2>DESCRIPTION</h2>
<p>usage: csb-hhfrag [-h] [-H HHSEARCH] <b>-d</b> DATABASE [-m MIN] [-M MAX] [-s STEP]</p>
<dl> 
 
<dd>[-c CPU] [-g GAP_FILLING] [-F FILTERED_FILLING] [-f] [--c-alpha] [-t CONFIDENCE_THRESHOLD] [-v VERBOSITY] [-o OUTPUT] QUERY</dd>
</dl>
<p>HHfrag: build a dynamic variable-length fragment library for protein structure prediction with Rosetta AbInitio.</p> <h3>positional arguments:</h3>
<dl> 
<dt>QUERY</dt> 
<dd>query profile HMM (e.g. created with csb.apps.buildhmm)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-H</b> HHSEARCH, <b>--hhsearch</b> HHSEARCH</dt> 
<dd>path to the HHsearch executable (default=hhsearch)</dd> 
<dt><b>-d</b> DATABASE, <b>--database</b> DATABASE</dt> 
<dd>database directory (containing PDBS25.hhm)</dd> 
<dt><b>-m</b> MIN, <b>--min</b> MIN</dt> 
<dd>minimum query segment length (default=6)</dd> 
<dt><b>-M</b> MAX, <b>--max</b> MAX</dt> 
<dd>maximum query segment length (default=21)</dd> 
<dt><b>-s</b> STEP, <b>--step</b> STEP</dt> 
<dd>query segmentation step (default=3)</dd> 
<dt><b>-c</b> CPU, <b>--cpu</b> CPU</dt> 
<dd>maximum degree of parallelism (default=4)</dd> 
<dt><b>-g</b> GAP_FILLING, <b>--gap-filling</b> GAP_FILLING</dt> 
<dd>path to a fragment file (e.g. CSfrag or Rosetta NNmake), which will be used to complement lowconfidence regions (when specified, a hybrid fragment library be produced)</dd> 
<dt><b>-F</b> FILTERED_FILLING, <b>--filtered-filling</b> FILTERED_FILLING</dt> 
<dd>path to a filtered fragment file (e.g. filtered CSfrag-ments), which will be mixed with the HHfrag-set and then filtered, resulting in a double-filtered library</dd> 
<dt><b>-f</b>, <b>--filtered-map</b></dt> 
<dd>make an additional filtered fragment map of centroids and predict torsion angles (default=False)</dd> 
<dt><b>--c-alpha</b></dt> 
<dd>include also C-alpha vectors in the output (default=False)</dd> 
<dt><b>-t</b> CONFIDENCE_THRESHOLD, <b>--confidence-threshold</b> CONFIDENCE_THRESHOLD</dt> 
<dd>confidence threshold for gap filling (default=0.7)</dd> 
<dt><b>-v</b> VERBOSITY, <b>--verbosity</b> VERBOSITY</dt> 
<dd>verbosity level (default=2)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>output directory (default=.)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
