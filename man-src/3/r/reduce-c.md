---
title: "reduce.c(3)"
name: "reduce-c"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reduce-c/"
description: "reduce.c – Determines whether the number of groups should be increased in order to reduce the size of the large groups, and to make that adjustment."
---

<p>reduce.c – Determines whether the number of groups should be increased in order to reduce the size of the large groups, and to make that adjustment.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int reduce (g2int *kfildo, g2int *jmin, g2int *jmax, g2int *lbit, g2int *nov, g2int *lx, g2int *ndg, g2int *ibit, g2int *jbit, g2int *kbit, g2int *novref, g2int *ibxx2, g2int *ier) Determines whether the number of groups should be increased in order to reduce the size of the large groups, and to make that adjustment.</p><h2>Detailed Description</h2>
<p>Determines whether the number of groups should be increased in order to reduce the size of the large groups, and to make that adjustment.</p>

<p><b>Author</b></p>
<p>Harry Glahn, The Meteorological Development Lab (MDL)</p>
<p><b>Date</b></p>
<p>November 2001</p>
<p>Definition in file <b>reduce.c</b>.</p> <h2>Function Documentation</h2> <h3>int reduce (<b>g2int</b> * kfildo, <b>g2int</b> * jmin, <b>g2int</b> * jmax, <b>g2int</b> * lbit, <b>g2int</b> * nov, <b>g2int</b> * lx, <b>g2int</b> * ndg, <b>g2int</b> * ibit, <b>g2int</b> * jbit, <b>g2int</b> * kbit, <b>g2int</b> * novref, <b>g2int</b> * ibxx2, <b>g2int</b> * ier)</h3>
<p>Determines whether the number of groups should be increased in order to reduce the size of the large groups, and to make that adjustment. By reducing the size of the large groups, less bits may be necessary for packing the group sizes and all the information about the groups.</p>

<p>The reference for nov was removed in the calling routine so that kbit could be determined. This furnishes a starting point for the iterations in reduce. However, the reference must be considered.</p>

<p>PROGRAM HISTORY LOG</p>
<ul> <li>November 2001 Harry Glahn, The Meteorological Development Lab (MDL) tdl grib2</li> <li>March 2002 Harry Glahn, The Meteorological Development Lab (MDL) comment ier = 715</li> <li>March 2002 Harry Glahn, The Meteorological Development Lab (MDL) modified to accommodate lx=1 on entry</li>
</ul>
<p>DATA SET USE</p>
<dl> 
<dt>•</dt> 
<dd>kfildo - unit number for output (print) file. (output)</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>kfildo</i> unit number for output (print) file. (input)
<br/>
<i>jmin</i> the minimum of each group (j=1,lx). it is possible after splitting the groups, jmin() will not be the minimum of the new group. this doesn't matter; jmin() is really the group reference and doesn't have to be the smallest value. (input/output)
<br/>
<i>jmax</i> the maximum of each group (j=1,lx). (input/output)
<br/>
<i>lbit</i> the number of bits necessary to pack each group (j=1,lx). (input/output)
<br/>
<i>nov</i> the number of values in each group (j=1,lx). (input/output)
<br/>
<i>lx</i> the number of groups. this will be increased if groups are split. (input/output)
<br/>
<i>ndg</i> the dimension of jmin(), jmax(), lbit(), and nov( ). (input)
<br/>
<i>ibit</i> the number of bits necessary to pack the jmin(j) values, j=1,lx. (input)
<br/>
<i>jbit</i> the number of bits necessary to pack the lbit(j) values, j=1,lx. (input)
<br/>
<i>kbit</i> the number of bits necessary to pack the nov(j) values, j=1,lx. if the groups are split, kbit is reduced. (input/output)
<br/>
<i>novref</i> reference value for nov(). (input)
<br/>
<i>ibxx2</i> 2**j (j=0,30). (input)
<br/>
<i>ier</i> error return. (output)</p><ul> <li>0 = good return.</li> <li>714 = problem in algorithm. reduce aborted.</li> <li>715 = ngp not large enough. reduce aborted.</li>
</ul> <p><b>Returns</b></p>
<p>always returns 0, see parameter ier for error code.</p>

<pre> ntotbt(j) = the total bits used for the packing bits j
                       (j=1,30). (internal)
  nboxj(j) = new boxes needed for the packing bits j
                       (j=1,30). (internal)
           newbox(l) = number of new boxes (groups) for each original
                       group (l=1,lx) for the current j. (automatic)
                       (internal)
          newboxp(l) = same as newbox() but for the previous j.
                       this eliminates recomputation. (automatic)
                       (internal)
               cfeed = contains the character representation
                       of a printer form feed. (character) (internal)
               ifeed = contains the <b>g2int</b> value of a printer
                       form feed. (internal)
              iorigb = the original number of bits necessary
                       for the group values. (internal)
 </pre>
<p><b>Author</b></p>
<p>Harry Glahn, The Meteorological Development Lab (MDL)</p>
<p><b>Date</b></p>
<p>November 2001</p>
<p>Definition at line <b>88</b> of file <b>reduce.c</b>.</p>
<p>Referenced by <b>pack_gp()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
