---
title: "xkbgetxlibcontrols(3)"
name: "xkbgetxlibcontrols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetxlibcontrols/"
description: "XkbGetXlibControls – Determines the current state of the Library Controls"
---

<p>XkbGetXlibControls – Determines the current state of the Library Controls</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned int XkbGetXlibControls (Display
    *display);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to X server</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetXlibControls</i> returns the current state of the Library Controls as a bit mask that is an inclusive OR of the control masks from Table 1 for the controls that are enabled. For the optional compose processing controls, the fact that a control is enabled does not imply that it is actually implemented.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Table 1 Library Control Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td>Library Control Mask</td> <td>Value</td> </tr> <tr> <td>XkbLC_ForceLatin1Lookup</td> <td>(1 &lt;&lt; 0)</td> </tr> <tr> <td>XkbLC_ConsumeLookupMods</td> <td>(1 &lt;&lt; 1)</td> </tr> <tr> <td>XkbLC_AlwaysConsumeShiftAndLock</td> <td>(1 &lt;&lt; 2)</td> </tr> <tr> <td>XkbLC_IgnoreNewKeyboards</td> <td>(1 &lt;&lt; 3)</td> </tr> <tr> <td>XkbLC_ConsumeKeysOnComposeFail</td> <td>(1 &lt;&lt; 29)</td> </tr> <tr> <td>XkbLC_ComposeLED</td> <td>(1 &lt;&lt; 30)</td> </tr> <tr> <td>XkbLC_BeepOnComposeFail</td> <td>(1 &lt;&lt; 31)</td> </tr> <tr> <td>XkbLC_AllControls</td> <td>(0xc0000007)</td> </tr>
</table>
