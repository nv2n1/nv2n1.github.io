---
title: "xmtranslatekey(3)"
name: "xmtranslatekey"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtranslatekey/"
description: "XmTranslateKey – The default keycode-to-keysym translator \"XmTranslateKey\""
---

<p><b>XmTranslateKey</b> – The default keycode-to-keysym translator &quot;XmTranslateKey&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmTranslateKey(
Display *display,
KeyCode keycode,
Modifiers modifiers,
Modifiers *modifiers_return,
KeySym *keysym_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTranslateKey</b> is the default <b>XtKeyProc</b> translation procedure for Motif applications. The function takes a keycode and modifiers and returns the corresponding keysym.</p>
<p><b>XmTranslateKey</b> serves two main purposes: to enable new translators with expanded functionality to get the default Motif keycode-to-keysym translation in addition to whatever they add, and to reinstall the default translator. This function enables keysyms defined by the Motif virtual bindings to be used when an application requires its own XtKeyProc to be installed.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display that the keycode is from</dd> 
<dt><i>keycode</i></dt> 
<dd>Specifies the keycode to translate</dd> 
<dt><i>modifiers</i></dt> 
<dd>Specifies the modifier keys to be applied to the keycode</dd> 
<dt><i>modifiers_return</i></dt> 
<dd>Specifies a mask of the modifier keys actually used to generate the keysym (an AND of <i>modifiers</i> and any default modifiers applied by the currently registered translator)</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Specifies a pointer to the resulting keysym</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p>
