---

title: "ikiwiki-update-wikilist(1)"
name: "ikiwiki-update-wikilist"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ikiwiki-update-wikilist/"
description: "ikiwiki-update-wikilist – add or remove user from /etc/ikiwiki/wikilist"
---

<p>ikiwiki-update-wikilist – add or remove user from /etc/ikiwiki/wikilist</p> <h2>SYNOPSIS</h2>
<pre><code>ikiwiki-update-wikilist [-r]</code></pre><h2>DESCRIPTION</h2>
<p>ikiwiki-update-wikilist is designed to be safely run as root by arbitrary users, either by being made suid and using the (now deprecated suidperl), or by being configured in /etc/sudoers to allow arbitrary users to run.</p>
<p>All it does is allows users to add or remove their names from the /etc/ikiwiki/wikilist file.</p>
<p>By default, the user's name will be added. The -r switch causes the user's name to be removed.</p>
<p>If your name is in /etc/ikiwiki/wikilist, the <a href="/docs/linux/man/8-ikiwiki-mass-rebuild/">ikiwiki-mass-rebuild</a>(8) command will look for a ~/.ikiwiki/wikilist file, and rebuild the wikis listed in that file.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>
