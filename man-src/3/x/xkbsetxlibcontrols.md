---
title: "xkbsetxlibcontrols(3)"
name: "xkbsetxlibcontrols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsetxlibcontrols/"
description: "XkbSetXlibControls – Changes the state of the Library Controls"
---

<p>XkbSetXlibControls – Changes the state of the Library Controls</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned int XkbSetXlibControls (Display
    *display, unsigned long
    bits_to_change, unsigned long
    values_for_bits);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd> 
<dt><i>bits_to_change</i></dt> 
<dd>selects controls to be modified</dd> 
<dt><i>values_for_bits</i></dt> 
<dd>turns selected controls on (1) or off (0)</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbSetXlibControls</i> modifies the state of the controls selected by <i>bits_to_change;</i> only the controls selected by <i>bits_to_change</i> are modified. If the bit corresponding to a control is on in <i>bits_to_change</i> and also on in <i>values_for_bits,</i> the control is enabled. If the bit corresponding to a control is on in <i>bits_to_change</i> but off in <i>values_for_bits,</i> the control is disabled. <i>bits_to_change</i> should be an inclusive OR of bits from Table 1.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Table 1 Library Control Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td>Library Control Mask</td> <td>Value</td> </tr> <tr> <td>XkbLC_ForceLatin1Lookup</td> <td>(1 &lt;&lt; 0)</td> </tr> <tr> <td>XkbLC_ConsumeLookupMods</td> <td>(1 &lt;&lt; 1)</td> </tr> <tr> <td>XkbLC_AlwaysConsumeShiftAndLock</td> <td>(1 &lt;&lt; 2)</td> </tr> <tr> <td>XkbLC_IgnoreNewKeyboards</td> <td>(1 &lt;&lt; 3)</td> </tr> <tr> <td>XkbLC_ConsumeKeysOnComposeFail</td> <td>(1 &lt;&lt; 29)</td> </tr> <tr> <td>XkbLC_ComposeLED</td> <td>(1 &lt;&lt; 30)</td> </tr> <tr> <td>XkbLC_BeepOnComposeFail</td> <td>(1 &lt;&lt; 31)</td> </tr> <tr> <td>XkbLC_AllControls</td> <td>(0xc0000007)</td> </tr>
</table> <h2>RETURN VALUES</h2>
<dl> 
<dt>(1 &lt;&lt; 0)</dt> 
<dd>XkbLC_ForceLatin1Lookup</dd> 
<dt>(1 &lt;&lt; 1)</dt> 
<dd>XkbLC_ConsumeLookupMods</dd> 
<dt>(1 &lt;&lt; 2)</dt> 
<dd>XkbLC_AlwaysConsumeShiftAndLock</dd> 
<dt>(1 &lt;&lt; 3)</dt> 
<dd>XkbLC_IgnoreNewKeyboards</dd> 
<dt>(1 &lt;&lt; 29)</dt> 
<dd>XkbLC_ConsumeKeysOnComposeFail</dd> 
<dt>(1 &lt;&lt; 30)</dt> 
<dd>XkbLC_ComposeLED</dd> 
<dt>(1 &lt;&lt; 31)</dt> 
<dd>XkbLC_BeepOnComposeFail</dd> 
<dt>(0xc0000007)</dt> 
<dd>XkbLC_AllControls  </dd>
</dl>
