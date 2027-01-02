---
title: "LaTeXML::Core::MuGlue(3)"
name: "latexml-core-muglue"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-muglue/"
description: "\"LaTeXML::Core::MuGlue\" – representation of math glue; extends LaTeXML::Common::Glue."
---

<p>&quot;LaTeXML::Core::MuGlue&quot; – representation of math glue; extends LaTeXML::Common::Glue.</p> <h3>Exported functions</h3>
<dl> 
<dt>&quot;$glue = MuGlue($spec);&quot;</dt> 
 
<dt>&quot;$glue = MuGlue($spec,$plus,$pfill,$minus,$mfill);&quot;</dt> 
<dd>Creates a MuGlue object (similar to Glue). $spec can be a string in the form that TeX recognizes (number &quot;mu&quot; optional plus and minus parts). Alternatively, the dimension, plus and minus parts can be given separately as scaled mu (fixpoint), while $pfill and $mfill are 0 (when the $plus or $minus part is in scaledmu) or 1,2,3 for fil, fill or filll, respectively.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
