---
title: "list-node-components(1)"
name: "list-node-components"
section: "1"
letter: "l"
url: "/docs/linux/man/1-list-node-components/"
description: "add-node-component – add-node-component"
---

<p>add-node-component – add-node-component</p> <h2>SYNOPSIS</h2>
<pre><code>add-node-component &lt;node-modules-to-add-as-component&gt;</code></pre><h2>DESCRIPTION</h2>
<p>node-modules-to-add-as-component: list of component to add. Version can be specified (example: bson@1.0.0)</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>: print this</p>
<p><b>-c</b>, <b>--checksum</b>: install new component with &quot;checksum&quot; at the end of debian/watch line (default, see <a href="/docs/linux/man/1-uscan/">uscan</a>(1) for more)</p>
<p><b>-g</b>, <b>--group</b>: install new component with &quot;group&quot; at the end of debian/watch line</p>
<p><b>--ignore</b> install new component with &quot;ignore&quot; at the end of debian/watch line</p>
<p><b>--no-ctype</b>: don't add &quot;ctype=nodejs&quot; in debian/watch (see <a href="/docs/linux/man/1-uscan/">uscan</a>(1) for more, enabled automatically for now unless <b>--checksum</b>)</p>
<p><b>-d</b>, <b>--download</b>: download new sources</p>
<p><b>-i</b>, <b>--install</b>: import downloaded sources (implies <b>-d</b>)</p>
<p><b>-f</b>, <b>--remove-tag</b>: remove origin tag if exists locally (before import)</p>
<p><b>-u</b>, <b>--cme-update</b>: launch a &quot;cme update dpkg-compyright&quot; after import to update debian/copyright</p>
<p><b>-r</b>, <b>--remove-component</b>: remove component instead of adding it (default when del-node-component is used)</p>
<p><b>-l</b>, <b>--list-components</b>: print components list</p>
<p><b>-m</b>, <b>--list-modules</b>: print modules list</p>
<p><b>-p</b>, <b>--cmp-prefix</b>: component name prefix (default: empty)</p>
<p><b>--force-npm-reg</b>: force the use of npm registry</p>
<p><b>--force-github-tags</b>: force the use of GitHub tags</p>
<p><b>--uscan-option</b>: option(s) to pass to uscan (multi-valued). Default: &quot;-dd <b>--download-version</b>&quot;</p>
<p><b>--cmp-tree</b>: print a digraph of relation between component (give it to graph-easy)</p> <h3>Environments variables:</h3>
<dl> 
 
<dd>- ANC_CPM_PREFIX: change default <b>--cmp-prefix</b> value</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see <i>/usr/share/common-licenses/GPL-2</i>)</p>
