---
title: "xmtextposition(3)"
name: "xmtextposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextposition/"
description: "XmTextPosition – Data type for a character position within a text string \"XmTextPosition\" \"data types\" \"XmTextPosition\""
---

<p><b>XmTextPosition</b> – Data type for a character position within a text string &quot;XmTextPosition&quot; &quot;data types&quot; &quot;XmTextPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextPosition</b> is an integer data type that holds a character's position within a text string for Text and TextField.</p>
<p>An <b>XmTextPosition</b> value conceptually points to the gap between two characters. For example, consider a text string consisting of <b>N</b> characters. A value of 0 refers to the position immediately prior to the first character. A value of 1 refers to the position in between the first and second characters. A value of <b>N</b> refers to the position immediately following the last character. Therefore, the text string of <b>N</b> characters actually contains <b>N + 1</b> positions.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
