---
title: "ikiwiki-mass-rebuild(8)"
name: "ikiwiki-mass-rebuild"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ikiwiki-mass-rebuild/"
description: "ikiwiki-mass-rebuild – rebuild all ikiwiki wikis on a system"
---

<p>ikiwiki-mass-rebuild – rebuild all ikiwiki wikis on a system</p> <h2>SYNOPSIS</h2>
<pre><code>ikiwiki-mass-rebuild</code></pre><h2>DESCRIPTION</h2>
<p>ikiwiki-mass-rebuild can be used to force a rebuild of all the wikis on a system (when run as root), or all of a user's wikis (when run as non-root).</p>
<p>You will need to list the setup files for the wikis it should build in the file /etc/ikiwiki/wikilist, which has the format:</p>
<p>user /path/to/ikiwiki.setup</p>
<p>It's also possible to let a user list setup files in ~user/.ikiwiki/wikilist in their home directory. To do so, list only the user's name, without a setup file. The format of ~/.ikiwiki/wikilist is the same as /etc/ikiwiki/wikilist.</p> <h2>OPTIONS</h2>
<p>All options are passed on to ikiwiki.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>
