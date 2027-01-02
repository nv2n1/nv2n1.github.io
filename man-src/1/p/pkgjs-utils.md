---
title: "pkgjs-utils(1)"
name: "pkgjs-utils"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs-utils/"
description: "pkgjs-utils – Nodejs package utilities"
---

<p>pkgjs-utils – Nodejs package utilities</p> <h2>SYNOPSIS</h2>
<pre><code>  $ cd node-glob
  $ pkgjs-utils main
    # prints: glob
  $ pkgjs-main
    # alias for pkgjs-utils main
  $ pkgjs-utils components_list
    # prints:
    #  globalyzer
    #  globrex
    #  tiny-glob
    #  types-glob
  $ pkgjs-utils modules_list
    # prints:
    #  globalyzer
    #  globrex
    #  tiny-glob
    #  @types/glob
  $ pkgjs-utils pjson .
    # prints: { &lt;package.json content, serialized&gt; }
  $ pkgjs-pjson .
    # alias for pkgjs-utils pjson .
  $ cd ../node-jest
  $ pkgjs-pjson packages/jest-diff
    # prints: { &lt;packages/jest-diff/package.json content, serialized&gt; }
  $ pkgjs-pjson packages/jest-diff version
    # prints: 27.2.5
  $ pkgjs-utils pjson . scripts test
    # prints: jest
  $ pkgjs-utils pjson packages/jest-diff scripts test
  $ pkgjs-utils ln webpack
    # prints: 'webpack linked into node_modules
  $ pkgjs-utils ln @types/node
    # prints: '@types/node' linked into node_modules
  $ pkgjs-ln @types/node
    # same as pkgjs-utils ln @types/node
  $ pkgjs-utils normalize_name @types/node
    # prints: types-node
  $ pkgjs-utils root_components_list (only components installed in nodejs dir)
  $ pkgjs-utils root_modules_list (same with module names)
  $ pkgjs-utils ordered_components_list (components in build order)</code></pre><h2>DESCRIPTION</h2>
<p>Collection of little commands to read &lt;component&gt;/package.json overridden by debian/nodejs/&lt;component&gt;/* files.</p> <h3>Available commands</h3>
<dl> 
<dt><b>link_test_modules</b></dt> 
<dd>Link modules that are in the <b>debian/tests/test_modules</b> directory into &quot;node_modules&quot;.</dd> 
<dt><b>link_external_modules</b></dt> 
<dd>Link Debian modules listed into <b>debian/nodejs/extlinks</b> into &quot;node_modules&quot; and copy modules listed into <b>debian/nodejs/extcopies</b> into &quot;node_modules&quot;.</dd> 
<dt><b>link_internal_modules</b></dt> 
<dd>In multi-modules package <i>(with </i><b><i>uscan</i></b><i> components and/or lerna/workspace)</i>, link these modules into &quot;node_modules&quot;, except the &quot;main&quot; module.</dd> 
<dt><b>link_build_modules</b></dt> 
<dd>Link modules that are in the <b>debian/build_modules</b> directory into &quot;node_modules&quot;.</dd> 
<dt><b>clean_test_modules</b></dt> 
<dd>Drop links created by <b>link_test_modules</b>.</dd> 
<dt><b>clean_external_modules</b></dt> 
<dd>Drop links/copies created by <b>link_external_modules</b>.</dd> 
<dt><b>clean_internal_modules</b></dt> 
<dd>Drop links created by <b>link_internal_modules</b>.</dd> 
<dt><b>clean_build_modules</b></dt> 
<dd>Drop links created by <b>link_build_modules</b>.</dd> 
<dt><b>ln</b></dt> 
<dd>Link the given Debian module into &quot;node_modules&quot;. <p>If &quot;-t&quot; option is set, try to link the corresponding typescript declarations. For example:</p>  <pre>    $ pkgjs-ln -t glob; pkgjs-ln -t abab
    </pre> <p>creates &quot;node_modules/@types/glob&quot; and &quot;node_modules/abab&quot;.</p> </dd> 
<dt><b>components_list</b></dt> 
<dd>Print the list of components (directories) without the &quot;main&quot; module.</dd> 
<dt><b>modules_list</b></dt> 
<dd>Print the NPM names of components without the &quot;main&quot; module.</dd> 
<dt><b>pjson</b></dt> 
<dd>Reads the package.json <i>or package.yaml</i> of the given directory. If no arguments are given, it prints the serialized JSON content. If arguments are given, it tries to follow keys. For example:  <pre>    $ pkgjs-pjson packages/foo scripts run
    </pre> <p>write the content of the subkey &quot;run&quot; of the key &quot;scripts&quot;.</p> </dd> 
<dt><b>main</b></dt> 
<dd>Print the NPM name of the &quot;main&quot; module.</dd> 
<dt><b>packages_list</b></dt> 
<dd>Print the list of binary packages from &quot;debian/control&quot;.</dd> 
<dt><b>normalize_name</b></dt> 
<dd>Convert a NPM module name into a Debian compatible name. Examples:  <pre>    $ pkgjs-utils normalize_name @types/glob
    type-glob
    $ pkgjs-utils normalize_name @types/babel__type
    types-babel-type
    $ pkgjs-utils normalize_name require_optional
    require-optional
    </pre> </dd> 
<dt><b>-h</b> <b>--help</b></dt> 
 
<dt><b>-v</b> <b>--version</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>Yadd &lt;yadd@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) Yadd &lt;yadd@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. . On Debian systems, the complete text of version 2 of the GNU General Public License can be found in `/usr/share/common-licenses/GPL-2'</p>
