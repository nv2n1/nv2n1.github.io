---
title: "intl:gettext(3)"
name: "intl-gettext"
section: "3"
letter: "i"
url: "/docs/linux/man/3-intl-gettext/"
description: "intl:gettext – message handling functions"
---

<p>intl:gettext – message handling functions</p> <h2>SYNOPSIS</h2>
<pre><code> &lt;use name="intl:gettext" /&gt;
 &lt;mp4h-l10n LC_MESSAGES="fr_FR" /&gt;
 &lt;textdomain domain="my_domain" /&gt;
 &lt;gettext&gt;here is a message&lt;/gettext&gt;
 &lt;gettext domain="other_domain"&gt;here is a message&lt;/gettext&gt;
 &lt;bindtextdomain domain="my_domain" path="/usr/local/share/locale" /&gt;
 &lt;bind_textdomain_codeset domain="my_domain" codeset="ISO-8859-1" /&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface to the gettext functions.</p> <h2>AUTHOR</h2>
<pre> Denis Barbier
 barbier@engelschall.com
</pre>
