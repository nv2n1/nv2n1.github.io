---
title: "xkbgetmap(3)"
name: "xkbgetmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetmap/"
description: "XkbGetMap – Allocate an XkbDescRec structure and populate it with the server's keyboard client map and server map"
---

<p>XkbGetMap – Allocate an XkbDescRec structure and populate it with the server's keyboard client map and server map</p> <h2>SYNOPSIS</h2>
<pre><code>XkbDescPtr XkbGetMap (Display
    *display, unsigned int which,
    unsigned int device_spec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>which</i></dt> 
<dd>mask selecting subcomponents to populate</dd> 
<dt><i>device_spec</i></dt> 
<dd>device_id, or XkbUseCoreKbd</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides two functions to obtain the keyboard mapping components from the server. The first function, <i>XkbGetMap,</i> allocates an XkbDescRec structure, retrieves mapping components from the server, and stores them in the XkbDescRec structure it just allocated. The second function, <i>XkbGetUpdatedMap,</i> retrieves mapping components from the server and stores them in an XkbDescRec structure that has previously been allocated.</p>
<p>To allocate an XkbDescRec structure and populate it with the server's keyboard client map and server map, use <i>XkbGetMap. XkbGetMap</i> is similar to <i>XkbGetKeyboard,</i> but is used only for obtaining the address of an XkbDescRec structure that is populated with keyboard mapping components. It allows finer control over which substructures of the keyboard mapping components are to be populated. <i>XkbGetKeyboard</i> always returns fully populated components, while <i>XkbGetMap</i> can be instructed to return a partially populated component.</p>
<p>The <i>which mask is a bitwise inclusive OR of the masks defined in Table 14.1. Only</i> those portions of the keyboard server map and the keyboard client maps that are specified in <i>which</i> are allocated and populated.</p>
<p>In addition to allocating and obtaining the server map and the client map, <i>XkbGetMap</i> also sets the <i>device_spec,</i> the <i>min_key_code,</i> and <i>max_key_code</i> fields of the keyboard description.</p>
<p><i>XkbGetMap</i> is synchronous; it queries the server for the desired information, waits for a reply, and then returns. If successful, <i>XkbGetMap</i> returns a pointer to the XkbDescRec structure it allocated. If unsuccessful, <i>XkbGetMap</i> returns NULL. When unsuccessful, one of the following protocol errors is also generated: BadAlloc (unable to allocate the XkbDescRec structure), BadValue (some mask bits in <i>which</i> are undefined), or BadImplementation (a compatible version of the Xkb extension is not available in the server). To free the returned data, use <i>XkbFreeKeyboard.</i></p>
<p>Xkb also provides convenience functions to get partial component definitions from the server. These functions are specified in the &quot;convenience functions&quot; column in Table 1. Refer to the sections listed in the table for more information on these functions.</p>

<table> <tr> <td colspan="5" style="text-align: center;">Table 1 Xkb Mapping Component Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="5" style="text-align: center;">and Convenience Functions</td> </tr> <tr> <td>Mask</td> <td>Value</td> <td>Map</td> <td>Fields</td> <td>Convenience</td> </tr> <tr style="border-bottom-style: solid;"> <td></td> <td></td> <td></td> <td></td> <td>Functions</td> </tr> <tr> <td>XkbKeyTypesMask</td> <td>(1&lt;&lt;0)</td> <td>client</td> <td>types size_types num_types</td> <td>XkbGetKeyTypes XkbResizeKeyType XkbCopyKeyType XkbCopyKeyTypes</td> </tr> <tr> <td>XkbKeySymsMask</td> <td>(1&lt;&lt;1)</td> <td>client</td> <td>syms size_syms num_syms key_sym_map</td> <td>XkbGetKeySyms XkbResizeKeySyms XkbChangeTypesOfKey</td> </tr> <tr> <td>XkbModifierMapMask</td> <td>(1&lt;&lt;2)</td> <td>client</td> <td>modmap</td> <td>XkbGetKeyModifierMap</td> </tr> <tr> <td>XkbExplicitComponentsMask</td> <td>(1&lt;&lt;3)</td> <td>server</td> <td>explicit</td> <td>XkbGetKeyExplicitComponents</td> </tr> <tr> <td>XkbKeyActionsMask</td> <td>(1&lt;&lt;4)</td> <td>server</td> <td>key_acts acts num_acts size_acts</td> <td>XkbGetKeyActions XkbResizeKeyActions</td> </tr> <tr> <td>XkbKeyBehaviorsMask</td> <td>(1&lt;&lt;5)</td> <td>server</td> <td>behaviors</td> <td>XkbGetKeyBehaviors</td> </tr> <tr> <td>XkbVirtualModsMask</td> <td>(1&lt;&lt;6)</td> <td>server</td> <td>vmods</td> <td>XkbGetVirtualMods</td> </tr> <tr> <td>XkbVirtualModMapMask</td> <td>(1&lt;&lt;7)</td> <td>server</td> <td>vmodmap</td> <td>XkbGetVirtualModMap</td> </tr>
</table>

<pre>Xkb defines combinations of these masks for convenience:
   #define XkbResizableInfoMask   (XkbKeyTypesMask)
   #define XkbAllClientInfoMask   (XkbKeyTypesMask | XkbKeySymsMask |
                                   XkbModifierMapMask)
   #define XkbAllServerInfoMask   (XkbExplicitComponentsMask |
                                   XkbKeyActionsMask |
                                   XkbKeyBehaviorsMask |
                                   XkbVirtualModsMask |
                                   XkbVirtualModMapMask)
   #define XkbAllMapComponentsMask XkbAllClientInfoMask |
                                   XkbAllServerInfoMask)
