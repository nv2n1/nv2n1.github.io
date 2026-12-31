---
title: "xmdropsiteregistered(3)"
name: "xmdropsiteregistered"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteregistered/"
description: "XmDropSiteRegistered – A Drag and Drop function that determines if a drop site has been registered \"XmDropSiteRegistered\" \"Drag and Drop functions\" \"XmDropSiteRegistered\" \"register functions\" \"XmDropSiteRegistered\""
---

<p><b>XmDropSiteRegistered</b> – A Drag and Drop function that determines if a drop site has been registered &quot;XmDropSiteRegistered&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteRegistered&quot; &quot;register functions&quot; &quot;XmDropSiteRegistered&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
Boolean XmDropSiteRegistered(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteRegistered</b> determines if the specified widget has a drop site registered. If a drop site is registered, this function returns True.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget being queried.</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RETURN</h2>
<p>If the widget is not a registered drop site, this function returns False. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteendupdate/">XmDropSiteEndUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsitestartupdate/">XmDropSiteStartUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteupdate/">XmDropSiteUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteunregister/">XmDropSiteUnregister</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
