---
title: "xmimgetxim(3)"
name: "xmimgetxim"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimgetxim/"
description: "XmImGetXIM – An input manager function that retrieves the input method associated with a specified widget \"XmImGetXIM\" \"input manager functions\" \"XmImGetXIM\""
---

<p><b>XmImGetXIM</b> – An input manager function that retrieves the input method associated with a specified widget &quot;XmImGetXIM&quot; &quot;input manager functions&quot; &quot;XmImGetXIM&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
XIM XmImGetXIM(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImGetXIM</b> retrieves the XIM data structure representing the input method that the input manager has opened for the specified widget. If an input method has not been opened by a previous call to <b>XmImRegister</b>, the first time this routine is called it opens an input method using the <b>XmNinputMethod</b> resource for the VendorShell. If the <b>XmNinputMethod</b> is NULL, an input method is opened using the current locale. If it cannot open an input method, the function returns NULL.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of a widget registered with the input manager</dd>
</dl> <h2>RETURN</h2>
<p>Returns the input method for the current locale associated with the specified widget's input manager; otherwise, returns NULL. The application is responsible for freeing the returned XIM by calling <b>XmImCloseXIM</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimclosexim/">XmImCloseXIM</a></b>(3), <b><a href="/docs/linux/man/3-xmimgetxim/">XmImGetXIM</a></b>(3), <b><a href="/docs/linux/man/3-xmimmblookupstring/">XmImMbLookupString</a></b>(3), and <b><a href="/docs/linux/man/3-xmimregister/">XmImRegister</a></b>(3).</p>
