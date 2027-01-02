---
title: "vim-addon-manager(1)"
name: "vim-addon-manager"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vim-addon-manager/"
description: "vim-addon-manager"
---

<h3>NAME</h3>
<p>vim-addon-manager - command line manager of Vim add-ons</p> <h3>SYNOPSIS</h3>
<p>vim-addons [OPTION ...] [COMMAND [ADDON ...]]</p> <h3>DESCRIPTION</h3>
<p>Manage Vim addons installed system-wide, enabling on a per-user basis their installation, removal, ...</p>
<p>vim-addons is capable of managing all Vim addons registered in the system-wide registry of Vim addons (see vim-registry(5)). Each system-wide addon can be, with respect to a user Vim configuration, in one of the following states:</p>
<dl> 
<dt> <br/> <b>installed</b></dt> 
<dd>all of the files composing the addon are installed (i.e. symlinked) to their respective places under the target directory. The addon is fully functional for the current user</dd> 
<dt> <br/> <b>removed</b></dt> 
<dd>the files composing the addon are not installed under the target directory. The addon might still be working for the current user if it is installed system-wide by the local administrator</dd> 
<dt> <br/> <b>disabled</b></dt> 
<dd>the files composing the addon are not installed under the target directory, but the addon is installed system-wide. However, the addon has been disabled for the current user explicitly via some configuration line in plugin/vim-addons.vim under the target directory. The addon is not working for the current user</dd> 
<dt> <br/> <b>broken</b></dt> 
<dd>only some of the files composing the addon are installed under the target directory. The addon is probably not working for the current user</dd> 
<dt> <br/> <b>unavailable</b></dt> 
<dd>some (or all) of the files composing the addon are missing from the source directory</dd>
</dl> <h3>COMMANDS</h3>
<p>A number of commands can be given to vim-addons to inspect or alter the status of the addons: list, status, install, remove, disable, amend, files, show.</p>
<p>A description of the semantics of each command is reported below.</p>
<dl> 
<dt> <br/> <b>list</b></dt> 
<dd>list, one per line, the names of the addons available in the system (i.e. of all the addons mentioned in the registry, not necessarily of all enabled addons)</dd> 
<dt> <br/> <b>status</b></dt> 
<dd>show, one per line, the status of the addons available in the system. If one or more addon arguments are specified only show the status of those addons. This is the default command if nothing is specified.</dd> 
<dt> <br/> <b>install</b></dt> 
<dd>install one or more addons under the target directory. Requires at least one addon argument</dd> 
<dt> <br/> <b>remove</b></dt> 
<dd>remove one or more addons from the target directory. Requires at least one addon argument</dd> 
<dt> <br/> <b>disable</b></dt> 
<dd>disable one or more addons to be used by the current user. Usually used for addons which are system-wide enabled by the local administrator but that the current user does not want to be used. Using this command will automatically change the content of plugin/vim-addons.vim under the target directory, probably adding &quot;:let&quot; commands which will inhibit the given addon from being used. Requires at least one addon argument</dd> 
<dt> <br/> <b>enable</b></dt> 
<dd>undo the effects of a previous disable command. Requires at least one addon argument</dd> 
<dt> <br/> <b>files</b></dt> 
<dd>list, one per line, the files composing the specified addons. Files are listed relative to components of the Vim runtimepath (see 'runtimepath' in the Vim help). Requires at least one addon argument</dd> 
<dt> <br/> <b>show</b></dt> 
<dd>displays detailed information about the specified addons</dd>
</dl> <h3>OPTIONS</h3>
<p>All commands accept the following options:</p>
<dl> 
<dt> <br/> <b>-h, --help</b></dt> 
<dd>show this usage message and exit</dd> 
<dt> <br/> <b>-q, --query</b></dt> 
<dd>be quiet and make the output more parseable (for &quot;status&quot;)</dd> 
<dt> <br/> <b>-r, --registry-dir</b></dt> 
<dd>set the registry directory (default: /usr/share/vim/registry)</dd> 
<dt> <br/> <b>-s, --source-dir</b></dt> 
<dd>set the addons source directory (default: /usr/share/vim/addons)</dd> 
<dt> <br/> <b>-t, --target-dir</b></dt> 
<dd>set the addons target directory (default: $HOME/.vim)</dd> 
<dt> <br/> <b>-v, --verbose</b></dt> 
<dd>increase verbosity level</dd> 
<dt> <br/> <b>-z, --silent</b></dt> 
<dd>silent mode: suppress most of the output</dd> 
<dt> <br/> <b>-y, --system-dir</b></dt> 
<dd>set the system-wide target directory (default: /var/lib/vim/addons)</dd> 
<dt> <br/> <b>-w, --system-wide</b></dt> 
<dd>set the addons target directory to the system-wide target directory, possibly overriding the -t option</dd>
</dl> <h3>AUTHOR</h3>
<p>Stefano Zacchiroli &lt;zack@debian.org&gt; James Vega &lt;jamessan@debian.org&gt;</p> <h3>SEE ALSO</h3>
<p><a href="/docs/linux/man/1-vim/">vim</a>(1), vim-registry(5)</p> <h3>COPYRIGHT</h3>
<p>Copyright (C) 2007 Stefano Zacchiroli Copyright (C) 2009 James Vega</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the GNU General Public License version 3 as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
