---

title: "ffado-dice-firmware(1)"
name: "ffado-dice-firmware"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-dice-firmware/"
description: "ffado-dice-firmware – firmware download application for DICE-based devices"
---

<p>ffado-dice-firmware – firmware download application for DICE-based devices</p> <h2>SYNOPSIS</h2>
<pre><code>ffado-dice-firmware [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ffado-dice-firmware</b> permits firmware updates to be made to DICE-based devices under Linux.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display brief usage information and exit</dd> 
<dt><b>-p, --port=NUM</b></dt> 
<dd>Specify use of IEEE1394 port <i>NUM</i></dd> 
<dt><b>-v, --verbose=LEVEL</b></dt> 
<dd>Produce verbose output. The higher the <i>LEVEL</i> the more verbose the messages. The some verbose messages may only be available of FFADO was compiled with debugging enabled.</dd> 
<dt><b>-d, --delete=IMAGENAME</b></dt> 
<dd>Delete image by name.</dd> 
<dt><b>-e, --dump=FILENAME</b></dt> 
<dd>Extract current DICE device flash contents into file <i>FILENAME</i></dd> 
<dt><b>-f, --flash=FILENAME</b></dt> 
<dd>Write firmware file <i>FILENAME</i> to DICE device.</dd> 
<dt><b>-i, --image-info</b></dt> 
<dd>Show detailed information about each image within the firmware on the device.</dd> 
<dt><b>-m, --flash-info</b></dt> 
<dd>Show information about the flash memory on the device.</dd> 
<dt><b>-s, --dice-info</b></dt> 
<dd>Show DICE image vendor and product information.</dd> 
<dt><b>-t, --test OPERATION</b></dt> 
<dd>Invoke a test/debug operation. Possible <i>OPERATIONs</i> are 1 (POKE, write to address) and 2 (PEEK, read from address). Refer to the source code for further information.</dd> 
<dt><b>-n, --node NODE</b></dt> 
<dd>Specify the node to operate on.  </dd>
</dl> <h2>NOTES</h2>
<p>Manipulating firmware can cause your device to stop working. The FFADO project accepts no responsibility if this occurs as a result of using this tool.</p>
