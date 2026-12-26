---
title: "fcpatternadd-type(3)"
name: "fcpatternadd-type"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternadd-type/"
description: "FcPatternAddInteger, FcPatternAddDouble, FcPatternAddString, FcPatternAddMatrix, FcPatternAddCharSet, FcPatternAddBool, FcPatternAddFTFace, FcPatternAddLangSet, FcPatternAddRange – Add a typed value to a pattern"
---

<p>FcPatternAddInteger, FcPatternAddDouble, FcPatternAddString, FcPatternAddMatrix, FcPatternAddCharSet, FcPatternAddBool, FcPatternAddFTFace, FcPatternAddLangSet, FcPatternAddRange – Add a typed value to a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternAddInteger (FcPattern *p, const char *object, int i);
FcBool FcPatternAddDouble (FcPattern *p, const char *object, double d);
FcBool FcPatternAddString (FcPattern *p, const char *object, const FcChar8 *s);
FcBool FcPatternAddMatrix (FcPattern *p, const char *object, const FcMatrix *m);
FcBool FcPatternAddCharSet (FcPattern *p, const char *object, const FcCharSet *c);
FcBool FcPatternAddBool (FcPattern *p, const char *object, FcBool b);
FcBool FcPatternAddFTFace (FcPattern *p, const char *object, const FT_Face f);
FcBool FcPatternAddLangSet (FcPattern *p, const char *object, const FcLangSet *l);
FcBool FcPatternAddRange (FcPattern *p, const char *object, const FcRange *r);</code></pre><h2>DESCRIPTION</h2>
<p>These are all convenience functions that insert objects of the specified type into the pattern. Use these in preference to FcPatternAdd as they will provide compile-time typechecking. These all append values to any existing list of values. <b>FcPatternAddRange</b> are available since 2.11.91.</p>
