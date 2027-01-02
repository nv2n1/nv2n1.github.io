---
title: "mkbinhmm(1)"
name: "mkbinhmm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkbinhmm/"
description: "mkbinhmm – convert HMM definition file in HTK ascii format to Julius binary format"
---

<p><br/> mkbinhmm</p> <h2>NAME</h2><p> mkbinhmm <br/> - convert HMM definition file in HTK ascii format to Julius binary format</p> <h2>SYNOPSIS</h2>
<pre><code>mkbinhmm [-htkconf HTKConfigFile] {hmmdefs_file} {binhmm_file}</code></pre><h2>DESCRIPTION</h2>
<p><b>mkbinhmm</b> convert an HMM definition file in HTK ascii format into a binary HMM file for Julius. It will greatly speed up the launch process.</p>
<p>You can also embed acoustic analysis condition parameters needed for recognition into the output file. To embed the parameters, specify the HTK Config file you have used to extract acoustic features for training the HMM by the optione &quot;<b>-htkconf</b>&quot;.</p>
<p>The embedded parameters in a binary HMM format will be loaded into Julius automatically, so you do not need to specify the acoustic feature options at run time. It will be convenient when you deliver an acoustic model.</p>
<p>You can also specify binary file as the input. This can be used to update the old binary format into new one, or to embed the config parameters into the already existing binary files. If the input binhmm already has acoustic analysis parameters embedded, they will be overridden by the specified values.</p>
<p><b>mkbinhmm</b> can read gzipped file as input.</p> <h2>OPTIONS</h2>
<p><b> -htkconf </b> <i>HTKConfigFile</i></p>
<p>HTK Config file you used at training time. If specified, the values are embedded to the output file.</p>
<p><i>hmmdefs_file</i></p>
<p>The source HMm definitino file in HTK ascii format or Julius binary format.</p>
<p><i>hmmdefs_file</i></p>
<p>Output file.</p> <h2>EXAMPLES</h2>
<p>Convert HTK ascii format HMM definition file into Julius binary file:</p>
<p>Furthermore, embed acoustic feature parameters as specified by Config file</p>
<p>Embed the acoustic parameters into an existing binary file</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> mkbingram </b>( 1 ) , <b> mkbinhmmlist </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
