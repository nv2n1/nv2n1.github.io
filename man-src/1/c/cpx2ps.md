---
title: "cpx2ps(1)"
name: "cpx2ps"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpx2ps/"
description: "cpx2ps – Produce various eps codes from complex data files."
---

<p>cpx2ps – Produce various eps codes from complex data files.</p> <h2>DESCRIPTION</h2>
<p>cpx2ps v2.1, FMR software, Bert Kampes, (c)1999-2000 \n</p>
<p>+++ WARNING: infile missing</p>
<dl> 
 
<dd>SYNOPSIS:</dd> 
 
<dd>cpx2ps <b>-w</b> width [-f format==cr4] [-q out==mag] [-e exp==1.0] [-s sc==1.0]</dd> 
 
<dd>[-l 1] [-L alllines] [-p 1] [-P width] [-M1/1 | <b>-F1</b>/1] [-m mirror] [-T title] [-c cptname==gray] [-z size==16] [-o epsfile] [-G grdfile] [-C cptfile] [-gKSUVZ] [-h elp] [--] cpxfile</dd> 
 
<dd>cpxfiddle options:</dd>
</dl>
<dl> 
<dt><b>-w</b> width</dt> 
<dd>of complexfile in complex pixels</dd> 
<dt><b>-f</b> format</dt> 
<dd>of complex input file. ci2|cr4|cr8 (cr4 is default) r4 now also possible, though it limites other options. do not use subsampling, mirroring etc, file is cat-ed.</dd> 
<dt><b>-q</b> output</dt> 
<dd>what is to be computed mag|phase|real|imag|normal (mag is default)</dd> 
<dt><b>-e</b> exp</dt> 
<dd>compute scale*output^exp</dd> 
<dt><b>-s</b> scale</dt> 
<dd>compute scale*output^exp</dd> 
<dt><b>-l</b> firstline</dt> 
<dd>cut out complexfile from firstline</dd> 
<dt><b>-L</b> lastline</dt> 
<dd>cut out complexfile up to lastline</dd>
</dl>
<p><b>-p</b> firstpixel cut out complexfile from firstpixel</p>
<dl> 
<dt><b>-P</b> lastpixel</dt> 
<dd>cut out complexfile up to lastpixel</dd> 
<dt><b>-m</b> X Y XY</dt> 
<dd>mirror option.</dd> 
<dt><b>-M</b> 1/1</dt> 
<dd>multilook factor in X/Y direction</dd> 
<dt><b>-F</b> 1/1</dt> 
<dd>subsample Factor in X/Y direction</dd>
<dd>GMT options:</dd></dl>
<dl> 
<dt><b>-T</b> title</dt> 
<dd>title to plot (one word only for now) default no title</dd> 
<dt><b>-c</b> colortable name of color table (see grd2cpt)</dt> 
<dd>if <b>-q</b> mag then gray table is default if <b>-q</b> other then gray table is default</dd> 
<dt><b>-S</b></dt> 
<dd>add a scale bar (psscale)</dd> 
<dt><b>-Z</b></dt> 
<dd>continuous color table (grd2cpt)</dd> 
<dt><b>-K</b></dt> 
<dd>Leave postscript file open after last call to GMT</dd> 
<dt><b>-z</b> cm</dt> 
<dd>largest size of paper</dd> 
<dt><b>-U</b></dt> 
<dd>Place UNIX time stamp and filename in output</dd>
<dd>General options:</dd></dl>
<dl> 
<dt><b>-g</b></dt> 
<dd>Do not call gv to view result.</dd> 
<dt><b>-o</b></dt> 
<dd>output postscript file, default=23812.eps (pid)</dd> 
<dt><b>-G</b></dt> 
<dd>output grd file, default=23812.eps (pid) If specified, file is not removed at end If file exists, prompted for reuse.</dd> 
<dt><b>-C</b></dt> 
<dd>output cpt file, default=23812.cpt (pid) If specified, file is not removed at end If file exists, prompted for reuse.</dd> 
<dt><b>-V</b> erbose</dt> 
<dd>give verbose information</dd> 
<dt><b>-h</b> elp</dt> 
<dd>this help</dd> 
<dt>complexfile</dt> 
<dd>inputfile, major row order pixel interleaved</dd>
<dd>EXAMPLES:</dd> 
 
<dd>Generate a postscript file with phase of complex interferogram in file cpxint.raw (complex 2x4B floats) that has 998 range pixels:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-fcr4</b> <b>--</b> cpxint.raw</dd> 
 
<dd>The same but with a scale bar, timestamp, and no title:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-fcr4</b> <b>-Tnone</b> <b>-U</b> <b>-S</b> <b>--</b> cpxint.raw</dd> 
 
<dd>To plot the magnitude to the power 0.3 of a file in the format complex short integers (2x2B) use:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qmag</b> <b>-fci2</b> <b>-e0</b>.3 <b>--</b> cpxint.raw</dd> 
 
<dd>To see a large file it is convenient to set a large size (<b>-z</b>). This file cannot be printed, but viewing it with gv is nice:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-z200</b> <b>--</b> cpxint.raw</dd> 
 
<dd>To plot the phase of a hgt file, first create a tmp file with the program hgt2file (hgtfile infile linelength tmpfile [ampflag]) Next, run cpx2ps with appropriate flags for a float file, e.g. (Note that this limits some options in scaling etc.):</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-crainbow</b> <b>-fr4</b> <b>--</b> tmpfile</dd> 
 
<dd>BUGS:</dd> 
 
<dd>When mirroring and multilooking/subsampling sometimes the number of lines/pixels of the output is computed incorrectly. Simply don't use multilooking/subsampling...</dd> 
 
