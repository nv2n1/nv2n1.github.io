---
title: "measuresdata(1)"
name: "measuresdata"
section: "1"
letter: "m"
url: "/docs/linux/man/1-measuresdata/"
description: "measuresdata – read IERS and other data for Measure conversion"
---

<p>measuresdata – read IERS and other data for Measure conversion</p> <h2>SYNOPSIS</h2>
<pre><code>measuresdata [key=value ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>measuresdata</b> program is able to analyse ascii tables (or sinex files or xml files) and convert them into casa Tables which can be used by e.g. the Measures class.</p>
<p>The files have to be obtained by other means (e.g. a python script, manually or another script (e.g. the provided measuresdata.csh tcsh script.</p> <h3>Normal operation</h3>
<dl> 
<dt>1.</dt> 
<dd>Call the program measuresdata. The program can have arguments (see later, but the defaults suffice. The program will produce a cout log.</dd> 
<dt>2.</dt> 
<dd>The program will return with either a failure status or with success status. In latter case a resource file (measuresdata.rc) will be present. This file will have format: <p> <br/> status: [end|cont] <br/> ftp: &lt;node-address&gt; <br/> dir: &lt;ftp-directory&gt; <br/> file: &lt;ftp-file&gt; <br/> data: ascii <br/> arg: &lt;arguments to call back to measuresdata&gt;</p> <p>If the status is given as 'end' the program is finished; if it is given as 'cont' the script should obtain the file given by ftp, dir and file and call measuresdata back with all the info in arg.</p> </dd> 
<dt>3.</dt> 
<dd>Loop with calls to measuresdata</dd>
</dl> <h2>OPTIONS</h2>
<p>The arguments to measuresdata are given in casa 'Inputs' format. I.e. as 'key=value'. In the following the key is followed by default.</p>
<dl> 
<dt><b>type=</b><i>ALL</i>|<i>IERS</i>|<i>JPL</i>|<i>TAI_UTC</i>|<i>....</i></dt> 
<dd>Type(s) of tables to produce. Default: all</dd> 
<dt><b>in=</b><i>&lt;filename&gt;</i>|<i>-</i></dt> 
<dd>Input ascii file. Normally determined by measuresdata program. Default: -</dd> 
<dt><b>refresh=</b><i>y</i>|<i>n</i></dt> 
<dd>Force a table refresh within the minimum refresh period. Default: n</dd> 
<dt><b>renew=</b><i>y</i>|<i>n</i></dt> 
<dd>Force a table renew, rather than an update, if table has to be refreshed. Default: n</dd> 
<dt><b>derange=</b><i>yyyy,yyyy</i></dt> 
<dd>The wanted range for the JPL planetary tables. Default: 1960,now+20</dd> 
<dt><b>dir=</b><i>&lt;filename&gt;</i></dt> 
<dd>Base directory for tables. Default: .</dd>
</dl>
