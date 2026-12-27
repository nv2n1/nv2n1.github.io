---
title: "Locale::Recode::_Aliases(3)"
name: "locale-recode-_aliases"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-recode-_aliases/"
description: "Locale::Recode::_Aliases – Internal Charset Alias Database for libintl-perl"
---

<p>Locale::Recode::_Aliases – Internal Charset Alias Database for libintl-perl</p> <h2>SYNOPSIS</h2>
<p>use Locale::Recode::_Aliases</p><pre><code>die "This module is internal to libintl. Do not use it directly!\n";</code></pre><h2>DESCRIPTION</h2>
<p>Contains a list of codeset aliases that are known internally to libintl.</p> <h2>CONSTANTS</h2>
<dl> 
<dt>ALIASES</dt> 
<dd>The constant <b>Locale::Recode::_Aliases::ALIASES</b> contains a hash reference the keys of which are internally known charset alias names all in uppercase. The corresponding value is the canonical name of the charset.</dd>
</dl> <h2>BUGS</h2>
<p>The format of the lookup table will most probably change, do not rely on the current format!</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::Recode</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
