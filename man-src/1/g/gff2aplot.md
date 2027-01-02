---
title: "gff2aplot(1)"
name: "gff2aplot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gff2aplot/"
description: "gff2aplot – Converting GFF files for pairwise alignments to PostScript."
---

<p>gff2aplot – Converting GFF files for pairwise alignments to PostScript.</p> <h2>SYNOPSIS</h2>
<pre><code>gff2aplot [options] &lt;GFF_files|STDIN&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gff2aplot</b> command.</p>
<p><b>gff2aplot</b> is a program that draws color-filled alignment plots from GFF files for that alignment and two sequences annotations.</p> <h2>OPTIONS</h2>
<p>A double dash on itself &quot;--&quot; signals end of the options and start of file names (if present). You can use a single dash &quot;-&quot; as STDIN placeholder. Available options and a short description are listed here:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows current version and exits.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode, a full report is sent to standard error (default is set to showing only WARNINGS).</dd> 
<dt><b>-V, --logs-filename &lt;filename&gt;</b></dt> 
<dd>Report is written to a log file.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode, do not show any message/warning to standard error (reporting only ERRORS).</dd> 
<dt><b>-p, --page-size &lt;format_name&gt;</b></dt> 
<dd>Setting a page size among pre-defined ones see below for a list of available page formats).</dd> 
<dt><b>--margin-left &lt;length&gt;</b></dt> 
 
<dt><b>--margin-right &lt;length&gt;</b></dt> 
 
<dt><b>--margin-top &lt;length&gt;</b></dt> 
 
<dt><b>--margin-bottom &lt;length&gt;</b></dt> 
<dd>Setting each page margin to &lt;length&gt;. If no units are provided, points are assumed, you can use points, milimeters, centimeters or inches (pt, mm, cm or in, respectively).</dd> 
<dt><b>-B, --background-color &lt;color&gt;</b></dt> 
<dd>Background color.</dd> 
<dt><b>-F, --foreground-color &lt;color&gt;</b></dt> 
<dd>Foreground color.</dd> 
<dt><b>-T, --title &lt;string&gt;</b></dt> 
<dd>Definning plot title.</dd> 
<dt><b>-t, --subtitle &lt;string&gt;</b></dt> 
<dd>Definning plot subtitle.</dd> 
<dt><b>-X, --x-label &lt;string&gt;</b></dt> 
<dd>Defining X-axis label.</dd> 
<dt><b>-Y, --y-label &lt;Y-Label&gt;</b></dt> 
<dd>Defining Y-axis label.</dd> 
<dt><b>-L, --percent-box-label &lt;string&gt;</b></dt> 
<dd>Defining percent-box label.</dd> 
<dt><b>-l, --extra-box-label &lt;XBox-Label&gt;</b></dt> 
<dd>Definning Extra-Box Label.</dd> 
<dt><b>-x, --x-sequence-coords &lt;pos..pos&gt;</b></dt> 
 
<dt><b>-S, --start-x-sequence &lt;pos&gt;</b></dt> 
<dd>Sets X-sequence first nucleotide.</dd> 
<dt><b>-E, --end-x-sequence &lt;pos&gt;</b></dt> 
<dd>Sets X-sequence last nucleotide.</dd> 
<dt><b>-y, ---y-sequence-coords &lt;pos..pos&gt;</b></dt> 
 
<dt><b>-s, --start-y-sequence &lt;pos&gt;</b></dt> 
<dd>Sets Y-sequence first nucleotide.</dd> 
<dt><b>-e, --end-y-sequence &lt;pos&gt;</b></dt> 
<dd>Sets Y-sequence last nucleotide.</dd> 
<dt><b>--x-sequence-zoom &lt;pos..pos&gt;</b></dt> 
 
<dt><b>--y-sequence-zoom &lt;pos..pos&gt;</b></dt> 
 
