---
title: "ncl_mpseti(3)"
name: "ncl_mpseti"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_mpseti/"
description: "MAPSTI - Sets the values of certain EZMAP parameters of type INTEGER. MPSETI is an alternate name for the routine MAPSTI."
---

MAPSTI - Sets the values of certain EZMAP parameters of type INTEGER. <pre><code>MPSETI is an alternate name for the routine MAPSTI.</code></pre>
<h2>Synopsis</h2>CALL MAPSTI (PNAM,IVAL)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/ncargC.h&gt; 

 void c_mapsti (char *pnam, int ival)
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>(an input expression, of type CHARACTER*2) specifies the name of an internal parameter whose value is to be set. Only the first two characters of this string are examined.
</dd><dt>IVAL
</dt><dd>(an input expression of type INTEGER) contains the value to be given to the parameter specified by PNAM.</dd></dl><h2>C-Binding Description</h2>The C-binding argument descriptions are the same as the FORTRAN argument descriptions.
<h2>Usage</h2>This routine allows you to set the current value of EZMAP parameters. For a complete list of parameters available in this utility, see the ezmap_params man page.
<h2>Examples</h2>Use the ncargex command to see the following relevant examples: cmpclr, cmpdd, cmpdrw, cmpel, cmpfil, cmpgrd, cmpgrp, cmpita, cmplab, cmplbl, cmplot, cmpmsk, cmpou, cmptit, cpex01, cpex03, cpex08, cpex09, mpex02, mpex04, mpex05, mpex06, mpex07, mpex10, mpexfi, eezmpa, tezmap, tezmpa.
<h2>Access</h2>To use MAPSTI, MPSETI, or c_mapsti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.
<h2>Messages</h2>See the ezmap man page for a description of all EZMAP error messages and/or informational messages.
<h2>See Also</h2>Online: ezmap, ezmap_params, mapaci, mapbla, mapblm, mapdrw, mapeod, mapfst, mapgci, mapgrd, mapgrm, mapgtc, mapgti, mapgtl, mapgtr, mapint, mapiq, mapiqa, mapiqd, mapiqm, mapit, mapita, mapitd, mapitm, maplbl, maplmb, maplot, mappos, maproj, maprs, maprst, mapsav, mapset, mapstc, mapstl, mapstr, maptra, maptri, maptrn, mapusr, mapvec, mpchln, mpfnme, mpgetc, mpgeti, mpgetl, mpgetr, mpglty, mpiaty, mpifnb, mpilnb, mpiola, mpiosa, mpipai, mpipan, mpipar, mpisci, mplnam, mplndm, mplndr, mplnri, mpname, mprset, mpsetc, mpseti, mpsetl, mpsetr, supmap, supcon, ncarg_cbind 

 Hardcopy: NCAR Graphics Contouring and Mapping Tutorial
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
