---
title: "ncl_halfax(3)"
name: "ncl_halfax"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_halfax/"
description: "HALFAX - Draws orthogonal axes intersecting at a specified point and with a specified set of labels."
---

HALFAX - Draws orthogonal axes intersecting at a specified point and with a specified set of labels. 

<h2>Synopsis</h2>CALL HALFAX (MJRX,MNRX,MJRY,MNRY,XINT,YINT,IXLB,IYLB)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/ncargC.h&gt; 

 void c_halfax (int mjrx, int mnrx, int mjry, int mnry, 
 float xint, float yint, int ixlb, int iylb)
<h2>Description</h2><dl COMPACT><dt>MJRX, MNRX, MJRY, and MNRY
</dt><dd>(input expressions of type INTEGER) specify the major and minor divisions of the horizontal (X) and vertical (Y) axes of the current viewport. The meanings of these parameters depend on the current setting of the internal parameter 'LS' of SPPS:
</dd><dl COMPACT><dl COMPACT><dt>&bull;
</dt><dd>If the value of 'LS' implies that the axis is linear: MJRX(Y) specifies the number of major divisions of the X(Y) axis and MNRX(Y) specifies the number of minor divisions within each major division. In each case, the value specifies the number of spaces between grid lines or ticks rather than the number of lines or ticks. Including the ones at the ends of the axes, there is always one more major division line or mark than the number of major divisions specified by MJRX(Y). Similarly, there is always one less minor division line or tick per major division than the number of minor divisions per major division specified by MNRX(Y).
</dd><dt>&bull;
</dt><dd>If the value of 'LS' implies that the axis is logarithmic: Each major division point occurs at a value 10**MJRX(Y) times the previous point. For example, if the minimum X-axis value were 3., the maximum X-axis value 3000. and MJRX 1, then the major division points would be 3., 30., 300., and 3000. If MNRX(Y).LE.10, there are nine minor divisions within each major division. For example, between 3. and 30., there would be minor division points at 6., 9., 12., . . . 27. If MNRX(Y).GT.10., minor divisions are omitted.</dd></dl></dl><dt>XINT and YINT
</dt><dd>(input expressions of type REAL) are the user coordinates of the point of intersection of the two axes.
</dd><dt>IXLB
</dt><dd>(an input expression of type INTEGER) is defined as follows:
</dd><dl COMPACT><dl COMPACT><dt>&bull;
</dt><dd>IXLB = -1 implies that no X axis is to be drawn.
</dd><dt>&bull;
</dt><dd>IXLB = 0 implies that the X axis is to be drawn unlabeled.
</dd><dt>&bull;
</dt><dd>IXLB = 1 implies that the X axis is to be drawn and labeled.</dd></dl></dl><dt>IYLB
</dt><dd>(an input expression of type INTEGER) is defined as follows:
</dd><dl COMPACT><dl COMPACT><dt>&bull;
</dt><dd>IYLB = -1 implies that no Y axis is to be drawn.
</dd><dt>&bull;
</dt><dd>IYLB = 0 implies that the Y axis is to be drawn unlabeled.
</dd><dt>&bull;
</dt><dd>IYLB = 1 implies that the Y axis is to be drawn and labeled.</dd></dl></dl>
</dl><h2>C-Binding Description</h2>The C-binding argument descriptions are the same as the FORTRAN argument descriptions.
<h2>Usage</h2>The statement
<dl COMPACT><dd>CALL HALFAX (MJRX,MNRX,MJRY,MNRY,XINT,YINT,IXLB,IYLB) 
</dd></dl>
 is equivalent to
<dl COMPACT><dd>CALL GRIDAL (MJRX,MNRX,MJRY,MNRY,IXLB,IYLB,10,XINT,YINT)</dd></dl><h2>Examples</h2>Use the ncargex command to see the following relevant example: tgrida.
<h2>Access</h2>To use HALFAX or c_halfax, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.
<h2>See Also</h2>Online: gridall, gacolr, gagetc, gageti, gagetr, gasetc, gaseti, gasetr, grid, gridal, gridl, labmod, perim, periml, tick4, ticks, ncarg_cbind. 

 Hardcopy: NCAR Graphics Fundamentals, UNIX Version
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
