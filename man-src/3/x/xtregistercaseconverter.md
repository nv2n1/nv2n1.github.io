---
title: "xtregistercaseconverter(3)"
name: "xtregistercaseconverter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtregistercaseconverter/"
description: "XtSetKeyTranslator, XtTranslateKeycode, XtRegisterCaseConverter, XtConvertCase – convert KeySym to KeyCodes"
---

<p>XtSetKeyTranslator, XtTranslateKeycode, XtRegisterCaseConverter, XtConvertCase – convert KeySym to KeyCodes</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetKeyTranslator(Display *<i>display</i>, XtKeyProc <i>proc</i>);</p>
<p>void XtTranslateKeycode(Display *<i>display</i>, KeyCode <i>keycode</i>, Modifiers <i>modifiers</i>, Modifiers *<i>modifiers_return</i>, KeySym *<i>keysym_return</i>);</p>
<p>void XtRegisterCaseConverter(Display *<i>display</i>, XtCaseProc <i>proc</i>, KeySym <i>start</i>, KeySym <i>stop</i>);</p>
<p>void XtConvertCase(Display *<i>display</i>, KeySym <i>keysym</i>, KeySym *<i>lower_return</i>, KeySym *<i>upper_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display.</dd> 
<dt><i>keycode</i></dt> 
<dd>Specifies the KeyCode to translate.</dd> 
<dt><i>keysym</i></dt> 
<dd>Specifies the KeySym to convert.</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Returns the resulting KeySym.</dd> 
<dt><i>lower_return</i></dt> 
<dd>Returns the lowercase equivalent of the KeySym.</dd> 
<dt><i>upper_return</i></dt> 
<dd>Returns the uppercase equivalent of the KeySym.</dd> 
<dt><i>modifiers</i></dt> 
<dd>Specifies the modifiers to the KeyCode.</dd> 
<dt><i>modifiers_return</i></dt> 
<dd>Returns a mask that indicates the modifiers actually used to generate the KeySym.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to perform key translations or conversions.</dd> 
<dt><i>start</i></dt> 
<dd>Specifies the first KeySym for which this converter is valid.</dd> 
<dt><i>stop</i></dt> 
<dd>Specifies the last KeySym for which this converter is valid.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtSetKeyTranslator</b> function sets the specified procedure as the current key translator. The default translator is <b>XtTranslateKey</b>, an <b>XtKeyProc</b> that uses Shift and Lock modifiers with the interpretations defined by the core protocol. It is provided so that new translators can call it to get default KeyCode-to-KeySym translations and so that the default translator can be reinstalled.</p>
<p>The <b>XtTranslateKeycode</b> function passes the specified arguments directly to the currently registered KeyCode to KeySym translator.</p>
<p>The <b>XtRegisterCaseConverter</b> registers the specified case converter. The start and stop arguments provide the inclusive range of KeySyms for which this converter is to be called. The new converter overrides any previous converters for KeySyms in that range. No interface exists to remove converters; you need to register an identity converter. When a new converter is registered, the Intrinsics refreshes the keyboard state if necessary. The default converter understands case conversion for all KeySyms defined in the core protocol.</p>
<p>The <b>XtConvertCase</b> function calls the appropriate converter and returns the results. A user-supplied <b>XtKeyProc</b> may need to use this function.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
