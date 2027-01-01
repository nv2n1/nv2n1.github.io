---
title: "grok-pi-piper(1)"
name: "grok-pi-piper"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grok-pi-piper/"
description: "GROK-PI-PIPER – Hook script for piping new messages from public-inbox repos"
---

<p>GROK-PI-PIPER - Hook script for piping new messages from public-inbox repos</p> <h2>SYNOPSIS</h2>
<pre><code>grok-pi-piper [-h] [-v] [-d] -c CONFIG [-l PIPELAST] [--version] repo</code></pre><h2>DESCRIPTION</h2>
<p>This is a ready-made hook script that can be called from pull.post_update_hook when mirroring public-inbox repositories. It will pipe all newly received messages to arbitrary commands defined in the config file. The simplest configuration for lore.kernel.org is:</p> 
<pre>~/.config/pi-piper.conf
-----------------------
[DEFAULT]
pipe = /usr/bin/procmail
# Prune successfully processed messages
shallow = yes
~/.procmailrc
-------------
DEFAULT=$HOME/Maildir/
# Don't deliver cross-posted duplicates
:0 Wh: .msgid.lock
| formail -D 8192 .msgid.cache
~/.config/lore.conf
-------------------
[core]
toplevel = ~/.local/share/grokmirror/lore
log = ${toplevel}/grokmirror.log
[remote]
site = https://lore.kernel.org
manifest = https://lore.kernel.org/manifest.js.gz
[pull]
post_update_hook = ~/.local/bin/grok-pi-piper -c ~/.config/pi-piper.conf
include = /list-you-want/*
          /another-list/*
</pre>
<p>It assumes that grokmirror was installed from pip. If you installed it via some other means, please check the path for the grok-pi-piper script.</p>
<p>Note, that initial clone may take a long time, even if you set shallow=yes.</p>
<p>See pi-piper.conf for other config options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Be verbose and tell us what you are doing (default: False)</dd> 
<dt><b>-d<b>,</b><b> --dry-run</b></b></dt> 
<dd>Do a dry-run and just show what would be done (default: False)</dd> 
<dt><b>-c</b><i> CONFIG,<b></b></i><b><b> --config</b></b><i><b> CONFIG</b></i></dt> 
<dd>Location of the configuration file (default: None)</dd> 
<dt><b>-l</b><i> PIPELAST,<b></b></i><b><b> --pipe-last</b></b><i><b> PIPELAST</b></i></dt> 
<dd>Force pipe last NN messages in the list, regardless of tracking (default: None)</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-grok-pull/">grok-pull</a>(1)</li> <li><a href="/docs/linux/man/1-git/">git</a>(1)</li>
</ul><h2>SUPPORT</h2>
<p>Email &lt;tools@linux.kernel.org&gt;.</p> <h2>Author</h2>
<p>mricon@kernel.org</p>
<p>License: GPLv3+</p> <h2>Copyright</h2>
<p>The Linux Foundation and contributors</p>
