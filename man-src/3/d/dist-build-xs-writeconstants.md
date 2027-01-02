---
title: "Dist::Build::XS::WriteConstants(3)"
name: "dist-build-xs-writeconstants"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs-writeconstants/"
description: "Dist::Build::XS::WriteConstants – Dist::Build extension integrating ExtUtils::Constant"
---

<p>Dist::Build::XS::WriteConstants – Dist::Build extension integrating ExtUtils::Constant</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension('Dist::Build::XS');
 load_extension('Dist::Build::XS::WriteConstants');
 add_xs(
     module          =&gt; 'Foo::Bar',
     write_constants =&gt; {
         NAMES =&gt; [ qw/FOO BAR BAZ/ ],
     },
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an extension of Dist::Build::XS, adding an additional argument to the &quot;add_xs&quot; function: &quot;write_constants&quot;. This hash will take the same members as the &quot;WriteConstants&quot; function of ExtUtils::Constant, except that it will set sensible default values for the &quot;NAME&quot; (based on the module's name), &quot;C_FILE&quot; and &quot;XS_FILE&quot; (based on the XS file's directory and &quot;CONST_BASENAME&quot; defaulting to 'const') members so usually those will not need to be passed. So the above example is equivalent to</p>

<pre>  {
    NAME    =&gt; 'Foo::Bar',
    NAMES   =&gt; [ qw/FOO BAR BAZ/ ],
    C_FILE  =&gt; 'lib/Foo/const-c.inc',
    XS_FILE =&gt; 'lib/Foo/const-xs.inc',
  }
</pre> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
