---

title: "idevicecrashreport(1)"
name: "idevicecrashreport"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicecrashreport/"
description: "idevicecrashreport – Retrieve crash reports from a device."
---

<p> idevicecrashreport &#8211; Retrieve crash reports from a device.</p>
<h2>SYNOPSIS</h2>
<p> <code>idevicecrashreport</code> [OPTIONS] DIRECTORY </p>
<h2>DESCRIPTION</h2>
<p> Simple utility to move crash reports from a device to a local directory. </p>
<p> The utility outputs lines prefixed with either &quot;Link:&quot;, &quot;Copy:&quot; or &quot;Move:&quot; depending on whether a symlink was created, a file was copied or moved from the device to the target DIRECTORY. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-e, --extract</code></dt>
<dd> extract raw crash report into separate &#8216;.crash&#8217; files.</dd>
<dt><code>-k, --keep</code></dt>
<dd> copy but do not remove crash reports from device.</dd>
<dt><code>-d, --debug</code></dt>
<dd> enable communication debugging.</dd>
<dt><code>-u, --udid UDID</code></dt>
<dd> target specific device by its 40-digit device UDID.</dd>
<dt><code>-h, --help</code></dt>
<dd> prints usage information. </dd>
</dl>
<h2>AUTHOR</h2>
<p> Martin Szulecki </p>
<p> Nikias Bassen </p>
