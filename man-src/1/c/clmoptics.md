---
title: "clmoptics(1)"
name: "clmoptics"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmoptics/"
description: "clm_optics – implementation of the OPTICS reachability ordering"
---

<p>clm_optics – implementation of the OPTICS reachability ordering</p>
<p>clmoptics is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>optics</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<p>clm optics -imx &lt;fname&gt; [options]</p><p>clm optics -imx fname (input graph file name) -max-eps &lt;num&gt; (maximum distance considered) -min-eps &lt;num&gt; (minimum similarity considered) -min-pts &lt;int&gt; (minimum eps-neighbourhood size) [-icl fname (input clustering name)] [-o fname (output name)] [-ps fname (PostScript output name)] [-psx fname (scaling factor x axis)] [-psy fname (scaling factor y axis)] [-ps-rows &lt;num&gt; (split reachability plot into &lt;num&gt; rows)] [--ps-labels (show identifiers in PS output)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p>This programs computes the reachability ordering according to the <b>OPTICS</b> clustering method. It can additionally output a PostScript plot of the reachability landscape. This plot can be annotated with a user-supplied clustering. The program does not implement the clustering method that is associated with <b>OPTICS</b>. It is part of <b>mcl-edge</b> primarily as a visualisation aid.</p> <h2>OPTIONS</h2><p> <br/> <b>-imx</b> fname (<i>input file</i>) <br/> The input file, encoding a graph in native format. <br/>
</p>
<p> <br/> <b>-max-eps</b> &lt;num&gt; (<i>maximum distance considered</i>) <br/> <br/> <br/> <b>-min-eps</b> &lt;num&gt; (<i>minimum similarity considered</i>) <br/> <br/> <br/> <b>-min-pts</b> &lt;int&gt; (<i>minimum eps-neighbourhood size</i>) <br/> <br/> <br/> These encode the <b>OPTICS</b> parameters. Use <b>-max-eps</b> if the edge weights encode a distance (for example the Euclidean distance between points), use <b>-min-eps</b> if the edge weights encode a similarity. <br/>
</p>
<p> <br/> <b>-o</b> fname (<i>output file name</i>) <br/> <br/> <br/> <b>-ps</b> fname (<i>PostScript file name</i>) <br/> <br/> <br/> <b>-icl</b> fname (<i>input clustering name</i>) <br/> <br/> <br/> The <b>-o</b> <i>fname</i> option controls the name of the file in which the reachability values are written. By default these values are written to STDOUT.</p>
<p>If <b>-ps</b> <i>fname</i> is supplied the program will additionally output a visualisation of the reachability landscape plot in a PostScript file.</p>
<p>It is possible, in addition to <b>-ps</b>, to specify a clustering with <b>-icl</b> <i>fname</i>. Each vertical bar in the landscape plot will be coloured according to cluster membership, that is, nodes in the same cluster will have the same colour. This can be a useful way to visualise separation properties of clusterings. <br/>
</p>
<p> <br/> <b>-psx</b> fname (<i>scaling factor x axis</i>) <br/> <br/> <br/> <b>-psy</b> fname (<i>scaling factor y axis</i>) <br/> <br/> <br/> <b>--ps-labels</b> (<i>show identifiers in PS output</i>) <br/> <br/> <br/> <b>-ps-rows</b> &lt;num&gt; (<i>split reachability plot into &lt;num&gt; rows</i>) <br/> <br/> <br/> By default the PostScript output will be scaled to fit onto an A3 page. The scaling options <b>-psx</b> and <b>-psy</b> can be used as additional scaling factors. By default these are set 1.0<b>.</b></p>
<p>The <b>--ps-labels</b> can be used to annotate each vertical bar in the landscape plot with the <b>mcl-edge</b> identifier of the corresponding node.</p>
<p>The <b>-ps-rows</b> option sets the number of rows. This is the primary option affect the width of a bar. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
