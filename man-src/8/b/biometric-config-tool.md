---
title: "biometric-config-tool(8)"
name: "biometric-config-tool"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biometric-config-tool/"
description: "biometric-config-tool – Manage and configure biometric authentication services"
---

<p>biometric-config-tool – Manage and configure biometric authentication services</p>
 <h2>SYNOPSIS</h2>
<pre><code>biometric-config-tool [OPTION] BuiltinCommands...</code></pre><h2>DESCRIPTION</h2>
<p><b>biometric-config-tool</b> Manage and configure biometric authentication services.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display help message and exit.  </dd>
</dl> <h2>BuiltinCommands</h2>
<dl> 
<dt>add-driver</dt> 
<dd>Add drivers, usage: biometric-config-tool add-driver [OPTION...] DriverName DriverFilePath</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-f, --force</dt> 
<dd>When there is a driver of the same name, force to override it</dd> 
<dt>-d, --disable</dt> 
<dd>Only add driver and Not enable driver</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool add-driver&quot; help message and exit.</dd>
</dl> <dl> 
<dt>remove-driver</dt> 
<dd>Remove drives, usage: biometric-config-tool remove-driver [OPTION...] Driver1 [Driver2 ...]</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-i, --ignore</dt> 
<dd>Ignore nonexistent drivers</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool remove-driver&quot; help message and exit.</dd>
</dl> <dl> 
<dt>enable-driver</dt> 
<dd>Enable drivers, usage: biometric-config-tool enable-driver [OPTION...] Driver1 [Driver2 ...]</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-i, --ignore</dt> 
<dd>Ignore nonexistent drivers</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool enable-driver&quot; help message and exit.</dd>
</dl> <dl> 
<dt>disable-driver</dt> 
<dd>Disable drivers, usage: biometric-config-tool disable-driver [OPTION...] Driver1 [Driver2 ...]</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-i, --ignore</dt> 
<dd>Ignore nonexistent drivers</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool disable-driver&quot; help message and exit.</dd>
</dl> <dl> 
<dt>set-key</dt> 
<dd>Set the key value of the specified driver, usage: biometric-config-tool set-key [OPTION...] DriverName Key Value</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool set-key&quot; help message and exit.</dd>
</dl> <dl> 
<dt>remove-key</dt> 
<dd>remove the key value of the specified driver, usage: biometric-config-tool remove-key [OPTION...] DriverName Key</dd>
</dl> <dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-i, --ignore</dt> 
<dd>Ignore nonexistent drivers</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-config-tool remove-key&quot; help message and exit.</dd>
</dl>
