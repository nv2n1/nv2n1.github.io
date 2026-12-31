---

title: "idevicescreenshot(1)"
name: "idevicescreenshot"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicescreenshot/"
description: "idevicescreenshot – Gets a screenshot from the connected device."
---

<p>idevicescreenshot – Gets a screenshot from the connected device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicescreenshot [OPTIONS] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Gets a screenshot from the connected device.</p>
<p>The screenshot is saved as a TIFF image with the given FILE name, where the default name is &quot;screenshot-DATE.tiff&quot;, e.g.: ./screenshot-2013-12-31-23-59-59.tiff</p>
<p>NOTE: A mounted developer disk image is required on the device, otherwise the screenshotr service is not available.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Nikias Bassen</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
