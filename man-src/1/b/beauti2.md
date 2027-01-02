---
title: "beauti2(1)"
name: "beauti2"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beauti2/"
description: "beauti2 – matches beast2-mcmc"
---

<p>beauti2 – matches beast2-mcmc</p> <h2>SYNOPSIS</h2>
<pre><code>beauti2 -template [template file] -nex [nexus data file] -xmldat [beast xml file] -xml [beast file] -exitaction [writexml|usetemplate|usexml] -out [output file name] -capture -v -version -h -help</code></pre><h2>DESCRIPTION</h2>
<p>BEAST is a cross-platform program for Bayesian MCMC analysis of molecular sequences. It is entirely orientated towards rooted, time-measured phylogenies inferred using strict or relaxed molecular clock models. It can be used as a method of reconstructing phylogenies but is also a framework for testing evolutionary hypotheses without conditioning on a single tree topology. BEAST uses MCMC to average over tree space, so that each tree is weighted proportional to its posterior probability. Included is a simple to use user-interface program for setting up standard analyses and a suit of programs for analysing the results.</p>
<p>This BEAUTI version matches BEAST2-MCMC.</p> <h2>OPTIONS</h2>
<p><b>-template</b> [template file] : BEAUti template to be used. Default templates/Standard.xml</p>
<p><b>-nex</b> [nexus data file] : nexus file to be read using template, multiple <b>-nex</b> arguments are allowed</p>
<p><b>-xmldat</b> [beast xml file] : as <b>-nex</b> but with BEAST 1 or 2 xml file instead of nexus file</p>
<p><b>-xml</b> [beast file] : BEAST 2 XML file to be loaded</p>
<p><b>-exitaction</b> [writexml|usetemplate|usexml] : what to do after processing arguments</p>
<p><b>-out</b> [output file name] : file to be written</p>
<p><b>-capture</b> : captures stdout and stderr and make them available under Help/Messages menu</p>
<p><b>-v</b>, <b>-version</b> : print version</p>
<p><b>-h</b>, <b>-help</b> : print this help message</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
