---
title: "ncl_cpchhl(3)"
name: "ncl_cpchhl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_cpchhl/"
description: "CPCHHL - Called by Conpack routines as high/low labels are being drawn. The default version does nothing. A user-written version may be supplied to provide..."
---

CPCHHL - Called by Conpack routines as high/low labels are being drawn. The default version does nothing. A user-written version may be supplied to provide control as the labels are drawn. 

<h2>Synopsis</h2>CALL CPCHHL (IFLG)
<h2>Description</h2><dl COMPACT><dt>IFLG
</dt><dd>(INTEGER, input) is positive if an action is about to be taken, negative if an action has just been completed. The action in question is defined by the absolute value of IFLG, as follows:
</dd><dl COMPACT><dl COMPACT><dt>&bull;
</dt><dd>The value 1 implies the determination of the size of the label for a high (by means of a call to PLCHHQ, in the package Plotchar, with ANGD = 360.).
</dd><dt>&bull;
</dt><dd>The value 2 implies the filling of the box around the label for a high, which is done before the drawing of the label itself.
</dd><dt>&bull;
</dt><dd>The value 3 implies the drawing of the label for a high (by means of a call to PLCHHQ, in the package Plotchar).
</dd><dt>&bull;
</dt><dd>The value 4 implies the drawing of the box around the label for a high, which is done after the drawing of the label itself.
</dd><dt>&bull;
</dt><dd>The value 5 implies the determination of the size of the label for a low (by means of a call to PLCHHQ, in the package Plotchar, with ANGD = 360.).
</dd><dt>&bull;
</dt><dd>The value 6 implies the filling of the box around the label for a low, which is done before the drawing of the label itself.
</dd><dt>&bull;
</dt><dd>The value 7 implies the drawing of the label for a low (by means of a call to PLCHHQ, in the package Plotchar).
</dd><dt>&bull;
</dt><dd>The value 8 implies the drawing of the box around the label for a low, which is done after the drawing of the label itself.</dd></dl></dl>
</dl><h2>Usage</h2>The routine CPCHHL is not to be called by the user. It is called several times by CPLBAM and/or CPLBDR while each high or low label is positioned and drawn. The default version of CPCHHL does nothing. A user-supplied replacement may change attributes such as color and line width (by calling the SPPS routine SETUSV or the appropriate GKS routines). The text of the label may be retrieved by means of a &quot;CALL CPGETC ('CTM',CVAL)&quot;. The text of the label may be changed by means of a &quot;CALL CPSETC ('CTM',CVAL)&quot;; this should only be done during a call with IFLG = 1, 3, 5, or 7; if it is done for one of the two values 5 and 7, it should also be done for the other. When CPCHHL is called, the parameter 'ZDV' will have been set to the value of the high or low being labelled; its value may be retrieved and used by CPCHHL.
<h2>Access</h2>To use CPCHHL, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.
<h2>See Also</h2>Online: conpack, cpback, cpchcf, cpchcl, cpchil, cpchll, cpcica, cpclam, cpcldm, cpcldr, cpcltr, cpcnrc, cpdrpl, cpezct, cpgetc, cpgeti, cpgetr, cplbam, cplbdr, cpmpxy, cpmviw, cpmvrw, cppkcl, cppklb, cprect, cprset, cpscae, cpsetc, cpseti, cpsetr, cpsps1, cpsps2, ncarg_cbind
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 

 The use of this Software is governed by a License Agreement.
