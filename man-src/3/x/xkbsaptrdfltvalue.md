---
title: "xkbsaptrdfltvalue(3)"
name: "xkbsaptrdfltvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsaptrdfltvalue/"
description: "XkbSAPtrDfltValue – Returns the valueXXX field of act converted to a signed int"
---

<p>XkbSAPtrDfltValue – Returns the valueXXX field of act converted to a signed int</p> <h2>SYNOPSIS</h2>
<pre><code>int XkbSAPtrDfltValue (XkbAction
    act);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>act</i></dt> 
<dd>action from which to extract group</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Actions associated with the XkbPtrDfltAction structure change the mk_dflt_btn attribute of the MouseKeys control.</p>
<p>If the MouseKeys control is not enabled, KeyPress and KeyRelease events are treated as though the action is XkbSA_NoAction. Otherwise, this action changes the <i>mk_dflt_btn</i> attribute of the MouseKeys control.</p>
<p>The <i>type</i> field of the XkbPtrDfltAction structure should always be XkbSA_SetPtrDflt.</p>
<p>The <i>flags</i> field is composed of the bitwise inclusive OR of the values shown in Table 1 (currently there is only one value defined).</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Table 1 Pointer Default Flags</td> </tr> <tr style="border-bottom-style: solid;"> <td>Flag</td> <td>Meaning</td> </tr> <tr> <td>XkbSA_DfltBtnAbsolute</td> <td>If set, the value field represents an absolute pointer button. Otherwise, the value field represents the amount to be added to the current default button.</td> </tr>
</table>
<p>The <i>affect</i> field specifies what changes as a result of this action. The only valid value for the <i>affect</i> field is XkbSA_AffectDfltBtn.</p>
<p>The <i>valueXXX</i> field is a signed character that represents the new button value for the <i>mk_dflt_btn</i> attribute of the MouseKeys control. If XkbSA_DfltBtnAbsolute is set in <i>flags, valueXXX</i> specifies the button to be used; otherwise, <i>valueXXX</i> specifies the amount to be added to the current default button. In either case, illegal button choices are wrapped back around into range. Xkb provides macros, to convert between the integer and signed character values in XkbPtrDfltAction structures.</p>
<p><i>XkbSAPtrDfltValue</i> returns the <i>valueXXX</i> field of <i>act</i> converted to a signed int.</p> <h2>STRUCTURES</h2>
<pre>    typedef struct _XkbPtrDfltAction {
        unsigned char    type;      /* XkbSA_SetPtrDflt */
        unsigned char    flags;     /* controls the pointer button number */
        unsigned char    affect;    /* XkbSA_AffectDfltBtn */
        char             valueXXX;  /* new default button member */
    } XkbPtrDfltAction;
</pre>
