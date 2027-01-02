---
title: "Sub::Exporter::GlobExporter(3)"
name: "sub-exporter-globexporter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-globexporter/"
description: "Sub::Exporter::GlobExporter – export shared globs with Sub::Exporter collectors"
---

<p>Sub::Exporter::GlobExporter – export shared globs with Sub::Exporter collectors</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<p>First, you write something that exports globs:</p><pre><code>  package Shared::Symbol;
  use Sub::Exporter;
  use Sub::Exporter::GlobExport qw(glob_exporter);
  use Sub::Exporter -setup =&gt; {
    ...
    collectors =&gt; { '$Symbol' =&gt; glob_exporter(Symbol =&gt; \'_shared_globref') },
  };
  sub _shared_globref { return \*Common }</code></pre><p>Now other code can import $Symbol and get their *Symbol made an alias to *Shared::Symbol::Common.</p><p>If you don't know what this means or why you'd want to do it, you may want to stop reading now.</p><p>The other class can do something like this:</p><pre><code>  use Shared::Symbol '$Symbol';
  print $Symbol; # prints the scalar entry of *Shared::Symbol::Common</code></pre><p>...or...</p><pre><code>  use Shared::Symbol '$Symbol' =&gt; { -as =&gt; 'SharedSymbol' };
  print $SharedSymbol; # prints the scalar entry of *Shared::Symbol::Common</code></pre><p>...or...</p><pre><code>  my $glob;
  use Shared::Symbol '$Symbol' =&gt; { -as =&gt; \$glob };
  print $$glob; # prints the scalar entry of *Shared::Symbol::Common</code></pre><h2>OVERVIEW</h2>
<p>Sub::Exporter::GlobExporter provides only one routine, &quot;glob_exporter&quot;, which may be called either by its full name or may be imported on request.</p>

<pre>  my $exporter = glob_exporter( $default_name, $globref_locator );
</pre>
<p>The routine returns a collection validator that will export a glob into the importing package. It will export it under the name $default_name, unless an alternate name is given (as shown above). The glob that is installed is specified by the $globref_locator, which can be either the globref itself, or a reference to a string which will be called on the exporter</p>
<p>For an example, see the &quot;SYNOPSIS&quot;, in which a method is defined to produce the globref to share. This allows the glob-exporting package to be subclassed, so the subclass may choose to either re-use the same glob when exporting or to export a new one.</p>
<p>If there are entries in the arguments to the globref-exporting collector <i>other</i> than those beginning with a dash, a hashref of them will be passed to the globref locator. In other words, if we were to write this:</p>

<pre>  use Shared::Symbol '$Symbol' =&gt; { arg =&gt; 1, -as =&gt; 2 };
</pre>
<p>It would result in a call like the following:</p>

<pre>  my $globref = Shared::Symbol-&gt;_shared_globref({ arg =&gt; 1 });
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
