---

title: "idevicescreenshot(1)"
name: "idevicescreenshot"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicescreenshot/"
description: "idevicescreenshot – Gets a screenshot from the connected device."
---

<p> idevicescreenshot &#8211; Gets a screenshot from the connected device.</p>
<h2>SYNOPSIS</h2>
<p> <code>idevicescreenshot</code> [OPTIONS] </p>
<h2>DESCRIPTION</h2>
<p> Gets a screenshot from the connected device. </p>
<p> NOTE: A mounted developer disk image is required on the device, otherwise<br/>
&nbsp;the screenshotr service is not available. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-d, --debug</code></dt>
<dd> enable communication debugging.</dd>
<dt><code>-u, --udid UDID</code></dt>
<dd> target specific device by its 40-digit device UDID.</dd>
<dt><code>-h, --help</code></dt>
<dd> prints usage information </dd>
</dl>
<h2>AUTHOR</h2>
<p> Nikias Bassen </p>
<p> Man page written to conform with Debian by Julien Lavergne. </p>
