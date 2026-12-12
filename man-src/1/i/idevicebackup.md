---

title: "idevicebackup(1)"
name: "idevicebackup"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicebackup/"
description: "idevicebackup – Create or restore backup for devices."
---

<p> idevicebackup &#8211; Create or restore backup for devices.</p>
<h2>SYNOPSIS</h2>
<p> <code>idevicebackup</code> [OPTIONS] CMD [DIRECTORY] </p>
<h2>DESCRIPTION</h2>
<p> Create or restore backup from the current or specified directory. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-u, --udid UDID</code></dt>
<dd> target specific device by its 40-digit device UDID.</dd>
<dt><code>-d, --debug</code></dt>
<dd> enable communication debugging.</dd>
<dt><code>-h, --help</code></dt>
<dd> prints usage information. </dd>
</dl>
<h2>COMMANDS</h2>
<dl>
<dt><code>backup</code></dt>
<dd> saves a device backup into DIRECTORY.</dd>
<dt><code>restore</code></dt>
<dd> restores a device backup from DIRECTORY. </dd>
</dl>
<h2>AUTHORS</h2>
<p> Martin Szulecki </p>
<p> Nikias Bassen </p>
<p> Man page written to conform with Debian by Julien Lavergne. </p>
