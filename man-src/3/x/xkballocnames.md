---
title: "xkballocnames(3)"
name: "xkballocnames"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocnames/"
description: "XkbAllocNames – Allocate symbolic names structures"
---

<p>XkbAllocNames – Allocate symbolic names structures</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocNames (XkbDescPtr
    xkb, unsigned int which, int
    num_rg, int num_key_aliases);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description for which names are to be allocated</dd> 
<dt><i>which</i></dt> 
<dd>mask of names to be allocated</dd> 
<dt><i>num_rg</i></dt> 
<dd>total number of radio group names needed</dd> 
<dt><i>num_key_aliases</i></dt> 
<dd>total number of key aliases needed</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Most applications do not need to directly allocate symbolic names structures. Do not allocate a names structure directly using <i>malloc</i> or <i>Xmalloc</i> if your application changes the number of key aliases or radio groups or constructs a symbolic names structure without loading the necessary components from the X server. Instead use <i>XkbAllocNames.</i></p>
<p><i>XkbAllocNames</i> can return BadAlloc, BadMatch, and BadValue errors. The <i>which</i> parameter is the bitwise inclusive OR of the valid names mask bits defined in Table 1.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="4" style="text-align: center;">Table 1 Symbolic Names Masks</td> </tr> <tr> <td>Mask Bit</td> <td>Value</td> <td>Keyboard</td> <td>Field</td> </tr> <tr style="border-bottom-style: solid;"> <td></td> <td></td> <td>Component</td> </tr> <tr> <td>XkbKeycodesNameMask</td> <td>(1&lt;&lt;0)</td> <td>Xkb-&gt;names</td> <td>keycodes</td> </tr> <tr> <td>XkbGeometryNameMask</td> <td>(1&lt;&lt;1)</td> <td>Xkb-&gt;names</td> <td>geometry</td> </tr> <tr> <td>XkbSymbolsNameMask</td> <td>(1&lt;&lt;2)</td> <td>Xkb-&gt;names</td> <td>symbols</td> </tr> <tr> <td>XkbPhysSymbolsNameMask</td> <td>(1&lt;&lt;3)</td> <td>Xkb-&gt;names</td> <td>phys_symbols</td> </tr> <tr> <td>XkbTypesNameMask</td> <td>(1&lt;&lt;4)</td> <td>Xkb-&gt;names</td> <td>type</td> </tr> <tr> <td>XkbCompatNameMask</td> <td>(1&lt;&lt;5)</td> <td>Xkb-&gt;names</td> <td>compat</td> </tr> <tr> <td>XkbKeyTypeNamesMask</td> <td>(1&lt;&lt;6)</td> <td>Xkb-&gt;map</td> <td>type[*].name</td> </tr> <tr> <td>XkbKTLevelNamesMask</td> <td>(1&lt;&lt;7)</td> <td>Xkb-&gt;map</td> <td>type[*].lvl_names[*]</td> </tr> <tr> <td>XkbIndicatorNamesMask</td> <td>(1&lt;&lt;8)</td> <td>Xkb-&gt;names</td> <td>indicators[*]</td> </tr> <tr> <td>XkbKeyNamesMask</td> <td>(1&lt;&lt;9)</td> <td>Xkb-&gt;names</td> <td>keys[*], num_keys</td> </tr> <tr> <td>XkbKeyAliasesMask</td> <td>(1&lt;&lt;10)</td> <td>Xkb-&gt;names</td> <td>key_aliases[*], num_key_aliases</td> </tr> <tr> <td>XkbVirtualModNamesMask</td> <td>(1&lt;&lt;11)</td> <td>Xkb-&gt;names</td> <td>vmods[*]</td> </tr> <tr> <td>XkbGroupNamesMask</td> <td>(1&lt;&lt;12)</td> <td>Xkb-&gt;names</td> <td>groups[*]</td> </tr> <tr> <td>XkbRGNamesMask</td> <td>(1&lt;&lt;13)</td> <td>Xkb-&gt;names</td> <td>radio_groups[*], num_rg</td> </tr> <tr> <td>XkbComponentNamesMask</td> <td>(0x3f)</td> <td>Xkb-&gt;names</td> <td>keycodes,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>geometry,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>symbols,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>physical symbols,</td> </tr> <tr> <td></td> <td></td> <td></td> <td>types, and</td> </tr> <tr> <td></td> <td></td> <td></td> <td>compatibility map</td> </tr> <tr> <td>XkbAllNamesMask</td> <td>(0x3fff)</td> <td>Xkb-&gt;names</td> <td>all name components</td> </tr>
</table>
<p>Do not free symbolic names structures directly using <i>free</i> or <i>XFree.</i> Use <i>XkbFreeNames</i> instead.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbfreenames/">XkbFreeNames</a></b>(3)</p>
