---
title: "ncl_nggeti(3)"
name: "ncl_nggeti"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_nggeti/"
description: "NGGETI - Gets the current integer value of an internal parameter of Ngmisc of type INTEGER. See the ngmisc_params man page for a complete list of all the..."
---

<pre><code>NGGETI -
Gets the current integer value of an internal parameter of Ngmisc
of type INTEGER.
See the
ngmisc_params man page for a complete list of all
the Ngmisc internal parameters.</code></pre>
<h2>Synopsis</h2>CALL NGGETI (PNAM,IVAL)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/ncargC.h&gt; 

 void c_nggeti (char *pnam, int *ival)
<h2>Description</h2><dl COMPACT><dt>PNAM
</dt><dd>(an input constant or variable of type CHARACTER) specifies the name of the parameter whose value is to be retrieved. Only the first two characters of the string are examined.
</dd><dt>IVAL
</dt><dd>(an output variable of type INTEGER) is the current value of the internal parameter.</dd></dl><h2>C-Binding Description</h2>The C-binding argument descriptions are the same as the FORTRAN argument descriptions.
<h2>Usage</h2>This routine allows you to retrieve the current value of Ngmisc parameters. For a complete list of parameters available in this utility, see the ngmisc_params man page.
<h2>Access</h2>To use NGGETI or c_nggeti, load the NCAR Graphics libraries ncarg, ncarg_gks, ncarg_c, and ncarg_c, preferably in that order.
<h2>See Also</h2>Online: ngmisc_params, ngseti, nggetc, ngsetc, nggetr, ngsetr, ncarg_cbind. 

 Online URL: <a rel="nofollow" HREF="http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html">http://ngwww.ucar.edu/ngdoc/ng/gks/gkshome.html</a> 

 Hardcopy: NCAR Graphics Fundamentals, UNIX Version;
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