<dd>Please mail bugs/comments to kampes@geo.tudelft.nl</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, GMT</dd></dl>
<p>+++ WARNING: infile missing</p>
<dl> 
 
<dd>PROGRAM: cpx2ps <b>--</b> Produce various eps codes from complex data files.</dd> 
 
<dd>SYNOPSIS:</dd> 
 
<dd>cpx2ps <b>-w</b> width [-f format==cr4] [-q out==mag] [-e exp==1.0] [-s sc==1.0]</dd> 
 
<dd>[-l 1] [-L alllines] [-p 1] [-P width] [-M1/1 | <b>-F1</b>/1] [-m mirror] [-T title] [-c cptname==gray] [-z size==16] [-o epsfile] [-G grdfile] [-C cptfile] [-gKSUVZ] [-h elp] [--] cpxfile</dd> 
 
<dd>cpxfiddle options:</dd>
</dl>
<dl> 
<dt><b>-w</b> width</dt> 
<dd>of complexfile in complex pixels</dd> 
<dt><b>-f</b> format</dt> 
<dd>of complex input file. ci2|cr4|cr8 (cr4 is default) r4 now also possible, though it limites other options. do not use subsampling, mirroring etc, file is cat-ed.</dd> 
<dt><b>-q</b> output</dt> 
<dd>what is to be computed mag|phase|real|imag|normal (mag is default)</dd> 
<dt><b>-e</b> exp</dt> 
<dd>compute scale*output^exp</dd> 
<dt><b>-s</b> scale</dt> 
<dd>compute scale*output^exp</dd> 
<dt><b>-l</b> firstline</dt> 
<dd>cut out complexfile from firstline</dd> 
<dt><b>-L</b> lastline</dt> 
<dd>cut out complexfile up to lastline</dd>
</dl>
<p><b>-p</b> firstpixel cut out complexfile from firstpixel</p>
<dl> 
<dt><b>-P</b> lastpixel</dt> 
<dd>cut out complexfile up to lastpixel</dd> 
<dt><b>-m</b> X Y XY</dt> 
<dd>mirror option.</dd> 
<dt><b>-M</b> 1/1</dt> 
<dd>multilook factor in X/Y direction</dd> 
<dt><b>-F</b> 1/1</dt> 
<dd>subsample Factor in X/Y direction</dd>
<dd>GMT options:</dd></dl>
<dl> 
<dt><b>-T</b> title</dt> 
<dd>title to plot (one word only for now) default no title</dd> 
<dt><b>-c</b> colortable name of color table (see grd2cpt)</dt> 
<dd>if <b>-q</b> mag then gray table is default if <b>-q</b> other then gray table is default</dd> 
<dt><b>-S</b></dt> 
<dd>add a scale bar (psscale)</dd> 
<dt><b>-Z</b></dt> 
<dd>continuous color table (grd2cpt)</dd> 
<dt><b>-K</b></dt> 
<dd>Leave postscript file open after last call to GMT</dd> 
<dt><b>-z</b> cm</dt> 
<dd>largest size of paper</dd> 
<dt><b>-U</b></dt> 
<dd>Place UNIX time stamp and filename in output</dd>
<dd>General options:</dd></dl>
<dl> 
<dt><b>-g</b></dt> 
<dd>Do not call gv to view result.</dd> 
<dt><b>-o</b></dt> 
<dd>output postscript file, default=23819.eps (pid)</dd> 
<dt><b>-G</b></dt> 
<dd>output grd file, default=23819.eps (pid) If specified, file is not removed at end If file exists, prompted for reuse.</dd> 
<dt><b>-C</b></dt> 
<dd>output cpt file, default=23819.cpt (pid) If specified, file is not removed at end If file exists, prompted for reuse.</dd> 
<dt><b>-V</b> erbose</dt> 
<dd>give verbose information</dd> 
<dt><b>-h</b> elp</dt> 
<dd>this help</dd> 
<dt>complexfile</dt> 
<dd>inputfile, major row order pixel interleaved</dd>
<dd>EXAMPLES:</dd> 
 
<dd>Generate a postscript file with phase of complex interferogram in file cpxint.raw (complex 2x4B floats) that has 998 range pixels:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-fcr4</b> <b>--</b> cpxint.raw</dd> 
 
<dd>The same but with a scale bar, timestamp, and no title:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-fcr4</b> <b>-Tnone</b> <b>-U</b> <b>-S</b> <b>--</b> cpxint.raw</dd> 
 
<dd>To plot the magnitude to the power 0.3 of a file in the format complex short integers (2x2B) use:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qmag</b> <b>-fci2</b> <b>-e0</b>.3 <b>--</b> cpxint.raw</dd> 
 
<dd>To see a large file it is convenient to set a large size (<b>-z</b>). This file cannot be printed, but viewing it with gv is nice:</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-qphase</b> <b>-z200</b> <b>--</b> cpxint.raw</dd> 
 
<dd>To plot the phase of a hgt file, first create a tmp file with the program hgt2file (hgtfile infile linelength tmpfile [ampflag]) Next, run cpx2ps with appropriate flags for a float file, e.g. (Note that this limits some options in scaling etc.):</dd> 
 
<dd>cpx2ps <b>-w</b> 998 <b>-crainbow</b> <b>-fr4</b> <b>--</b> tmpfile</dd> 
 
<dd>BUGS:</dd> 
 
<dd>When mirroring and multilooking/subsampling sometimes the number of lines/pixels of the output is computed incorrectly. Simply don't use multilooking/subsampling...</dd> 
 
<dd>Please mail bugs/comments to kampes@geo.tudelft.nl</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, GMT</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>cpx2ps</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>cpx2ps</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info cpx2ps</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
