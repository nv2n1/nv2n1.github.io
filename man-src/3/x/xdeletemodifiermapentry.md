---
title: "xdeletemodifiermapentry(3)"
name: "xdeletemodifiermapentry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdeletemodifiermapentry/"
description: "XChangeKeyboardMapping, XGetKeyboardMapping, XDisplayKeycodes, XSetModifierMapping, XGetModifierMapping, XNewModifiermap, XInsertModifiermapEntry, XDeleteModifiermapEntry, XFreeModifiermap, XModifierKeymap – manipulate keyboard encoding and keyboard encoding structure"
---

<p>XChangeKeyboardMapping, XGetKeyboardMapping, XDisplayKeycodes, XSetModifierMapping, XGetModifierMapping, XNewModifiermap, XInsertModifiermapEntry, XDeleteModifiermapEntry, XFreeModifiermap, XModifierKeymap - manipulate keyboard encoding and keyboard encoding structure</p> <h2>SYNTAX</h2>
<p>int XChangeKeyboardMapping(Display *<i>display</i>, int <i>first_keycode</i>, int <i>keysyms_per_keycode</i>, KeySym *<i>keysyms</i>, int <i>num_codes</i>);</p>
<p>KeySym *XGetKeyboardMapping(Display *<i>display</i>, KeyCode <i>first_keycode</i>, int <i>keycode_count</i>, int *<i>keysyms_per_keycode_return</i>);</p>
<p>int XDisplayKeycodes(Display *<i>display</i>, int *<i>min_keycodes_return</i>, int *<i>max_keycodes_return</i>);</p>
<p>int XSetModifierMapping(Display *<i>display</i>, XModifierKeymap *<i>modmap</i>);</p>
<p>XModifierKeymap *XGetModifierMapping(Display *<i>display</i>);</p>
<p>XModifierKeymap *XNewModifiermap(int <i>max_keys_per_mod</i>);</p>
<p>XModifierKeymap *XInsertModifiermapEntry(XModifierKeymap *<i>modmap</i>, KeyCode <i>keycode_entry</i>, int <i>modifier</i>);</p>
<p>XModifierKeymap *XDeleteModifiermapEntry(XModifierKeymap *<i>modmap</i>, KeyCode <i>keycode_entry</i>, int <i>modifier</i>);</p>
<p>int XFreeModifiermap(XModifierKeymap *<i>modmap</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>first_keycode</i></dt> 
<dd>Specifies the first KeyCode that is to be changed or returned.</dd> 
<dt><i>keycode_count</i></dt> 
<dd>Specifies the number of KeyCodes that are to be returned.</dd> 
<dt><i>keycode_entry</i></dt> 
<dd>Specifies the KeyCode.</dd> 
<dt><i>keysyms</i></dt> 
<dd>Specifies an array of KeySyms.</dd> 
<dt><i>keysyms_per_keycode</i></dt> 
<dd>Specifies the number of KeySyms per KeyCode.</dd> 
<dt><i>keysyms_per_keycode_return</i></dt> 
<dd>Returns the number of KeySyms per KeyCode.</dd> 
<dt><i>max_keys_per_mod</i></dt> 
<dd>Specifies the number of KeyCode entries preallocated to the modifiers in the map.</dd> 
<dt><i>max_keycodes_return</i></dt> 
<dd>Returns the maximum number of KeyCodes.</dd> 
<dt><i>min_keycodes_return</i></dt> 
<dd>Returns the minimum number of KeyCodes.</dd> 
<dt><i>modifier</i></dt> 
<dd>Specifies the modifier.</dd> 
<dt><i>modmap</i></dt> 
<dd>Specifies the <b>XModifierKeymap</b> structure.</dd> 
<dt><i>num_codes</i></dt> 
<dd>Specifies the number of KeyCodes that are to be changed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XChangeKeyboardMapping</b> function defines the symbols for the specified number of KeyCodes starting with first_keycode. The symbols for KeyCodes outside this range remain unchanged. The number of elements in keysyms must be:</p>

<pre>num_codes * keysyms_per_keycode
</pre>
<p>The specified first_keycode must be greater than or equal to min_keycode returned by <b>XDisplayKeycodes</b>, or a <b>BadValue</b> error results. In addition, the following expression must be less than or equal to max_keycode as returned by <b>XDisplayKeycodes</b>, or a <b>BadValue</b> error results:</p>

<pre>first_keycode + num_codes - 1
</pre>
<p>KeySym number N, counting from zero, for KeyCode K has the following index in keysyms, counting from zero:</p>

<pre>(K - first_keycode) * keysyms_per_keycode + N
</pre>
<p>The specified keysyms_per_keycode can be chosen arbitrarily by the client to be large enough to hold all desired symbols. A special KeySym value of <b>NoSymbol</b> should be used to fill in unused elements for individual KeyCodes. It is legal for <b>NoSymbol</b> to appear in nontrailing positions of the effective list for a KeyCode. <b>XChangeKeyboardMapping</b> generates a <b>MappingNotify</b> event.</p>
<p>There is no requirement that the X server interpret this mapping. It is merely stored for reading and writing by clients.</p>
<p><b>XChangeKeyboardMapping</b> can generate <b>BadAlloc</b> and <b>BadValue</b> errors.</p>
<p>The <b>XGetKeyboardMapping</b> function returns the symbols for the specified number of KeyCodes starting with first_keycode. The value specified in first_keycode must be greater than or equal to min_keycode as returned by <b>XDisplayKeycodes</b>, or a <b>BadValue</b> error results. In addition, the following expression must be less than or equal to max_keycode as returned by <b>XDisplayKeycodes</b>:</p>

<pre>first_keycode + keycode_count - 1
</pre>
<p>If this is not the case, a <b>BadValue</b> error results. The number of elements in the KeySyms list is:</p>

<pre>keycode_count * keysyms_per_keycode_return
</pre>
<p>KeySym number N, counting from zero, for KeyCode K has the following index in the list, counting from zero:</p>
<pre>(K - first_code) * keysyms_per_code_return + N
</pre>
<p>The X server arbitrarily chooses the keysyms_per_keycode_return value to be large enough to report all requested symbols. A special KeySym value of <b>NoSymbol</b> is used to fill in unused elements for individual KeyCodes. To free the storage returned by <b>XGetKeyboardMapping</b>, use <b>XFree</b>.</p>
<p><b>XGetKeyboardMapping</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XDisplayKeycodes</b> function returns the min-keycodes and max-keycodes supported by the specified display. The minimum number of KeyCodes returned is never less than 8, and the maximum number of KeyCodes returned is never greater than 255. Not all KeyCodes in this range are required to have corresponding keys.</p>
<p>The <b>XSetModifierMapping</b> function specifies the KeyCodes of the keys (if any) that are to be used as modifiers. If it succeeds, the X server generates a <b>MappingNotify</b> event, and <b>XSetModifierMapping</b> returns <b>MappingSuccess</b>. X permits at most 8 modifier keys. If more than 8 are specified in the <b>XModifierKeymap</b> structure, a <b>BadLength</b> error results.</p>
<p>The modifiermap member of the <b>XModifierKeymap</b> structure contains 8 sets of max_keypermod KeyCodes, one for each modifier in the order <b>Shift</b>, <b>Lock</b>, <b>Control</b>, <b>Mod1</b>, <b>Mod2</b>, <b>Mod3</b>, <b>Mod4</b>, and <b>Mod5</b>. Only nonzero KeyCodes have meaning in each set, and zero KeyCodes are ignored. In addition, all of the nonzero KeyCodes must be in the range specified by min_keycode and max_keycode in the <b>Display</b> structure, or a <b>BadValue</b> error results.</p>
<p>An X server can impose restrictions on how modifiers can be changed, for example, if certain keys do not generate up transitions in hardware, if auto-repeat cannot be disabled on certain keys, or if multiple modifier keys are not supported. If some such restriction is violated, the status reply is <b>MappingFailed</b>, and none of the modifiers are changed. If the new KeyCodes specified for a modifier differ from those currently defined and any (current or new) keys for that modifier are in the logically down state, <b>XSetModifierMapping</b> returns <b>MappingBusy</b>, and none of the modifiers is changed.</p>
<p><b>XSetModifierMapping</b> can generate <b>BadAlloc</b> and <b>BadValue</b> errors.</p>
<p>The <b>XGetModifierMapping</b> function returns a pointer to a newly created <b>XModifierKeymap</b> structure that contains the keys being used as modifiers. The structure should be freed after use by calling <b>XFreeModifiermap</b>. If only zero values appear in the set for any modifier, that modifier is disabled.</p>
<p>The <b>XNewModifiermap</b> function returns a pointer to <b>XModifierKeymap</b> structure for later use.</p>
<p>The <b>XInsertModifiermapEntry</b> function adds the specified KeyCode to the set that controls the specified modifier and returns the resulting <b>XModifierKeymap</b> structure (expanded as needed).</p>
<p>The <b>XDeleteModifiermapEntry</b> function deletes the specified KeyCode from the set that controls the specified modifier and returns a pointer to the resulting <b>XModifierKeymap</b> structure.</p>
<p>The <b>XFreeModifiermap</b> function frees the specified <b>XModifierKeymap</b> structure.</p> <h2>STRUCTURES</h2>
<p>The <b>XModifierKeymap</b> structure contains:</p>

<pre>typedef struct {
        int max_keypermod;      /* This server's max number of keys per modifier */
        KeyCode *modifiermap;   /* An 8 by max_keypermod array of the modifiers */
} XModifierKeymap;
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetmap/">XkbGetMap</a></b>(3), <b><a href="/docs/linux/man/3-xsetpointermapping/">XSetPointerMapping</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
