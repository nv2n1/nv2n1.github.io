---
title: "mbtg(1)"
name: "mbtg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbtg/"
description: "MBTG – Memory Based Tagger generator"
---

<p>MBTG – Memory Based Tagger generator</p> <h2>SYNOPSIS</h2>
<p>mbtg -T &lt;filename&gt; -s &lt;setting filename&gt;</p><p>or</p><p>mbtg [options]</p><h2>DESCRIPTION</h2>
<p>This programs generates, based on a tagged corpus, all the files needed to be able to tag a text with <b>mbt.</b></p>
 <h2>OPTIONS</h2>
<p><b>-h</b> or <b>--help</b></p>
<p>show help</p>

<p><b>-T</b> &lt;tagged training corpus file&gt;</p>
<p>or</p>
<p><b>-E</b> &lt;enriched tagged training corpus file&gt;</p>
<p>All further options have reasonable defaults, so using them is only needed for the experienced user. See the mbt manual for more details.</p>
<p><b>-s</b> settingsfile</p>
<p><b>mbtg</b> creates this file, which can be used to run <b>mbt</b> with minimal effort. (like mbt -s settings -T somefile)</p>
<p><b>-p</b> pattern</p>
<p>the pattern for known words (default ddfa)</p>
<p><b>-P</b> pattern</p>
<p>the pattern for unknown words (default dFapsss)</p>
<p><b>-%</b> &lt;number&gt;</p>
<p>filter threshold for ambitag construction (default 5%)</p>
<p><b>-l</b> &lt;lexiconfile&gt;</p>
<p><b>-L</b> &lt;file with list of frequent words&gt;</p>
<p><b>-r</b> &lt;ambitagfile&gt;</p>
<p><b>-k</b> &lt;known words case base&gt;</p>
<p><b>-u</b> &lt;unknown words case base&gt;</p>
<p><b>-K</b> &lt;known words instances file&gt;</p>
<p><b>-U</b> &lt;unknown words instances file&gt;</p>
<p><b>-V</b> or <b>--version</b></p>
<p>show version info</p>
<p><b>-e</b> &lt;sentence delimiter&gt; (default '&lt;utt&gt;')</p>
<p><b>-X</b></p>
<p>keep the intermediate files</p>
<p><b>-O</b>timbl options</p>
<p><br/> (Note: there is NO SPACE between O and the options)
<br/> &lt;options&gt; classifier options for both known and unknown words instances bases
<br/> K: &lt;options&gt; classifier options for known words instance base
<br/> U: &lt;options&gt; classifier options for unknown words case base
<br/> valid <b>timbl</b> options are: a d k m q v w x -</p>
 <h2>BUGS</h2>
<p>possibly</p>
 <h2>AUTHORS</h2>
<p>Ko van der Sloot Timbl@uvt.nl</p>
<p>Antal van den Bosch Timbl@uvt.nl</p>
 <h2>SEE ALSO</h2>
<p><b>timbl</b>(1) <b>mbt</b>(1) <b>mbtserver</b>(1)</p>
