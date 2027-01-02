---
title: "phm2if(1)"
name: "phm2if"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phm2if/"
description: "phm2if – Generate Phantom (generate phantom for computed tomography simulator)"
---

<p><code>phm2if</code> – Generate Phantom (generate phantom for computed tomography simulator)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>phm2if outfile nx ny [--phantom phantom-name] [--picfile filename] [OPTIONS]</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>phm2if</code> generates phantom images for comparisons to reconstructions for CTsim.</p>
<p><code>phm2if</code> is configured to use a variety of options for phantom generation.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>--phantom</code> <var>predefined-phantom-name</var></dt> 
<dd>Selects a predefined phantom name</dd> 
<dt><code>--picfile</code> <var>picfile</var></dt> 
<dd>Reads a picture file that defines a phantom</dd> 
<dt><code>--filter</code> <var>filter-name</var></dt> 
<dd>Generate a phantom image from a filter</dd> 
<dt><code>--filter-param</code> <var>x</var></dt> 
<dd>Set alpha level for Hamming filter</dd> 
<dt><code>--filter-bw</code> <var>bw</var></dt> 
<dd>Filter bandwidth (default is 1)</dd> 
<dt><code>--filter-domain</code> <var>domain</var></dt> 
<dd>Set domain to &quot;spatial&quot; or &quot;freq&quot;</dd> 
<dt><code>--nsample</code> <var>n</var></dt> 
<dd>Use n samples per X &amp; Y direction for each pixel</dd> 
<dt><code>--trace</code> <var>level</var></dt> 
<dd>Set trace level (default is none)</dd> 
<dt><code>--desc</code> <var>description</var></dt> 
<dd>Save description in image file</dd> 
<dt><code>--verbose</code></dt> 
<dd>Turn on verbose mode</dd> 
<dt><code>--debug</code></dt> 
<dd>Turn on debug mode</dd> 
<dt><code>--version</code></dt> 
<dd>Print version</dd> 
<dt><code>--help</code></dt> 
<dd>Print terse help summary</dd>
</dl> <h2>AUTHORS</h2>
<p>Kevin Rosenberg, M.D. &lt;kevin@ctsim.org&gt;</p> <h2>HISTORY</h2>
<p>CTSim was begun in 1983 using MS-DOS and an EGA display adapter. In 1999 it was ported to GNU/Linux and later ported to Microsoft Windows.</p> <h2>SEE ALSO</h2>
<p>ctsim (1), ctsimtext (1), if1 (1), if2 (1), ifinfo (1), linogram (1), phm2helix (1), phm2pj (1), pj2if (1), pjHinterp (1), pjinfo (1), pjrec (1)</p>
