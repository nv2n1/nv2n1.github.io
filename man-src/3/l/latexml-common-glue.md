---
title: "LaTeXML::Common::Glue(3)"
name: "latexml-common-glue"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-glue/"
description: "\"LaTeXML::Common::Glue\" – representation of glue, skips, stretchy dimensions; extends LaTeXML::Common::Dimension."
---

<p>&quot;LaTeXML::Common::Glue&quot; – representation of glue, skips, stretchy dimensions; extends LaTeXML::Common::Dimension.</p> <h3>Exported functions</h3>
<dl> 
<dt>&quot;$glue = Glue($spec);&quot;</dt> 
 
<dt>&quot;$glue = Glue($sp,$plus,$pfill,$minus,$mfill);&quot;</dt> 
<dd>Creates a Glue object. $spec can be a string in the form that TeX recognizes (number units optional plus and minus parts). Alternatively, the dimension, plus and minus parts can be given separately as scaled points (fixpoint), while $pfill and $mfill are 0 (when the $plus or $minus part is in scaledpoints) or 1,2,3 for fil, fill or filll, respectively.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
