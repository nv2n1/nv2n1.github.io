---
title: "Sub::Exporter::Util(3)"
name: "sub-exporter-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-util/"
description: "Sub::Exporter::Util – utilities to make Sub::Exporter easier"
---

<p>Sub::Exporter::Util – utilities to make Sub::Exporter easier</p> <h2>VERSION</h2>
<p>version 0.990</p> <h2>DESCRIPTION</h2>
<p>This module provides a number of utility functions for performing common or useful operations when setting up a Sub::Exporter configuration. All of the utilities may be exported, but none are by default.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>THE UTILITIES</h2> <h3>curry_method</h3>
<pre>  exports =&gt; {
    some_method =&gt; curry_method,
  }
</pre>
<p>This utility returns a generator which will produce an invocant-curried version of a method. In other words, it will export a method call with the exporting class built in as the invocant.</p>
<p>A module importing the code some the above example might do this:</p>

<pre>  use Some::Module qw(some_method);
  my $x = some_method;
</pre>
<p>This would be equivalent to:</p>

<pre>  use Some::Module;
  my $x = Some::Module-&gt;some_method;
</pre>
<p>If Some::Module is subclassed and the subclass's import method is called to import &quot;some_method&quot;, the subclass will be curried in as the invocant.</p>
<p>If an argument is provided for &quot;curry_method&quot; it is used as the name of the curried method to export. This means you could export a Widget constructor like this:</p>

<pre>  exports =&gt; { widget =&gt; curry_method('new') }
</pre>
<p>This utility may also be called as &quot;curry_class&quot;, for backwards compatibility.</p> <h3>curry_chain</h3>
<p>&quot;curry_chain&quot; behaves like &quot;curry_method&quot;, but is meant for generating exports that will call several methods in succession.</p>

<pre>  exports =&gt; {
    reticulate =&gt; curry_chain(
      new =&gt; gather_data =&gt; analyze =&gt; [ detail =&gt; 100 ] =&gt; 'results'
    ),
  }
</pre>
<p>If imported from Spliner, calling the &quot;reticulate&quot; routine will be equivalent to:</p>

<pre>  Spliner-&gt;new-&gt;gather_data-&gt;analyze(detail =&gt; 100)-&gt;results;
</pre>
<p>If any method returns something on which methods may not be called, the routine croaks.</p>
<p>The arguments to &quot;curry_chain&quot; form an optlist. The names are methods to be called and the arguments, if given, are arrayrefs to be dereferenced and passed as arguments to those methods. &quot;curry_chain&quot; returns a generator like those expected by Sub::Exporter.</p>
<p><b>Achtung!</b> at present, there is no way to pass arguments from the generated routine to the method calls. This will probably be solved in future revisions by allowing the opt list's values to be subroutines that will be called with the generated routine's stack.</p> <h3>merge_col</h3>
<pre>  exports =&gt; {
    merge_col(defaults =&gt; {
      twiddle =&gt; \'_twiddle_gen',
      tweak   =&gt; \&amp;_tweak_gen,
    }),
  }
</pre>
<p>This utility wraps the given generator in one that will merge the named collection into its args before calling it. This means that you can support a &quot;default&quot; collector in multiple exports without writing the code each time.</p>
<p>You can specify as many pairs of collection names and generators as you like.</p> <h3>mixin_installer</h3>
<pre>  use Sub::Exporter -setup =&gt; {
    installer =&gt; Sub::Exporter::Util::mixin_installer,
    exports   =&gt; [ qw(foo bar baz) ],
  };
</pre>
<p>This utility returns an installer that will install into a superclass and adjust the ISA importing class to include the newly generated superclass.</p>
<p>If the target of importing is an object, the hierarchy is reversed: the new class will be ISA the object's class, and the object will be reblessed.</p>
<p><b>Prerequisites</b>: This utility requires that Package::Generator be installed.</p> <h3>like</h3>
<p>It's a collector that adds imports for anything like given regex.</p>
<p>If you provide this configuration:</p>

<pre>  exports    =&gt; [ qw(igrep imap islurp exhausted) ],
  collectors =&gt; { -like =&gt; Sub::Exporter::Util::like },
</pre>
<p>A user may import from your module like this:</p>

<pre>  use Your::Iterator -like =&gt; qr/^i/; # imports igre, imap, islurp
</pre>
<p>or</p>

<pre>  use Your::Iterator -like =&gt; [ qr/^i/ =&gt; { -prefix =&gt; 'your_' } ];
</pre>
<p>The group-like prefix and suffix arguments are respected; other arguments are passed on to the generators for matching exports.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
