---
title: "xmfontlistappendentry(3)"
name: "xmfontlistappendentry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistappendentry/"
description: "XmFontListAppendEntry – A font list function that appends an entry to a font list \"XmFontListAppendEntry\" \"font list functions\" \"XmFontListAppendEntry\""
---

<p><b>XmFontListAppendEntry</b> – A font list function that appends an entry to a font list &quot;XmFontListAppendEntry&quot; &quot;font list functions&quot; &quot;XmFontListAppendEntry&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontList XmFontListAppendEntry(
XmFontList oldlist,
XmFontListEntry entry);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListAppendEntry</b> creates a new font list that contains the contents of <i>oldlist</i>. This function copies the contents of the font list entry being added into this new font list. If <i>oldlist</i> is NULL, <b>XmFontListAppendEntry</b> creates a new font list containing only the single entry specified.</p>
<p>This function deallocates the original font list after extracting the required information. The caller must free the font list entry by using <b>XmFontListEntryFree</b>.</p>
<dl> 
<dt><i>oldlist</i></dt> 
<dd>Specifies the font list to be added to</dd> 
<dt><i>entry</i></dt> 
<dd>Specifies the font list entry to be added</dd>
</dl> <h2>RETURN</h2>
<p>If <i>entry</i> is NULL, returns <i>oldlist</i>; otherwise, returns a new font list.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistfree/">XmFontListFree</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3).</p>
