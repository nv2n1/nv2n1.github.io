---

title: "ffado-fireworks-downloader(1)"
name: "ffado-fireworks-downloader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-fireworks-downloader/"
description: "ffado-fireworks-downloader – firmware download application for Echo Fireworks devices"
---

<p>ffado-fireworks-downloader – firmware download application for Echo Fireworks devices</p> <h2>SYNOPSIS</h2>
<pre><code>ffado-fireworks-downloader [OPTION...] OPERATION</code></pre><h2>DESCRIPTION</h2>
<p><b>ffado-bridgeco-downloader</b> permits firmware updates to be made to Echo Fireworks devices under Linux. <i>OPERATION</i> describes the action to be carried out. An <i>OPERATION</i> comprises one of the following keywords and any arguments required by that keyword.</p>
<dl> 
<dt><b>list</b></dt> 
<dd>List devices on the FireWire bus.</dd> 
<dt><b>display</b></dt> 
<dd>Display information about a device and its firmware.</dd> 
<dt><b>upload FILE</b></dt> 
<dd>Upload the firmware contained in <i>FILE</i> to the device</dd> 
<dt><b>download FILE START_ADDR LEN</b></dt> 
<dd>Download the flash contents from the device. <i>LEN</i> bytes will be downloaded starting at <i>START_ADDR</i> and written to the file <i>FILE</i></dd> 
<dt><b>verify FILE</b></dt> 
<dd>Verify that the firmware contained in the device corresponds to the one in <i>FILE</i></dd> 
<dt><b>session_display</b></dt> 
<dd>Show information about the session on the device.</dd> 
<dt><b>session_info FILE</b></dt> 
<dd>Show information about the device session stored in <i>FILE</i></dd> 
<dt><b>session_download FILE</b></dt> 
<dd>Download the session content from the device into <i>FILE</i></dd> 
<dt><b>session_upload FILE</b></dt> 
<dd>Upload the session from <i>FILE</i> to the device.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display brief usage information and exit</dd> 
<dt><b>-p, --port=NUM</b></dt> 
<dd>Specify use of IEEE1394 port <i>NUM</i></dd> 
<dt><b>-v, --verbose=LEVEL</b></dt> 
<dd>Produce verbose output. The higher the <i>LEVEL</i> the more verbose the messages. The some verbose messages may only be available of FFADO was compiled with debugging enabled.</dd> 
<dt><b>-g, --guid=GUID</b></dt> 
<dd>Specify the GUID of the device to interact with. If this is not specified an attempt will be made to automatically detect a suitable device.</dd> 
<dt><b>-m, --magic=MAGIC</b></dt> 
<dd>A magic number you have to obtain before this program will work. Specifying it on the command line means that you accept the risks which come with this tool. The magic number can be obtained in the source code.  </dd>
</dl> <h2>NOTES</h2>
<p>Manipulating firmware can cause your device to stop working. The FFADO project accepts no responsibility if this occurs as a result of using this tool.</p>
