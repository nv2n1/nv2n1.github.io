---
title: "mu-bookmarks(5)"
name: "mu-bookmarks"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mu-bookmarks/"
description: "mu-bookmarks – file with bookmarks (shortcuts) for mu search expressions"
---

<p>mu-bookmarks – file with bookmarks (shortcuts) for <b>mu</b> search expressions</p> <h2>DESCRIPTION</h2>
<p>Bookmarks are named shortcuts for search queries. They allow using a convenient name for often-used queries. The bookmarks are also visible as shortcuts in the <b>mu</b> experimental user interfaces, <i>mug</i> and <i>mug2</i>.</p>

<p>The bookmarks file is read from <i>&lt;muhome&gt;/bookmarks</i>. On Unix this would typically be <i>~/.config/mu/bookmarks</i>, but this can be influenced using the <b>--muhome</b> parameter for <b>mu-find</b>(1).</p>

<p>The bookmarks file is a typical key=value <b>.ini</b>-file, which is best shown by means of an example:</p>
 <pre>[mu]
inbox=maildir:/inbox                  # inbox
oldhat=maildir:/archive subject:hat   # archived with subject containing 'hat'
</pre> 
<p>The <b>[mu]</b> group header is required. For practical uses of bookmarks, see <b>mu-find</b>(1).</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-find</b>(1)</p>
