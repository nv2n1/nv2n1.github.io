---
title: "Code::TidyAll::Plugin::JSHint(3)"
name: "code-tidyall-plugin-jshint"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-jshint/"
description: "Code::TidyAll::Plugin::JSHint – Use jshint with tidyall"
---

<p>Code::TidyAll::Plugin::JSHint – Use jshint with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   ; With default settings
   ;
   [JSHint]
   select = static/**/*.js
   ; Specify options inline
   ;
   [JSHint]
   select = static/**/*.js
   options = bitwise camelcase latedef
   ; or refer to a jshint.json config file in the same directory
   ;
   [JSHint]
   select = static/**/*.js
   argv = --config $ROOT/jshint.json
   where jshint.json looks like
   {
      "bitwise": true,
      "camelcase": true,
      "latedef": true
   }</code></pre><h2>DESCRIPTION</h2>
<p>Runs jshint &lt;http://www.jshint.com/&gt;, a JavaScript validator, and dies if any problems were found.</p> <h2>INSTALLATION</h2>
<p>See installation options at jshint &lt;http://www.jshint.com/platforms/&gt;. One easy method is to install npm &lt;https://npmjs.org/&gt;, then run</p>

<pre>    npm install jshint -g
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;jshint&quot;.</p> <h3>cmd</h3>
<p>The path for the &quot;jshint&quot; command. By default this is just &quot;jshint&quot;, meaning that the user's &quot;PATH&quot; will be searched for the command.</p> <h3>options</h3>
<p>A whitespace separated string of options, as documented by jshint &lt;http://www.jshint.com/docs/&gt;. These will be written to a temporary config file and passed as &quot;--config&quot; argument.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
