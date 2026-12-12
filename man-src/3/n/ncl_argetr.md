---
title: "ncl_argetr(3)"
name: "ncl_argetr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_argetr/"
description: "ARGETR - Retrieves the real value of an Areas parameter."
---

ARGETR - Retrieves the real value of an Areas parameter. 

<h2>Synopsis</h2>CALL ARGETR (PNAM,RVAL)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/ncargC.h&gt; 

 void c_argetr (char *pnam, float *rval)
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>(an input constant or variable of type CHARACTER) - The name of the parameter that you want to retrieve. The character string can be of any length, but only the first two characters of it will be examined.
</dd><dt>RVAL
</dt><dd>(an output variable of type REAL) - A real variable to receive the desired parameter value. If the internal parameter is of type REAL and has the value &quot;r&quot;, RVAL will be given the value &quot;r&quot;; if the internal parameter is of type INTEGER and has the value &quot;i&quot;, RVAL will be given the value &quot;REAL(i)&quot;.</dd></dl><h2>C-Binding Description</h2>The C-binding argument descriptions are the same as the FORTRAN argument descriptions.
<h2>Usage</h2>This routine allows you to retrieve the current value of Areas parameters. For a complete list of parameters available in this utility, see the areas_params man page.
<h2>Access</h2>To use ARGETR or c_argetr, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.
<h2>Messages</h2>See the areas man page for a description of all Areas error messages and/or informational messages.
<h2>See Also</h2>Online: areas, areas_params, ardbpa, ardrln, aredam, argeti, argtai, arinam, armvam, arpram, arscam, arseti, arsetr, ncarg_cbind 

 Hardcopy: NCAR Graphics Contouring and Mapping Tutorial
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
