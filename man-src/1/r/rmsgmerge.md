---
title: "rmsgmerge(1)"
name: "rmsgmerge"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmsgmerge/"
description: "rmsgmerge – Extract translatable string from given input ruby script files."
---

<p>rmsgmerge – Extract translatable string from given input ruby script files.</p> <h2>SYNOPSIS</h2>
<pre><code>rmsgmerge def.po ref.pot [-o output.pot]</code></pre><h2>DESCRIPTION</h2>
<p>Merges two Uniforum style .po files together. The def.po file is an existing PO file with translations. The ref.pot file is the last created PO file with up-to-date source references. ref.pot is generally created by rxgettext.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1), /usr/share/doc/ruby-gettext/README.rdoc, http://www.yotabanana.com/hiki/ruby-gettext-translate.html</p> <h2>AUTHOR</h2>
<p>This manual page was converted by Tatsuki Sugiura &lt;sugi@nemui.org&gt;, from README for the Debian project.</p>
