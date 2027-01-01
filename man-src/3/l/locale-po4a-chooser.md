---
title: "Locale::Po4a::Chooser(3)"
name: "locale-po4a-chooser"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-chooser/"
description: "Locale::Po4a::Chooser – manage po4a modules"
---

<p>Locale::Po4a::Chooser – manage po4a modules</p> <h2>DESCRIPTION</h2>
<p>Locale::Po4a::Chooser is a module to manage po4a modules. Previously, all po4a binaries used to know all po4a modules (pod, man, sgml, etc). This made the addition of a new module boring, because you had to make sure that the documentation is synchronized in all modules, and that each of them can access the new module.</p>
<p>Now, you just have to call the <b>Locale::Po4a::Chooser::new()</b> function, passing the name of module as argument.</p>
<p>The function <b>Locale::Po4a::Chooser::list()</b> lists the available formats, and exits with the value passed as argument. So, we call <b>Locale::Po4a::Chooser::list</b>(0) when requested for the list of formats, and <b>Locale::Po4a::Chooser::list</b>(1) when passed an invalid format name.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>About po4a:</dt> 
<dd><b>Locale::Po4a::Po</b>(3pm), <b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</dd> 
<dt>About modules:</dt> 
<dd><b>Locale::Po4a::Dia</b>(3pm), <b>Locale::Po4a::Docbook</b>(3pm), <b>Locale::Po4a::Gemtext</b>(3pm), <b>Locale::Po4a::Guide</b>(3pm), <b>Locale::Po4a::Halibut</b>(3pm), <b>Locale::Po4a::Ini</b>(3pm), <b>Locale::Po4a::KernelHelp</b>(3pm), <b>Locale::Po4a::LaTeX</b>(3pm), <b>Locale::Po4a::Man</b>(3pm), <b>Locale::Po4a::Org</b>(3pm), <b>Locale::Po4a::Pod</b>(3pm), <b>Locale::Po4a::RubyDoc</b>(3pm), <b>Locale::Po4a::Sgml</b>(3pm), <b>Locale::Po4a::SimplePod</b>(3pm), <b>Locale::Po4a::TeX</b>(3pm), <b>Locale::Po4a::Texinfo</b>(3pm), <b>Locale::Po4a::Text</b>(3pm), <b>Locale::Po4a::VimHelp</b>(3pm), <b>Locale::Po4a::Wml</b>(3pm), <b>Locale::Po4a::Xhtml</b>(3pm), <b>Locale::Po4a::Xml</b>(3pm), <b>Locale::Po4a::Yaml</b>(3pm).</dd>
</dl> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2005, 2014, 2017 SPI, Inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
