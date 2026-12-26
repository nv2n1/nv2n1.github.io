---
title: "xkblatchgroup(3)"
name: "xkblatchgroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkblatchgroup/"
description: "XkbLatchGroup – Latches the keysym group"
---

<p>XkbLatchGroup – Latches the keysym group</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbLatchGroup (Display
    *display, unsigned int device_spec,
    unsigned int group);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>device_spec</i></dt> 
<dd>device ID, or XkbUseCoreKbd</dd> 
<dt><i>group</i></dt> 
<dd>index of the keysym group to latch</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbLatchGroup</i> sends a request to the server to latch the specified <i>group</i> and does not wait for a reply. It returns True if the request was sent and False otherwise.</p>
<p>Reference the keysym group indices with these symbolic constants:</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Table 1 Symbolic Group Names</td> </tr> <tr style="border-bottom-style: solid;"> <td>Symbolic Name</td> <td>Value</td> </tr> <tr> <td>XkbGroup1Index</td> <td>0</td> </tr> <tr> <td>XkbGroup2Index</td> <td>1</td> </tr> <tr> <td>XkbGroup3Index</td> <td>2</td> </tr> <tr> <td>XkbGroup4Index</td> <td>3</td> </tr>
</table> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbLatchGroup</i> function returns True if a request was sent to the server to latch the specified <i>group.</i></dd> 
<dt>False</dt> 
<dd>The <i>XkbLatchGroup</i> function returns False if the request was not sent.    </dd>
</dl>
