---
title: "Config::Find::WinAny(3)"
name: "config-find-winany"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-find-winany/"
description: "Config::Find::WinAny – Behaviours common to any Win32 OS for Config::Find"
---

<p>Config::Find::WinAny – Behaviours common to any Win32 OS for Config::Find</p> <h2>SYNOPSIS</h2>
<pre><code>  # don't use Config::Find::WinAny directly
  use Config::Find;</code></pre><h2>ABSTRACT</h2>
<p>Implements features common to all the Win32 OS's</p> <h2>DESCRIPTION</h2>
<p>This module implements Config::Find for Win32 OS's.</p>
<p><b>WARNING!!!</b> Configuration file placement has changed on version 0.15 to be more Windows friendly (see note below).</p>
<p>Order for config files searching is... (see note at the end for entries marked as 1b and 2b)</p>

<pre>  1  ${LOCAL_APPDATA}/$name.cfg                [user]
 (1b /$path_to_script/Users/$user/$name.cfg    [user])
  2  /$path_to_script/$name.cfg                [global]
</pre>
<p>unless when $ENV{${name}_HOME} is defined. That changes the search paths to...</p>

<pre> (1b $ENV{${name}_HOME}/Users/$user/$name.cfg  [user])
  2  $ENV{${name}_HOME}/$name.cfg              [global]
</pre>
<p>When the &quot;several configuration files in one directory&quot; approach is used, the order is something different...</p>

<pre>  1  ${LOCAL_APPDATA}/$dir/$name.cfg              [user]
 (1b /$path_to_script/Users/$user/$dir/$name.cfg  [user])
  2  /$path_to_script/$name.cfg                   [global]
 (2b /$path_to_script/$dir/$name.dfg              [global])
</pre>
<p>(it is also affected by $ENV{${name}_HOME} variable)</p>
<p>Note: entries marked as 1b were the default behaviour for versions of Config::Find until 0.14. New behaviour is to put user application configuration data under ${LOCAL_APPDATA} as returned by &quot;Win32::GetFolderPath(CSIDL_LOCAL_APPDATA)&quot; (if this call fails, the old approach is used). Also, global configuration files were stored under a new directory placed in the same directory as the script but this is unnecessary because windows apps already go in their own directory.</p>
<p>It seems that, sometimes, ${LOCAL_APPDATA} points to the user desktop and placing configuration files there would be obviously wrong. As a work around, the module will ignore ${LOCAL_APPDATA} or ${APPDATA} if they point to any place below the desktop path.</p> <h2>SEE ALSO</h2>
<p>Config::Find, Config::Find::Any</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño García, &lt;sfandino@yahoo.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Barbie, &lt;barbie@missbarbell.co.uk&gt; (some bug fixes and documentation)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2015 by Salvador Fandiño García (sfandino@yahoo.com) Copyright 2015 by Barbie (barbie@missbarbell.co.uk)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
