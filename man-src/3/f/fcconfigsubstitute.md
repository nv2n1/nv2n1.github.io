---
title: "fcconfigsubstitute(3)"
name: "fcconfigsubstitute"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigsubstitute/"
description: "FcConfigSubstitute – Execute substitutions"
---

<p>FcConfigSubstitute – Execute substitutions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigSubstitute (FcConfig *config, FcPattern *p, FcMatchKind kind);</code></pre><h2>DESCRIPTION</h2>
<p>Calls FcConfigSubstituteWithPat setting p_pat to NULL. Returns FcFalse if the substitution cannot be performed (due to allocation failure). Otherwise returns FcTrue. If <i>config</i> is NULL, the current configuration is used.</p>
