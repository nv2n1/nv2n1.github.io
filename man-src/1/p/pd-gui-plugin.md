---
title: "pd-gui-plugin(1)"
name: "pd-gui-plugin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pd-gui-plugin/"
description: "pd-gui-plugin – enable or disable a Pd GUI plugin"
---

<p>pd-gui-plugin – enable or disable a Pd GUI plugin</p> <h2>DESCRIPTION</h2>
<p>usage: pd-gui-plugin [-h] [-u] [-s] [--pool-dir POOL-DIRECTORY]</p>
<dl> 
<dt>[--install-dir INSTALL-DIRECTORY] [-v]</dt> 
<dd>&lt;command&gt; ...</dd>
</dl>
<p>This is a Debian specific tool that allows you to selectively enable or disable Pd GUI plugins, either for a single user (yourself), or for all users of the system (if you have the administrative privileges to do so).</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>&lt;command&gt;</dd>
</dl>
<dl> 
<dt>enable</dt> 
<dd>enable a plugin</dd> 
<dt>disable</dt> 
<dd>disable a plugin</dd> 
<dt>enabled</dt> 
<dd>list enabled plugins</dd> 
<dt>available</dt> 
<dd>list available plugins</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>per-user operation (e.g. install to ~/.local/lib/pd/extra/)</dd> 
<dt><b>-s</b>, <b>--system</b></dt> 
<dd>site-wide operation (requires supercow powers)</dd> 
<dt><b>--pool-dir</b> POOL-DIRECTORY</dt> 
<dd>alternative directory holding available plugins</dd> 
<dt><b>--install-dir</b> INSTALL-DIRECTORY</dt> 
<dd>alternative directory to install enabled plugins</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
