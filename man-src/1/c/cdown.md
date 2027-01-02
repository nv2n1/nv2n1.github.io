---
title: "cdown(1)"
name: "cdown"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdown/"
description: "cdown – query cddb database for info on a disc"
---

<p>cdown – query cddb database for info on a disc</p> <h2>SYNOPSIS</h2>
<pre><code>cdown     
cdown     [-[0..9]|-d device] [-H H] [-P P] [-V|-?|-h]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cdown</i> command is a command to query the CD-ROM for track information, use this to fetch information on this CD-ROM from the CDDB databases (gnudb.gnudb.org), and then output the information in a form suitable for cdir(1).</p>
<p><i>cdown</i> prints the information it downloads on stdout, in a format suitable for appending to .cdtooldb. Should there be an uncertainty as to which CD-ROM information it should download, it prints a list of alternatives to stderr and prompts for the user to select one.</p>
<p>A network connection is required for this to operate properly.</p>
 <h2>OPTIONS</h2> <dl> 
<dt><b>-d device</b></dt> 
<dd>specify the cdrom device</dd> 
<dt><b>-H host</b></dt> 
<dd>get database using HOST (def=gnudb.gnudb.org)</dd> 
<dt><b>-P port</b></dt> 
<dd>get database using PORT (def=8880)</dd> 
<dt><b>-l</b></dt> 
<dd>list available cddb hosts</dd> 
<dt><b>-[1..9]</b></dt> 
<dd>specify /dev/cdromN (def=/dev/cdrom)</dd> 
<dt><b>-r</b></dt> 
<dd>output raw answer of the CDDB server</dd> 
<dt><b>-v</b></dt> 
<dd>verbose output</dd> 
<dt><b>-D</b></dt> 
<dd>enable runtime debugging</dd> 
<dt><b>-V</b></dt> 
<dd>print version, exit</dd> 
<dt><b>-[?|h]</b></dt> 
<dd>print help, exit</dd>
</dl>  <h2>FILES</h2>
<p><b>~/.cdtooldb</b> - default database file.</p> <h2>ENVIRONMENT</h2>
<p><b>CDTOOLDBPATH</b> - colon delimited path of database files to search. It is not necessary to specify <b>~/.cdtooldb</b>, as this is automatically added to the end of the search path.</p>
<p><b>CDTOOLDEV</b> - device file for cd-rom, overrides compile-time defaults. <b>CDDBHOST</b> - host to query, overrides compile-time default</p> <h2>SEE ALSO</h2>
<p>cdir(1)</p> <h2>AUTHORS</h2>
<pre>Main code:</pre> <pre>Bryon Ellacott &lt;rodent@homer.humbug.org.au&gt;</pre> <pre>Enhancements:</pre> <pre>Wade Hampton &lt;whampton@staffnet.com&gt;</pre>
