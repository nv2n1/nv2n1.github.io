---
title: "Config::Find::Unix(3)"
name: "config-find-unix"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-find-unix/"
description: "Config::Find::Unix – Config::Find plugin for Unixen"
---

<p>Config::Find::Unix – Config::Find plugin for Unixen</p> <h2>SYNOPSIS</h2>
<pre><code>  # don't use Config::Find::Unix directly
  use Config::Find;</code></pre><h2>ABSTRACT</h2>
<p>Config::Find plugin for Unixen</p> <h2>DESCRIPTION</h2>
<p>This module implements Config::Find for Unix</p>
<p>The order for searching the config files is:</p>

<pre>  1  ~/.$name                             [user]
  1b ~/.$name.conf                        [user]
  2  /$path_to_script/../etc/$name.conf   [global]
  3  /$path_to_script/../conf/$name.conf  [global]
  4  /etc/$name.conf                      [global]
</pre>
<p>although if the environment variable $ENV{${name}_HOME} is defined it does</p>

<pre>  1  ~/.$name                             [user]
  1b ~/.$name.conf                        [user]
  2  $ENV{${name}_HOME}/etc/$name.conf    [global]
  3  $ENV{${name}_HOME}/conf/$name.conf   [global]
  4  /etc/$name.conf                      [global]
</pre>
<p>instead.</p>
<p>When the &quot;several configuration files in one directory&quot; approach is used, the order is somewhat different:</p>

<pre>  1  ~/.$dir/$name.conf                        [user]
  2  /$path_to_script/../etc/$dir/$name.conf   [global]
  3  /$path_to_script/../conf/$dir/$name.conf  [global]
  4  /etc/$dir/$name.conf                      [global]
</pre>
<p>(also affected by $ENV{${name}_HOME})</p> <h2>SEE ALSO</h2>
<p>Config::Find, Config::Find::Any.</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño García, &lt;sfandino@yahoo.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Barbie, &lt;barbie@missbarbell.co.uk&gt; (some bug fixes and documentation)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2015 by Salvador Fandiño García (sfandino@yahoo.com) Copyright 2015 by Barbie (barbie@missbarbell.co.uk)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
