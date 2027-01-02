---
title: "make_slc_csk2(1)"
name: "make_slc_csk2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_slc_csk2/"
description: "make_slc_csk2 – converts CSK data to GMTSAR-readable input file format"
---

<p>make_slc_csk2 – converts CSK data to GMTSAR-readable input file format</p> <h2>SYNOPSIS</h2>
<pre><code>make_slc_csk name_of_input_file name_output [SLC_factor]</code></pre><h2>DESCRIPTION</h2>
<p>Example: make_slc_csk CSKS2_SCS_B_HI_09_HH_RA_SF_20090412050638_20090412050645.h5 CSK_20090412</p>
<p>Output: CSK_20090412.SLC CSK_20090412.PRM CSK_20090412.LED</p>
<p>Default SLC_factor is 1.0.</p>
