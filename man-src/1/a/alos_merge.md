---
title: "ALOS_merge(1)"
name: "alos_merge"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alos_merge/"
description: "ALOS_merge – ALOS_merge"
---

<p>ALOS_merge – ALOS_merge</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>Usage:</dd>
</dl>
<p>ALOS_merge PRMfile1 PRMfile2 [-output outfile] [-V] [-nodopp]</p>
<dl> 
 
<dd>appends file2 onto file1 (omitting duplicate lines) updates num_lines and doppler (average) in PRM file output named merge.raw by default if outfile specified, creates outfile.raw and outfile.PRM <b>-V</b> verbose <b>-nodopp</b> do not calculate doppler (default is calculate doppler)</dd>
</dl>
<p>example: ALOS_merge IMG-HH-ALPSRP057130830-H1.0__A.PRM IMG-HH-ALPSRP057130840-H1.0__A.PRM <b>-outout</b> foo <b>-V</b></p>
<p>ALOS_merge PRMfile1 PRMfile2 [-output outfile] [-V] [-nodopp]</p>
<dl> 
 
<dd>appends file2 onto file1 (omitting duplicate lines) updates num_lines and doppler (average) in PRM file output named merge.raw by default if outfile specified, creates outfile.raw and outfile.PRM <b>-V</b> verbose <b>-nodopp</b> do not calculate doppler (default is calculate doppler)</dd>
</dl>
<p>example: ALOS_merge IMG-HH-ALPSRP057130830-H1.0__A.PRM IMG-HH-ALPSRP057130840-H1.0__A.PRM <b>-outout</b> foo <b>-V</b></p>
