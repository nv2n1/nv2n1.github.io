---

title: "ffado-bridgeco-downloader(1)"
name: "ffado-bridgeco-downloader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-bridgeco-downloader/"
description: "ffado-bridgeco-downloader – firmware download application for BridgeCo devices"
---

<p>ffado-bridgeco-downloader – firmware download application for BridgeCo devices</p> <h2>SYNOPSIS</h2>
<pre><code>ffado-bridgeco-downloader [OPTION...] OPERATION</code></pre><h2>DESCRIPTION</h2>
<p><b>ffado-bridgeco-downloader</b> permits firmware updates to be made to BridgeCo (aka BeBoB) devices under Linux. <i>OPERATION</i> describes the action to be carried out. An <i>OPERATION</i> is introduced with the GUID of the device to operate on. This is followed by one of the following keywords and any arguments required by that keyword.</p>
<dl> 
<dt><b>display</b></dt> 
<dd>Display information about the interface</dd> 
<dt><b>setguid NEW_GUID</b></dt> 
<dd>Set the device's GUID to <i>NEW_GUID</i></dd> 
<dt><b>firmware FILE</b></dt> 
<dd>Download the firmware file <i>FILE</i> to the device.</dd> 
<dt><b>cne FILE</b></dt> 
<dd>Download the CnE file <i>FILE</i> to the device.</dd> 
<dt><b>bcd FILE</b></dt> 
<dd>Parse the BeBoB BCD file <i>FILE</i> and display information about the contents.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help, --usage</b></dt> 
<dd>Display brief usage information and exit</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show the program version and exit</dd> 
<dt><b>-p, --port=NUM</b></dt> 
<dd>Specify use of IEEE1394 port <i>NUM</i></dd> 
<dt><b>-v, --verbose=LEVEL</b></dt> 
<dd>Produce verbose output. The higher the <i>LEVEL</i> the more verbose the messages. The some verbose messages may only be available of FFADO was compiled with debugging enabled.</dd> 
<dt><b>-b, --noboot</b></dt> 
<dd>Do not start the bootloader. Use this if the bootloader is already running.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force firmware download in the event the program doesn't think it's a good idea. Use with caution.</dd> 
<dt><b>-m, --magic=MAGIC</b></dt> 
<dd>A magic number you have to obtain before this program will work. Specifying it on the command line means that you accept the risks which come with this tool. The magic number can be obtained in the source code.  </dd>
</dl> <h2>NOTES</h2>
<p>Manipulating firmware can cause your device to stop working. The FFADO project accepts no responsibility if this occurs as a result of using this tool.</p>
