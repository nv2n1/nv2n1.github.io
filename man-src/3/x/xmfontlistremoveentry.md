---
title: "xmfontlistremoveentry(3)"
name: "xmfontlistremoveentry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlistremoveentry/"
description: "XmFontListRemoveEntry – A font list function that removes a font list entry from a font list \"XmFontListRemoveEntry\" \"font list functions\" \"XmFontListRemoveEntry\""
---

<p><b>XmFontListRemoveEntry</b> – A font list function that removes a font list entry from a font list &quot;XmFontListRemoveEntry&quot; &quot;font list functions&quot; &quot;XmFontListRemoveEntry&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmFontList XmFontListRemoveEntry(
XmFontList oldlist,
XmFontListEntry entry);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontListRemoveEntry</b> creates a new font list that contains the contents of <i>oldlist</i> minus those entries specified in <i>entry</i>. The routine removes any entries from <i>oldlist</i> that match the components (tag, type font/font set) of the specified entry. The function deallocates the original font list after extracting the required information. The caller uses <b>XmFontListEntryFree</b> to recover memory allocated for the specified entry. This routine does not free the <b>XFontSet</b> or <b>XFontStruct</b> associated with the font list entry that is removed.</p>
<dl> 
<dt><i>oldlist</i></dt> 
<dd>Specifies the font list</dd> 
<dt><i>entry</i></dt> 
<dd>Specifies the font list entry to be removed</dd>
</dl> <h2>RETURN</h2>
<p>If <i>oldlist</i> is NULL, the function returns NULL. If <i>entry</i> is NULL or no entries are removed, the function returns <i>oldlist</i>. Otherwise, it returns a new font list. If the function returns a new font list, the function allocates space to hold the new font list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmFontListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), and <b><a href="/docs/linux/man/3-xmfontlistfree/">XmFontListFree</a></b>(3).</p>
