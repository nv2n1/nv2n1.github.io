---
title: "Wiki::Toolkit::Formatter::WikiLinkFormatterParent(3)"
name: "wiki-toolkit-formatter-wikilinkformatterparent"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-formatter-wikilinkformatterparent/"
description: "Wiki::Toolkit::Formatter::WikiLinkFormatterParent – The parent of Wiki::Toolkit formatters that work with Wiki Links."
---

<p>Wiki::Toolkit::Formatter::WikiLinkFormatterParent – The parent of Wiki::Toolkit formatters that work with Wiki Links.</p> <h2>DESCRIPTION</h2>
<p>A provider of common formatter methods for Wiki::Toolkit formatters that deal with Wiki Links.</p> <h2>METHODS</h2> <h3>&quot;rename_links&quot;</h3>
<pre>  $formatter-&gt;rename_links( $from, $to, $content );
</pre>
<p>Renames all the links to a certain page in the supplied content. (Obviously this is dependent on object properties such as &quot;extended_links&quot; and &quot;implicit_links&quot;.)</p> <h3>&quot;find_internal_links&quot;</h3>
<pre>  my @links_to = $formatter-&gt;find_internal_links( $content );
</pre>
<p>Returns a list of all nodes that the supplied content links to. (Obviously this is dependent on object properties such as &quot;extended_links&quot; and &quot;implict_links&quot;.)</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit::Formatter::Default</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2003 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2009 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
