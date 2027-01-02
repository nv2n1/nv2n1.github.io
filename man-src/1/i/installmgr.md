---
title: "installmgr(1)"
name: "installmgr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installmgr/"
description: "installmgr – install, list, update and remove SWORD modules"
---

<p>installmgr – install, list, update and remove SWORD modules</p> <h2>SYNOPSIS</h2>
<p>installmgr -init</p><p>installmgr -l</p><p>installmgr -u [ModuleName]</p><p>installmgr -s</p><p>installmgr [-r | -rl | -rd] [RemoteSrcName]</p><p>installmgr -ri [RemoteSrcName] [ModuleName]</p><p>installmgr -ll [PATH]</p><p>installmgr -li [PATH] [ModuleName]</p><h2>DESCRIPTION</h2>
<p>A command line utility to manipulate SWORD modules. It can be used to install, remove, list and update SWORD modules, from local and network locations.</p>
<p>Please note modules will be installed into /usr/share/sword without using APT. If you use this utility you will not be able to uninstall these modules using apt-get, aptitude, synaptic and similar tools.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-init</b></dt> 
<dd>Creates basic user configuration file. This will overwrite existing one.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists currently installed SWORD modules.</dd> 
<dt><b>-u [ModuleName]</b></dt> 
<dd>Uninstalls module.</dd> 
<dt><b>-s</b></dt> 
<dd>Lists available remote sources</dd> 
<dt><b>[-r | -rl | -rd] [RemoteSrcName]</b></dt> 
<dd>These are used to manipulate remote sources.</dd>
</dl> <dl> 
<dt>-r</dt> 
<dd>Refreshes remote source.</dd> 
<dt>-rl</dt> 
<dd>Lists available modules from the remote source.</dd> 
<dt>-rd</dt> 
<dd>Lists new/updated modules from the remote source.</dd>
</dl> 
<dl> 
<dt><b>-ri [RemoteSrcName] [ModuleName]</b></dt> 
<dd>Install module from remote source.</dd> 
<dt><b>-ll [PATH]</b></dt> 
<dd>List available modules at a specified local path.</dd> 
<dt><b>-li [PATH] [ModuleName]</b></dt> 
<dd>Install module from local path.</dd>
</dl> <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>
