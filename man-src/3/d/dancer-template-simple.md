---
title: "Dancer::Template::Simple(3)"
name: "dancer-template-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-template-simple/"
description: "Dancer::Template::Simple – pure Perl 5 template engine for Dancer"
---

<p>Dancer::Template::Simple – pure Perl 5 template engine for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This template engine is provided as a default one for the Dancer micro framework.</p>
<p>This template engine should be fine for development purposes but is not a powerful one, it's written in pure Perl and has no C bindings to accelerate the template processing.</p>
<p>If you want to power an application with Dancer in production environment, it's strongly advised to switch to Dancer::Template::TemplateToolkit.</p> <h2>SYNTAX</h2>
<p>A template written for Dancer::Template::Simple should be working just fine with Dancer::Template::TemplateToolkit. The opposite is not true though.</p>
<dl> 
<dt><b>variables</b></dt> 
<dd>To interpolate a variable in the template, use the following syntax:  <pre>    &lt;% var1 %&gt;
    </pre> <p>If 'var1' exists in the tokens hash given, its value will be written there.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Dancer, Dancer::Template</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
