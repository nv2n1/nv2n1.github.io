---
title: "xkbtranslatekeycode(3)"
name: "xkbtranslatekeycode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbtranslatekeycode/"
description: "XkbTranslateKeyCode – Translate a keycode to a key symbol and modifiers"
---

<p>XkbTranslateKeyCode – Translate a keycode to a key symbol and modifiers</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbTranslateKeyCode (XkbDescPtr
    xkb, KeyCode key, unsigned int
    mods, unsigned int *mods_rtrn,
    KeySym *keysym_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description to use for translation</dd> 
<dt><i>key</i></dt> 
<dd>keycode to translate</dd> 
<dt><i>mods</i></dt> 
<dd>modifiers to apply when translating key</dd> 
<dt><i>mods_rtrn</i></dt> 
<dd>backfilled with consumed modifiers</dd> 
<dt><i>keysym_rtrn</i></dt> 
<dd>keysym resulting from translation</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>mods_rtrn</i> is backfilled with the modifiers consumed by the translation process. <i>mods</i> is a bitwise inclusive OR of the legal modifier masks: ShiftMask, LockMask, ControlMask, Mod1Mask, Mod2Mask, Mod3Mask, Mod4Mask, Mod5Mask.The AlwaysConsumeShiftAndLock library control (see below), if enabled, causes <i>XkbTranslateKeyCode</i> to consume shift and lock. <i>XkbTranslateKeyCode</i> returns True if the translation resulted in a keysym, and False if it resulted in NoSymbol.</p>
<p>The AlwaysConsumeShiftAndLock control, if enabled, forces <i>XLookupString</i> to consume the Shift and Lock modifiers when processing all keys, even if the definition for the key type does not specify these modifiers. The AlwaysConsumeShiftAndLock control is unset by default.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xlookupstring/">XLookupString</a></b>(3)</p>
