---
title: "supycomb(1)"
name: "supycomb"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supycomb/"
description: "supycomb – manual page for supycomb 2026.2"
---

<p>supycomb – manual page for supycomb 2026.2</p> <h2>DESCRIPTION</h2>
<p>usage: supycomp [OPTIONS] FILES</p>
<p>Align several models and calculate NSD</p> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>pdb files to align</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>switch to verbose mode</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-m</b>, <b>--mode</b> {SLOW,FAST}</dt> 
<dd>Either SLOW or FAST, default: SLOW)</dd> 
<dt><b>-e</b>, <b>--enantiomorphs</b> {YES,NO}</dt> 
<dd>Search enantiomorphs, YES or NO, default: YES)</dd> 
<dt><b>-q</b>, <b>--quiet</b> {ON,OFF}</dt> 
<dd>Hide log or not, default: ON</dd> 
<dt><b>-g</b>, <b>--gui</b> {YES,NO}</dt> 
<dd>Use GUI for figures or not, default: YES</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>output filename, default: aligned.pdb</dd>
</dl>
<p>supycomb is an open-source implementation of [J. Appl. Cryst. (2001). 34, 33-41](doi:10.1107/S0021889800014126). The main difference with supcomb: the fast mode does not re-bin beads. It only refines the best matching orientation which provides a speed-up of a factor 8.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>supycomb</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>supycomb</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info supycomb</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
