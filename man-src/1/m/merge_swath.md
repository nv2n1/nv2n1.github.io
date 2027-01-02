---
title: "merge_swath(1)"
name: "merge_swath"
section: "1"
letter: "m"
url: "/docs/linux/man/1-merge_swath/"
description: "merge_swath – merge TOPSAR swath"
---

<p>merge_swath – merge TOPSAR swath</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>USAGE: merge_swath inputlist output [stem] [n1 n2]</p>
<p>inputlist example: <br/> F1/intf/2015036_2015060/S1A_20150609.PRMF1/intf/2015036_2015060/phasefilt.grd <br/> F2/intf/2015036_2015060/S1A_20150609.PRMF2/intf/2015036_2015060/phasefilt.grd <br/> F3/intf/2015036_2015060/S1A_20150609.PRMF3/intf/2015036_2015060/phasefilt.grd</p>
<p>note: use the aligned PRM which contains the shift information</p>
<p>output: output.grd [stem.PRM]</p>
<p>note: please put the files to stem.in in the order of swath numbers.</p>
<dl> 
 
<dd>make sure all images have same num_rng_bin</dd> 
 
<dd>the n1 and n2 will determine where to stitch, they have to be</dd> 
 
<dd>pairs when assigned. In case you have only two, use 0 for n2</dd>
</dl>
