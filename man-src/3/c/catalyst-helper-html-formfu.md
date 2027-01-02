---
title: "Catalyst::Helper::HTML::FormFu(3)"
name: "catalyst-helper-html-formfu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-helper-html-formfu/"
description: "Catalyst::Helper::HTML::FormFu – Helper to deploy HTML::FormFu template files."
---

<p>Catalyst::Helper::HTML::FormFu</p> <h2>VERSION</h2>
<p>version 2.04</p> <h2>SYNOPSIS</h2>
<pre><code>    script/myapp_create.pl HTML::FormFu</code></pre><h2>DESCRIPTION</h2>
<p>As of version 0.02000, HTML::FormFu doesn't use the TT template files by default - it uses in internal rendering engine.</p>
<p>If you don't want to customise the generated markup, you don't need to use Catalyst::Helper::HTML::FormFu at all.</p>
<p>If you want to customise the generated markup, you'll need a local copy of the template files. To create the files in the default &quot;root/formfu&quot; directory, run:</p>

<pre>    script/myapp_create.pl HTML::FormFu
</pre>
<p>To create the files in a different subdirectory of &quot;root&quot;, pass the path as an argument. The following example would create the template files into the directory &quot;root/forms&quot;.</p>

<pre>    script/myapp_create.pl HTML::FormFu forms
</pre>
<p>You'll also need to tell HTML::FormFu to use the TT renderer, this can be achieved with Catalyst::Controller::HTML::FormFu, with the following Catalyst application YAML config:</p>

<pre>    ---
    'Controller::HTML::FormFu':
      constructor:
        render_method: tt
</pre> <h2>NAME</h2>
<p>Catalyst::Helper::HTML::FormFu - Helper to deploy HTML::FormFu template files.</p> <h2>SUPPORT</h2>
<p>IRC:</p>

<pre>    Join #catalyst on irc.perl.org.
</pre>
<p>Mailing Lists:</p>

<pre>    http://lists.rawmode.org/cgi-bin/mailman/listinfo/html-widget
</pre> <h2>SEE ALSO</h2>
<p>HTML::FormFu, Catalyst::Helper</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software . You can redistribute it and/or modify it under the same terms as perl itself.</p> <h2>AUTHORS</h2>
<ul> <li>Carl Franks &lt;cpan@fireartist.com&gt;</li> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Dean Hamstead &lt;dean@bytefoundry.com.au&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007-2018 by Carl Franks / Nigel Metheringham / Dean Hamstead.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