</pre><p>Key types, symbol maps, and actions are all interrelated: changes in one require changes in the others. The convenience functions make it easier to edit these components and handle the interdependencies.</p> <h2>STRUCTURES</h2>
<p>The complete description of an Xkb keyboard is given by an XkbDescRec. The component structures in the XkbDescRec represent the major Xkb components.</p>

<pre>typedef struct {
   struct _XDisplay * display;      /* connection to X server */
   unsigned short     flags;        /* private to Xkb, do not modify */
   unsigned short     device_spec;  /* device of interest */
   KeyCode            min_key_code; /* minimum keycode for device */
   KeyCode            max_key_code; /* maximum keycode for device */
   XkbControlsPtr     ctrls;        /* controls */
   XkbServerMapPtr    server;       /* server keymap */
   XkbClientMapPtr    map;          /* client keymap */
   XkbIndicatorPtr    indicators;   /* indicator map */
   XkbNamesPtr        names;        /* names for all components */
   XkbCompatMapPtr    compat;       /* compatibility map */
   XkbGeometryPtr     geom;         /* physical geometry of keyboard */
} XkbDescRec, *XkbDescPtr;
</pre><p>The <i>display</i> field points to an X display structure. The <i>flags field is private to the library: modifying</i> <i>flags</i> may yield unpredictable results. The <i>device_spec</i> field specifies the device identifier of the keyboard input device, or XkbUseCoreKeyboard, which specifies the core keyboard device. The <i>min_key_code</i> and <i>max_key_code</i> fields specify the least and greatest keycode that can be returned by the keyboard.</p><p>Each structure component has a corresponding mask bit that is used in function calls to indicate that the structure should be manipulated in some manner, such as allocating it or freeing it. These masks and their relationships to the fields in the XkbDescRec are shown in Table 2.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;">Table 2 Mask Bits for XkbDescRec</td> </tr> <tr style="border-bottom-style: solid;"> <td>Mask Bit</td> <td>XkbDescRec Field</td> <td>Value</td> </tr> <tr> <td>XkbControlsMask</td> <td>ctrls</td> <td>(1L&lt;&lt;0)</td> </tr> <tr> <td>XkbServerMapMask</td> <td>server</td> <td>(1L&lt;&lt;1)</td> </tr> <tr> <td>XkbIClientMapMask</td> <td>map</td> <td>(1L&lt;&lt;2)</td> </tr> <tr> <td>XkbIndicatorMapMask</td> <td>indicators</td> <td>(1L&lt;&lt;3)</td> </tr> <tr> <td>XkbNamesMask</td> <td>names</td> <td>(1L&lt;&lt;4)</td> </tr> <tr> <td>XkbCompatMapMask</td> <td>compat</td> <td>(1L&lt;&lt;5)</td> </tr> <tr> <td>XkbGeometryMask</td> <td>geom</td> <td>(1L&lt;&lt;6)</td> </tr> <tr> <td>XkbAllComponentsMask</td> <td>All Fields</td> <td>(0x7f)</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbchangetypesofkey/">XkbChangeTypesOfKey</a></b>(3), <b><a href="/docs/linux/man/3-xkbcopykeytype/">XkbCopyKeyType</a></b>(3), <b><a href="/docs/linux/man/3-xkbcopykeytypes/">XkbCopyKeyTypes</a></b>(3), <b><a href="/docs/linux/man/3-xkbfreeclientmap/">XkbFreeClientMap</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyactions/">XkbGetKeyActions</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeybehaviors/">XkbGetKeyBehaviors</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyboard/">XkbGetKeyboard</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyexplicitcomponents/">XkbGetKeyExplicitComponents</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeymodifiermap/">XkbGetKeyModifierMap</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeysyms/">XkbGetKeySyms</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeytypes/">XkbGetKeyTypes</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetupdatedmap/">XkbGetUpdatedMap</a></b>(3), <b>XkbGetVirtualModMap</b>(3), <b><a href="/docs/linux/man/3-xkbgetvirtualmods/">XkbGetVirtualMods</a></b>(3), <b><a href="/docs/linux/man/3-xkbresizekeyactions/">XkbResizeKeyActions</a></b>(3), <b><a href="/docs/linux/man/3-xkbresizekeysyms/">XkbResizeKeySyms</a></b>(3), <b><a href="/docs/linux/man/3-xkbresizekeytype/">XkbResizeKeyType</a></b>(3)</p>
