---
title: "Text::MicroMason::StoreOne(3)"
name: "text-micromason-storeone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-storeone/"
description: "Text::MicroMason::StoreOne – mixin class intended for use with Text::MicroMason::Base"
---

<p>Text::MicroMason::StoreOne – mixin class intended for use with Text::MicroMason::Base</p> <h2>DESCRIPTION</h2>
<p>This mixin class ...</p> <h3>Public Methods</h3>
<dl> 
<dt><b>compile()</b></dt> 
<dd>Caches a reference to the most-recently compiled subroutine in the Mason object.</dd> 
<dt><b>execute_again()</b></dt> 
<dd>Executes the most-recently compiled template and returns the results. <p>Optionally accepts a filehandle to print the results to.</p>  <pre>  $template-&gt;output( print_to =&gt; *STDOUT );
    </pre> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>create()</b></dt> 
<dd>Creates a new Mason object. If a string or filename parameter is supplied, the corresponding template is compiled.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
