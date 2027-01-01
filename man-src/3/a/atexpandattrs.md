---
title: "atExpandAttrs(3)"
name: "atexpandattrs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atexpandattrs/"
description: "atExpandAttrs, atExpand – attribute expansion"
---

<p>atExpandAttrs, atExpand – attribute expansion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atExpandAttrs (Af_key *aso, char *buf, size_t bufSize, FILE *dest, size_t destSize, int mode);
int atExpand;</code></pre><h2>DESCRIPTION</h2>
<p><i>atExpandAttrs</i> scans the char buffer <i>buf</i> to the extent of <i>bufSize</i> for strings of the form <i>$__attributeName</i> optionally followed by a delimiting (second) dollar sign ($). If such a string is found, the buffer contents up to the character preceding the first dollar sign will be sent to the destination output <i>dest</i>. If an attribute with name attributeName is set for the current attributed software object <i>aso</i>, the citation-string will be substituted by the value of that attribute and appended to the output. Output of buf contents resumes with the first character after the whitespace character or dollar sign delimiting attributeName.</p>
<p>Despite the type of the <i>dest</i> argument (pointer to file structure), atExpandAttrs may be caused to copy it's output to a string buffer rather than an open file. In this case, the constant AT_EXPAND_STRING must be given as <i>mode</i> argument and <i>bufSize</i> must be set to indicate the length of the destination buffer <i>dest</i> (will be casted to character pointer). If destSize is to small to hold the result string, atExpandAttrs returns a negative value. In the regular case, where output shall be written to a file, the mode parameter must be AT_EXPAND_FILE.</p>
<p>The <i>atExpand</i> variable suppresses attribute expansion when set FALSE. The variable may be set either directly from the application program if indirectly by evaluation of the pseudo attribute citation <i>$__xpoff</i> in any buffer scanned by atExpandAttrs. Another pseudo attribute citation <i>$__xpon</i> cancels the effect of a previous $__xpoff and switches attribute citation on again. It does not, however, enable attribute citation if this was disabled explicitly by the application program.</p> <h2>DIAGNOSTICS</h2>
<p>atExpandAttrs returns -1 on error. Additionally, the <i>atError</i> variable is set and <i>afErrMsg</i> holds a diagnostic message.</p> <h2>SEE ALSO</h2>
<p>atattribute(3)</p>
