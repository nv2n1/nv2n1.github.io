---
title: "ncl_gqtxfp(3)"
name: "ncl_gqtxfp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_gqtxfp/"
description: "GQTXFP (Inquire text font and precision) - retrieves the current setting of the text font and precision values."
---

GQTXFP (Inquire text font and precision) - retrieves the current setting of the text font and precision values.
<h2>Synopsis</h2>CALL GQTXFP (ERRIND, FONT, PREC)
<h2>C-Binding Synopsis</h2>#include &lt;ncarg/gks.h&gt; 

 void ginq_text_font_prec(Gint *err_ind, Gtext_font_prec *text_font_prec);
<h2>Description</h2><dl COMPACT><dt>ERRIND
</dt><dd>(Integer, Output) - If the inquired values cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult &quot;User's Guide for NCAR GKS-0A Graphics&quot; for a description of the meaning of the error indicators.
</dd><dt>FONT
</dt><dd>(Integer, Output) - Gives the font number as set by default or by a call to GSTXFP. FONT number one is a simple default ASCII font. Values for FONT between -2 and -20 (inclusive) are Hershey fonts.
</dd><dt>PREC
</dt><dd>(Integer, Output) - Gives the text precision as set by default or by a call to GSTXFP.
</dd><dl COMPACT><dl COMPACT><dt>0
</dt><dd>String precision (good)
</dd><dt>1
</dt><dd>Character precision (better)
</dd><dt>2
</dt><dd>Stroke precision (best)</dd></dl></dl>
</dl><h2>Access</h2>To use GKS routines, load the NCAR GKS-0A library ncarg_gks.
<h2>See Also</h2>Online: gtx, gstxp, gstxal, gstxfp, gschh, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchh, gqchsp, gqchup, gqchxp, plotchar, ginq_text_font_prec 

 Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version
<h2>Copyright</h2>Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
