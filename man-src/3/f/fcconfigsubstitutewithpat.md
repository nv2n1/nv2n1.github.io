---
title: "fcconfigsubstitutewithpat(3)"
name: "fcconfigsubstitutewithpat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigsubstitutewithpat/"
description: "FcConfigSubstituteWithPat – Execute substitutions"
---

<p>FcConfigSubstituteWithPat – Execute substitutions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigSubstituteWithPat (FcConfig *config, FcPattern *p, FcPattern *p_pat, FcMatchKind kind);</code></pre><h2>DESCRIPTION</h2>
<p>Performs the sequence of pattern modification operations, if <i>kind</i> is FcMatchPattern, then those tagged as pattern operations are applied, else if <i>kind</i> is FcMatchFont, those tagged as font operations are applied and p_pat is used for &lt;test&gt; elements with target=pattern. Returns FcFalse if the substitution cannot be performed (due to allocation failure). Otherwise returns FcTrue. If <i>config</i> is NULL, the current configuration is used.</p>
