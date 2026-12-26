---
title: "isprivatekeypadkey(3)"
name: "isprivatekeypadkey"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isprivatekeypadkey/"
description: "IsCursorKey, IsFunctionKey, IsKeypadKey, IsMiscFunctionKey, IsModifierKey, IsPFKey, IsPrivateKeypadKey – keysym classification macros"
---

<p>IsCursorKey, IsFunctionKey, IsKeypadKey, IsMiscFunctionKey, IsModifierKey, IsPFKey, IsPrivateKeypadKey – keysym classification macros</p> <h2>SYNTAX</h2>
<p>int IsCursorKey(KeySym <i>keysym</i>);</p>
<p>int IsFunctionKey(KeySym <i>keysym</i>);</p>
<p>int IsKeypadKey(KeySym <i>keysym</i>);</p>
<p>int IsMiscFunctionKey(KeySym <i>keysym</i>);</p>
<p>int IsModifierKey(KeySym <i>keysym</i>);</p>
<p>int IsPFKey(KeySym <i>keysym</i>);</p>
<p>int IsPrivateKeypadKey(KeySym <i>keysym</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>keysym</i></dt> 
<dd>Specifies the KeySym that is to be tested.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>IsCursorKey</b> macro returns <b>True</b> if the specified KeySym is a cursor key.</p>
<p>The <b>IsFunctionKey</b> macro returns <b>True</b> if the KeySym is a function key.</p>
<p>The <b>IsKeypadKey</b> macro returns <b>True</b> if the specified KeySym is a keypad key.</p>
<p>The <b>IsMiscFunctionKey</b> macro returns <b>True</b> if the specified KeySym is a miscellaneous function key.</p>
<p>The <b>IsModifierKey</b> macro returns <b>True</b> if the specified KeySym is a modifier key.</p>
<p>The <b>IsPFKey</b> macro returns <b>True</b> if the specified KeySym is a PF key.</p>
<p>The <b>IsPrivateKeypadKey</b> macro returns <b>True</b> if the specified KeySym is a vendor-private keypad key.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbkeytypesforcoresymbols/">XkbKeyTypesForCoreSymbols</a></b>(3), <b><a href="/docs/linux/man/3-allplanes/">AllPlanes</a></b>(3), <b><a href="/docs/linux/man/3-blackpixelofscreen/">BlackPixelOfScreen</a></b>(3), <b><a href="/docs/linux/man/3-imagebyteorder/">ImageByteOrder</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
