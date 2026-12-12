---
title: "ncl_aggeti(3)"
name: "ncl_aggeti"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_aggeti/"
description: "AGGETI - Allows a user program to retrieve the integer equivalent of the real value of a single parameter."
---

AGGETI - Allows a user program to retrieve the integer equivalent of the real value of a single parameter. 

<h2>Synopsis</h2>CALL AGGETI (TPGN,IUSR)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/ncargC.h&gt; 

 void c_aggeti (char *tpgn, int *iusr)
<h2>Description</h2><dl COMPACT><dt>TPGN
</dt><dd>(an input expression of type CHARACTER) is a parameter identifier, as described for AGGETP, above. If a group of more than one parameter is specified, only the first element of that group will be retrieved by the call.
</dd><dt>IUSR
</dt><dd>(an output variable of type INTEGER) receives the integer equivalent of the real value of the parameter specified by TPGN.</dd></dl><h2>C-Binding Description</h2>The C-binding argument description is the same as the FORTRAN argument description.
<h2>Usage</h2>This routine allows you to retrieve the current value of Autograph parameters. For a complete list of parameters available in this utility, see the autograph_params man page.
<h2>Access</h2>To use AGGETI or c_aggeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order. To get smoother curves, drawn using spline interpolation, also load libdashsmth.o. Or, you can use the ncargf77 command to compile your program and load the above libraries, then, to get smoother curves, use the -dashsmth option.
<h2>See Also</h2>Online: autograph, autograph_params, agback, agbnch, agchax, agchcu, agchil, agchnl, agcurv, agdshn, aggetc, aggetf, aggetp, aggetr, agpwrt, agrstr, agsave, agsetc, agsetf, agseti, agsetp, agsetr, agstup, agutol, anotat, displa, ezmxy, ezmy, ezxy, ezy 

 Hardcopy: NCAR Graphics Fundamentals, UNIX Version
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