<dt><b>-Z, --zoom [ [-S &lt;pos&gt;] [-E &lt;pos&gt;] [-s &lt;pos&gt;] [-e &lt;pos&gt;] ]</b></dt> 
<dd>This option zooms an area you have selected with -S,-E,-s,-e (all 4 are optional).</dd> 
<dt><b>-z, --zoom-area [ [-S &lt;pos&gt;] [-E &lt;pos&gt;] [-s &lt;pos&gt;] [-e &lt;pos&gt;] ]</b></dt> 
<dd>This option marks a zoom area on your plot, but does not make a zoom.</dd> 
<dt><b>-A, --alignment-name &lt;SeqXName:SeqYName&gt;</b></dt> 
<dd>Defining which alignment is going to be plotted if you have more than one alignment in your gff input.</dd> 
<dt><b>-N, --x-sequence-name &lt;SeqXName&gt;</b></dt> 
<dd>Defining which sequence is going to be plotted at X-axis.</dd> 
<dt><b>-n, --y-sequence-name &lt;SeqYName&gt;</b></dt> 
<dd>Defining which sequence is going to be plotted at Y-axis.</dd> 
<dt><b>-r, --aplot-xy-noteq</b></dt> 
<dd>By default X and Y axes have same length, this option disables such behaviour, so X and Y sequence will have axes-lengths proportional to their nucleotide lengths.</dd> 
<dt><b>-R, --xy-axes-scale &lt;X/Y ratio&gt;</b></dt> 
<dd>This option allows one to set a different scale between X and Y axes lengths (by default is '1'). Below 1 values make Y larger than X, and larger than 1 result in getting X larger than Y. # Must be explained better.</dd> 
<dt><b>-W, --aln-scale-width</b></dt> 
<dd>Scaling score on width for Aplot lines.</dd> 
<dt><b>-w, --aln-scale-color</b></dt> 
<dd>Scaling score on color for Aplot lines.</dd> 
<dt><b>-K, --show-ribbons &lt;ribbon_type&gt;</b></dt> 
<dd>Force Ribbons for all features on axes to be: (N)one, (L)ines, (R)ibbons, (B)oth.</dd> 
<dt><b>-G, --show-grid</b></dt> 
<dd>Switches 'on' grid (default is 'off').</dd> 
<dt><b>-g, --hide-grid</b></dt> 
<dd>Switches 'off' grid (if switched on from customization files).</dd> 
<dt><b>-I, --show-percent-box</b></dt> 
<dd>Switches 'on' Percent box (default is 'off').</dd> 
<dt><b>-i, --hide-percent-box</b></dt> 
<dd>Switches 'off' Percent box (if set to 'on' on custom files).</dd> 
<dt><b>-O, --show-extra-box</b></dt> 
<dd>Switches 'on' Extra box (default is 'off').</dd> 
<dt><b>-o, --hide-extra-box</b></dt> 
<dd>Switches 'off' Extra box (if set to 'on' on custom files).</dd> 
<dt><b>-D, --aplot-box-color &lt;color&gt;</b></dt> 
<dd>Aplot main box background color.</dd> 
<dt><b>-d, --percent-box-color &lt;color&gt;</b></dt> 
<dd>Percent box background color.</dd> 
<dt><b>-b, --extra-box-color &lt;color&gt;</b></dt> 
<dd>Extra box background color.</dd> 
<dt><b>--nopswarnings</b></dt> 
<dd>Switch off warnings that may appear on the final PostScript figure when X sequence, Y sequence and/or alignment input data is missing.</dd> 
<dt><b>-a, --hide-credits</b></dt> 
<dd>Switch off gff2aplot credits line on plot.</dd> 
<dt><b>--debug</b></dt> 
<dd>Reporting variable contents when testing the program. Requires that log report file option was also activated.</dd> 
<dt><b>--layout-var '&lt;variable=value&gt;'</b></dt> 
 
<dt><b>--sequence-var '&lt;sequence::variable=value&gt;'</b></dt> 
 
<dt><b>--source-var '&lt;source::variable=value&gt;'</b></dt> 
 
<dt><b>--strand-var '&lt;strand::variable=value&gt;'</b></dt> 
 
<dt><b>--group-var '&lt;group::variable=value&gt;'</b></dt> 
 
<dt><b>--feature-var '&lt;feature::variable=value&gt;'</b></dt> 
<dd>Loading a feature/group/strand/source/sequence/layout customization variable from command-line. You can set several variables by repeating any of these options, i.e.: <br/> ... --feature-var 'cds::feature_shape=box' <br/> --feature-var 'cds::feature_color=blue' ...</dd> 
<dt><b>-C, --custom-filename &lt;filename&gt;</b></dt> 
<dd>Loading customization parameters from a given file (if default &quot;.gff2aplotrc&quot; exists is loaded before it).</dd> 
<dt>Those are the colors defined in gff2aplot:</dt> 
<dd>+ Default Colors: black white. <br/> + Color Palette: <br/> grey pink magenta violet blue skyblue cyan seagreen <br/> green limegreen yellow orange red brown <br/> You can get up to nine color shades from Variable Colors with &quot;verydeep&quot;, &quot;deep&quot;, &quot;verydark&quot;, &quot;dark&quot;, &quot;light&quot;, &quot;verylight&quot;, &quot;pale&quot; and &quot;verypale&quot; prefixes, as example: <br/> verydeepblue, deepblue, verydarkblue, darkblue, blue, lightblue, verylightblue, paleblue and verypaleblue. <br/> + Dynamic colors: gradient rainbow. <p>The following page sizes are available: from A0 to A10, from B0 to B10, 10x14, executive, folio, ledger, legal, letter, quarto, statement and tabloid.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>There are two environmental variables that can be set by users to their preferences: <br/> + You can specify the path where gff2aplot can find the default files with the shell variable &quot;GFF2APLOT_CUSTOMPATH&quot;. Default value is the path where you are running gff2aplot. <br/> + You can also define the default custom filename you will like with the variable &quot;GFF2APLOT_CUSTOMFILE&quot;, program default filename for custom file is &quot;.gff2aplotrc&quot;. <br/> + Now gff2aplot does not need to write any temporary file, so that previous versions default temporary directory path variable (&quot;GFF2APLOT_TMP&quot;) is no longer used. <br/> + Setting those vars in Bourne-shell and C-shell: <br/> o Using a Bourne-Shell (e.g. bash): <br/> export GFF2APLOT_CUSTOMPATH=&quot;path&quot; 	export GFF2APLOT_CUSTOMFILE=&quot;file_name&quot; <br/> o Using a C-Shell: <br/> setenv GFF2APLOT_CUSTOMPATH &quot;path&quot; 	setenv GFF2APLOT_CUSTOMFILE &quot;file_name&quot;</p> <h2>SEE ALSO</h2>
<p><b>ali2gff</b>(1), <b>blat2gff</b>(1), <b>parseblast</b>(1), <b>sim2gff</b>(1).</p> <h2>AUTHOR</h2>
<p>gff2aplot was written by Josep Francesc ABRIL FERRANDO &lt;jabril@imim.es&gt;, Thomas WIEHE &lt;twiehe@zedat.fu-berlin.de&gt; and Roderic GUIGO SERRA &lt;rguigo@imim.es&gt;.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>
