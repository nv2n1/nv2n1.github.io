---
title: "xkbnotenamechanges(3)"
name: "xkbnotenamechanges"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbnotenamechanges/"
description: "XkbNoteNameChanges – Note the changed names in a changes structure"
---

<p>XkbNoteNameChanges – Note the changed names in a changes structure</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbNoteNameChanges (XkbNameChangesPtr
    old, XkbNamesNotifyEvent *new,
    unsigned int wanted);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>old</i></dt> 
<dd>XkbNameChanges structure to be updated</dd> 
<dt><i>new</i></dt> 
<dd>event from which changes are to be copied</dd> 
<dt><i>wanted</i></dt> 
<dd>types of names for which changes are to be noted</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When your application receives a XkbNamesNotify event, you can note the changed names in a changes structure using <i>XkbNoteNameChanges.</i></p>
<p>The <i>wanted</i> parameter is the bitwise inclusive OR of the valid names mask bits shown in Table 1. <i>XkbNoteNameChanges</i> copies any changes that are reported in <i>new</i> and specified in <i>wanted</i> into the changes record specified by <i>old.</i></p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="4" style="text-align: center;">Table 1 Symbolic Names Masks</td> </tr> <tr> <td>Mask Bit</td> <td>Value</td> <td>Keyboard</td> <td>Field</td> </tr> <tr style="border-bottom-style: solid;"> <td></td> <td></td> <td>Component</td> </tr> <tr> <td>XkbKeycodesNameMask</td> <td>(1&lt;&lt;0)</td> <td>Xkb-&gt;names</td> <td>keycodes</td> </tr> <tr> <td>XkbGeometryNameMask</td> <td>(1&lt;&lt;1)</td> <td>Xkb-&gt;names</td> <td>geometry</td> </tr> <tr> <td>XkbSymbolsNameMask</td> <td>(1&lt;&lt;2)</td> <td>Xkb-&gt;names</td> <td>symbols</td> </tr> <tr> <td>XkbPhysSymbolsNameMask</td> <td>(1&lt;&lt;3)</td> <td>Xkb-&gt;names</td> <td>phys_symbols</td> </tr> <tr> <td>XkbTypesNameMask</td> <td>(1&lt;&lt;4)</td> <td>Xkb-&gt;names</td> <td>type</td> </tr> <tr> <td>XkbCompatNameMask</td> <td>(1&lt;&lt;5)</td> <td>Xkb-&gt;names</td> <td>compat</td> </tr> <tr> <td>XkbKeyTypeNamesMask</td> <td>(1&lt;&lt;6)</td> <td>Xkb-&gt;map</td> <td>type[*].name</td> </tr> <tr> <td>XkbKTLevelNamesMask</td> <td>(1&lt;&lt;7)</td> <td>Xkb-&gt;map</td> <td>type[*].lvl_names[*]</td> </tr> <tr> <td>XkbIndicatorNamesMask</td> <td>(1&lt;&lt;8)</td> <td>Xkb-&gt;names</td> <td>indicators[*]</td> </tr> <tr> <td>XkbKeyNamesMask</td> <td>(1&lt;&lt;9)</td> <td>Xkb-&gt;names</td> <td>keys[*], num_keys</td> </tr> <tr> <td>XkbKeyAliasesMask</td> <td>(1&lt;&lt;10)</td> <td>Xkb-&gt;names</td> <td>key_aliases[*], num_key_aliases</td> </tr> <tr> <td>XkbVirtualModNamesMask</td> <td>(1&lt;&lt;11)</td> <td>Xkb-&gt;names</td> <td>vmods[*]</td> </tr> <tr> <td>XkbGroupNamesMask</td> <td>(1&lt;&lt;12)</td> <td>Xkb-&gt;names</td> <td>groups[*]</td> </tr> <tr> <td>XkbRGNamesMask</td> <td>(1&lt;&lt;13)</td> <td>Xkb-&gt;names</td> <td>radio_groups[*], num_rg</td> </tr> <tr> <td>XkbComponentNamesMask</td> <td>(0x3f)</td> <td>Xkb-&gt;names</td> <td>keycodes,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>geometry,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>symbols,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>physical symbols,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>types, and</td> </tr> <tr> <td></td> <td></td> <td></td> <td>compatibility map</td> </tr> <tr> <td>XkbAllNamesMask</td> <td>(0x3fff)</td> <td>Xkb-&gt;names</td> <td>all name components</td> </tr>
</table>
