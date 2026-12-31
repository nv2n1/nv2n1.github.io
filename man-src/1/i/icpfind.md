---

title: "icpfind(1)"
name: "icpfind"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icpfind/"
description: "icpfind – Use heuristic control-point detection strategies"
---

<p>icpfind – Use heuristic control-point detection strategies</p> <h2>SYNOPSIS</h2>
<pre><code>icpfind [options] -o output.pto input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>icpfind</b> is a command-line tool to use the various different control point detectors and heuristic control point detector strategies defined in the Hugin Parameters for Control Point Detectors dialog. It does not introduce new functionality, it allows running the different control points detectors from the command-line and not only in the GUI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output=file.pto</b></dt> 
<dd>Output Hugin PTO file. Required</dd> 
<dt><b>-s</b>, <b>--setting=NUMBER</b></dt> 
<dd>Setting to use as defined by the order in the Hugin GUI Preferences, expects an integer. The first setting in the Preferences has the number 0, the next is 1 and so on. If left undefined then the setting defined as default in the Hugin Preferences is used.</dd> 
<dt><b>-m</b>, <b>--matches=NUMBER</b></dt> 
<dd>Number of control points per pair of photos</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
