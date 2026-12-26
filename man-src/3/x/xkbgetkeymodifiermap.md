---
title: "xkbgetkeymodifiermap(3)"
name: "xkbgetkeymodifiermap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeymodifiermap/"
description: "XkbGetKeyModifierMap – Update the modifier map for one or more of the keys in a keyboard description"
---

<p>XkbGetKeyModifierMap – Update the modifier map for one or more of the keys in a keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetKeyModifierMap (Display
    *dpy, unsigned int first, unsigned
    int num, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>first</i></dt> 
<dd>keycode of first key to get</dd> 
<dt><i>num</i></dt> 
<dd>number of keys for which information is desired</dd> 
<dt><i>xkb</i></dt> 
<dd>keyboard description to update</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>modmap</i> entry of the client map is an array, indexed by keycode, specifying the real modifiers bound to a key. Each entry is a mask composed of a bitwise inclusive OR of the legal real modifiers: ShiftMask, LockMask, ControlMask, Mod1Mask, Mod2Mask, Mod3Mask, Mod4Mask, and Mod5Mask. If a bit is set in a <i>modmap</i> entry, the corresponding key is bound to that modifier.</p>
<p>Pressing or releasing the key bound to a modifier changes the modifier set and unset state. The particular manner in which the modifier set and unset state changes is determined by the behavior and actions assigned to the key.</p>
<p><i>XkbGetKeyModifierMap</i> sends a request to the server for the modifier mappings for <i>num</i> keys starting with the key whose keycode is <i>first.</i> It waits for a reply and places the results in the <i>xkb-&gt;map-&gt;modmap</i> array. If successful, <i>XkbGetKeyModifier</i> returns Success.</p>
<p>If the map component of the <i>xkb</i> parameter has not been allocated, <i>XkbGetKeyModifierMap</i> allocates and initializes it.</p>
<p>If a compatible version of Xkb is not available in the server or the Xkb extension has not been properly initialized, <i>XkbGetKeySyms</i> returns BadAccess. If any allocation errors occur while obtaining the modifier map, <i>XkbGetKeyModifierMap</i> returns BadAlloc.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd>
</dl>
