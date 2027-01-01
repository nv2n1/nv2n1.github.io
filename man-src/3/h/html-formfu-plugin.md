---
title: "HTML::FormFu::Plugin(3)"
name: "html-formfu-plugin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-plugin/"
description: "HTML::FormFu::Plugin – base class for plugins"
---

<p>HTML::FormFu::Plugin – base class for plugins</p> <h2>VERSION</h2>
<p>version 2.07</p> <h3>DESCRIPTION</h3>
<p>Plugins can be added to a form or any element to modify their behaviour. Some plugins should only be added to either a form, or an element, depending on their design.</p> <h2>METHODS</h2>
<p>Plugins can override any of the following method stubs.</p> <h3>process</h3>
<p>Only plugins added to a form or a field element inheriting from HTML::FormFu::Role::Element::Field will have their &quot;process&quot; method run.</p>
<p>For form plugins, is called during &quot;process&quot; in HTML::FormFu, before &quot;process&quot; is called on any elements.</p>
<p>For field plugins, is called during the field's &quot;process&quot; call.</p> <h3>pre_process</h3>
<p>For form plugins, is called immediately after &quot;pre_process&quot; is run on the elements.</p>
<p>For element plugins, is called before &quot;pre_process&quot; is run on form plugins.</p> <h3>post_process</h3>
<p>For form plugins, is called immediately before &quot;process&quot; in HTML::FormFu returns.</p>
<p>For element plugins, is called before &quot;post_process&quot; is run on form plugins.</p> <h3>render</h3>
<p>Only plugins added to a form will have their &quot;render&quot; method run.</p>
<p>Is called during &quot;render&quot; in HTML::FormFu before the &quot;render_method&quot; in HTML::FormFu is called.</p> <h3>post_render</h3>
<p>Only plugins added to a form will have their &quot;post_render&quot; method run.</p>
<p>Is called during &quot;render&quot; in HTML::FormFu immediately before &quot;render&quot; in HTML::FormFu return.</p>
<p>Is passed a reference to the return value of &quot;render_method&quot; in HTML::FormFu.</p> <h2>CORE PLUGINS</h2>
<dl> 
<dt>HTML::FormFu::Plugin::StashValid</dt> 

</dl> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
