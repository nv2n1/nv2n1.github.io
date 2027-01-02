---
title: "Dancer::Template(3)"
name: "dancer-template"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-template/"
description: "Dancer::Template – template wrapper for Dancer"
---

<p>Dancer::Template – template wrapper for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This module is the wrapper that provides support for different template engines.</p> <h2>USAGE</h2> <h3>Default engine</h3>
<p>The default engine used by Dancer::Template is Dancer::Template::Simple. If you want to change the engine used, you have to edit the <b>template</b> configuration variable.</p> <h3>Configuration</h3>
<p>The <b>template</b> configuration variable tells Dancer which engine to use for rendering views.</p>
<p>You change it either in your config.yml file:</p>

<pre>    # setting TT as the template engine
    template: &quot;template_toolkit&quot;
</pre>
<p>Or in the application code:</p>

<pre>    # setting TT as the template engine
    set template =&gt; 'template_toolkit';
</pre> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh. See the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Dancer for details about the complete framework.</p>
<p>You can also search the CPAN for existing engines in the Dancer::Template namespace.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
