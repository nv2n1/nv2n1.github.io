---
title: "MsOffice::Word::Template::Engine(3)"
name: "msoffice-word-template-engine"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-template-engine/"
description: "MsOffice::Word::Template::Engine – abstract class for template engines"
---

<p>MsOffice::Word::Template::Engine -- abstract class for template engines</p> <h2>DESCRIPTION</h2>
<p>This abstract class encapsulates functionalities common to all templating engines. Concrete classes such as MsOffice::Word::Template::Engine::TT2 inherit from the present class.</p>
<p>Templating engines encapsulate internal implementation algorithms; they are not meant to be called from external clients. Methods documented below are just to explain the internal architecture.</p> <h2>METHODS</h2> <h3>_compile_templates</h3>
<pre>  $self-&gt;_compile_templates($word_template);
</pre>
<p>Calls the subclass's concrete method &quot;compile_template&quot; on each document part.</p> <h3>_template_fragment_for_run</h3>
<p>Translates a given text run into a fragment suitable to be processed by the template compiler.</p> <h3>xml_regexes</h3>
<p>Compiles the regexes to be tried on each text run.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2020-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
