---
title: "Sub::Exporter::ForMethods(3)"
name: "sub-exporter-formethods"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-formethods/"
description: "Sub::Exporter::ForMethods – helper routines for using Sub::Exporter to build methods"
---

<p>Sub::Exporter::ForMethods – helper routines for using Sub::Exporter to build methods</p> <h2>VERSION</h2>
<p>version 0.100055</p> <h2>SYNOPSIS</h2>
<p>In an exporting library:</p><pre><code>  package Method::Builder;
  use Sub::Exporter::ForMethods qw(method_installer);
  use Sub::Exporter -setup =&gt; {
    exports   =&gt; [ method =&gt; \'_method_generator' ],
    installer =&gt; method_installer,
  };
  sub _method_generator {
    my ($self, $name, $arg, $col) = @_;
    return sub { ... };
  };</code></pre><p>In an importing library:</p><pre><code>  package Vehicle::Autobot;
  use Method::Builder method =&gt; { -as =&gt; 'transform' };</code></pre><h2>DESCRIPTION</h2>
<p>The synopsis section, above, looks almost indistinguishable from any other use of Sub::Exporter, apart from the use of &quot;method_installer&quot;. It is nearly indistinguishable in behavior, too. The only change is that subroutines exported from Method::Builder into named slots in Vehicle::Autobot will be wrapped in a subroutine called &quot;Vehicle::Autobot::transform&quot;. This will insert a named frame into stack traces to aid in debugging.</p>
<p>More importantly (for the author, anyway), they will not be removed by namespace::autoclean. This makes the following code work:</p>

<pre>  package MyLibrary;
  use Math::Trig qw(tan);         # uses Exporter.pm
  use String::Truncate qw(trunc); # uses Sub::Exporter's defaults
  use Sub::Exporter::ForMethods qw(method_installer);
  use Mixin::Linewise { installer =&gt; method_installer }, qw(read_file);
  use namespace::autoclean;
  ...
  1;
</pre>
<p>After MyLibrary is compiled, &quot;namespace::autoclean&quot; will remove &quot;tan&quot; and &quot;trunc&quot; as foreign contaminants, but will leave &quot;read_file&quot; in place. It will also remove &quot;method_installer&quot;, an added win.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXPORTS</h2>
<p>Sub::Exporter::ForMethods offers only one routine for export, and it may also be called by its full package name:</p> <h3>method_installer</h3>
<pre>  my $installer = method_installer(\%arg);
</pre>
<p>This routine returns an installer suitable for use as the &quot;installer&quot; argument to Sub::Exporter. It updates the &quot;\@to_export&quot; argument to wrap all code that will be installed by name in a named subroutine, then passes control to the default Sub::Exporter installer.</p>
<p>The only argument to &quot;method_installer&quot; is an optional hashref which may contain a single entry for &quot;rebless&quot;. If the value for &quot;rebless&quot; is true, when a blessed subroutine is wrapped, the wrapper will be blessed into the same package.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
