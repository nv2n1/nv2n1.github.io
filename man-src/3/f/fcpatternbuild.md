---
title: "fcpatternbuild(3)"
name: "fcpatternbuild"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternbuild/"
description: "FcPatternBuild, FcPatternVaBuild, FcPatternVapBuild – Create patterns from arguments"
---

<p>FcPatternBuild, FcPatternVaBuild, FcPatternVapBuild – Create patterns from arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcPattern * FcPatternBuild (FcPattern *pattern, ...);
FcPattern * FcPatternVaBuild (FcPattern *pattern, va_list va);
void FcPatternVapBuild (FcPattern *result, FcPattern *pattern, va_list va);</code></pre><h2>DESCRIPTION</h2>
<p>Builds a pattern using a list of objects, types and values. Each value to be entered in the pattern is specified with three arguments:</p>
<dl> 
<dt>1.</dt> 
<dd>Object name, a string describing the property to be added.</dd> 
<dt>2.</dt> 
<dd>Object type, one of the FcType enumerated values</dd> 
<dt>3.</dt> 
<dd>Value, not an FcValue, but the raw type as passed to any of the FcPatternAdd&lt;type&gt; functions. Must match the type of the second argument.</dd>
</dl>
<p>The argument list is terminated by a null object name, no object type nor value need be passed for this. The values are added to `pattern', if `pattern' is null, a new pattern is created. In either case, the pattern is returned. Example</p>

<pre>pattern = FcPatternBuild (0, FC_FAMILY, FcTypeString, &quot;Times&quot;, (char *) 0);</pre>
<p>FcPatternVaBuild is used when the arguments are already in the form of a varargs value. FcPatternVapBuild is a macro version of FcPatternVaBuild which returns its result directly in the <i>result</i> variable.</p>
