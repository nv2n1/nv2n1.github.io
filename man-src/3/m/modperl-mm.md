---
title: "ModPerl::MM(3)"
name: "modperl-mm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-mm/"
description: "ModPerl::MM – A \"subclass\" of ExtUtils::MakeMaker for mod_perl 2.0"
---

<p>ModPerl::MM -- A &quot;subclass&quot; of ExtUtils::MakeMaker for mod_perl 2.0</p> <h2>Synopsis</h2>
<pre><code>  use ModPerl::MM;
  
  # ModPerl::MM takes care of doing all the dirty job of overriding 
  ModPerl::MM::WriteMakefile(...);
  # if there is a need to extend the default methods 
  sub MY::constants {
      my $self = shift;
      $self-&gt;ModPerl::MM::MY::constants;
      # do something else;
  }
  # or prevent overriding completely
  sub MY::constants { shift-&gt;MM::constants(@_); }";
  # override the default value of WriteMakefile's attribute
  my $extra_inc = "/foo/include";
  ModPerl::MM::WriteMakefile(
      ...
      INC =&gt; $extra_inc,
      ...
  );
  # extend the default value of WriteMakefile's attribute
  my $extra_inc = "/foo/include";
  ModPerl::MM::WriteMakefile(
      ...
      INC =&gt; join " ", $extra_inc, ModPerl::MM::get_def_opt('INC'),
      ...
  );</code></pre><h2>Description</h2>
<p>&quot;ModPerl::MM&quot; is a &quot;subclass&quot; of &quot;ExtUtils::MakeMaker&quot; for mod_perl 2.0, to a degree of sub-classability of &quot;ExtUtils::MakeMaker&quot;.</p>
<p>When ModPerl::MM::WriteMakefile() is used instead of ExtUtils::MakeMaker::WriteMakefile(), &quot;ModPerl::MM&quot; overrides several &quot;ExtUtils::MakeMaker&quot; methods behind the scenes and supplies default WriteMakefile() arguments adjusted for mod_perl 2.0 build. It's written in such a way so that normally 3rd party module developers for mod_perl 2.0, don't need to mess with <i>Makefile.PL</i> at all.</p> <h2>&quot;MY::&quot; Default Methods</h2>
<p>&quot;ModPerl::MM&quot; overrides method <i>foo</i> as long as <i>Makefile.PL</i> hasn't already specified a method <i>MY::foo</i>. If the latter happens, &quot;ModPerl::MM&quot; will DWIM and do nothing.</p>
<p>In case the functionality of &quot;ModPerl::MM&quot; methods needs to be extended, rather than completely overridden, the &quot;ModPerl::MM&quot; methods can be called internally. For example if you need to modify constants in addition to the modifications applied by &quot;ModPerl::MM::MY::constants&quot;, call the &quot;ModPerl::MM::MY::constants&quot; method (notice that it resides in the package &quot;ModPerl::MM::MY&quot; and not &quot;ModPerl::MM&quot;), then do your extra manipulations on constants:</p>

<pre>  # if there is a need to extend the methods 
  sub MY::constants {
      my $self = shift;
      $self-&gt;ModPerl::MM::MY::constants;
      # do something else;
  }
</pre>
<p>In certain cases a developers may want to prevent from &quot;ModPerl::MM&quot; to override certain methods. In that case an explicit override in <i>Makefile.PL</i> will do the job. For example if you don't want the constants() method to be overridden by &quot;ModPerl::MM&quot;, add to your <i>Makefile.PL</i>:</p>

<pre>  sub MY::constants { shift-&gt;MM::constants(@_); }&quot;;
</pre>
<p>&quot;ModPerl::MM&quot; overrides the following methods:</p> <h3>&quot;ModPerl::MM::MY::post_initialize&quot;</h3>
<p>This method is deprecated.</p> <h2>WriteMakefile() Default Arguments</h2>
<p>&quot;ModPerl::MM::WriteMakefile&quot; supplies default arguments such as &quot;INC&quot; and &quot;TYPEMAPS&quot; unless they weren't passed to &quot;ModPerl::MM::WriteMakefile&quot; from <i>Makefile.PL</i>.</p>
<p>If the default values aren't satisfying these should be overridden in <i>Makefile.PL</i>. For example to supply an empty INC, explicitly set the argument in <i>Makefile.PL</i>.</p>

<pre>  ModPerl::MM::WriteMakefile(
      ...
      INC =&gt; '',
      ...
  );
</pre>
<p>If instead of fully overriding the default arguments, you want to extend or modify them, they can be retrieved using the ModPerl::MM::get_def_opt() function. The following example appends an extra value to the default &quot;INC&quot; attribute:</p>

<pre>  my $extra_inc = &quot;/foo/include&quot;;
  ModPerl::MM::WriteMakefile(
      ...
      INC =&gt; join &quot; &quot;, $extra_inc, ModPerl::MM::get_def_opt('INC'),
      ...
  );
</pre>
<p>&quot;ModPerl::MM&quot; supplies default values for the following &quot;ModPerl::MM::WriteMakefile&quot; attributes:</p> <h3>&quot;CCFLAGS&quot;</h3> <h3>&quot;LIBS&quot;</h3> <h3>&quot;INC&quot;</h3> <h3>&quot;OPTIMIZE&quot;</h3> <h3>&quot;LDDLFLAGS&quot;</h3> <h3>&quot;TYPEMAPS&quot;</h3> <h3>&quot;dynamic_lib&quot;</h3>
<p><i>&quot;OTHERLDFLAGS&quot;</i><i></i></p>

<pre>  dynamic_lib =&gt; { OTHERLDFLAGS =&gt; ... }
</pre> <h3>&quot;macro&quot;</h3>
<p><i>&quot;MOD_INSTALL&quot;</i><i></i></p>

<pre>  macro =&gt; { MOD_INSTALL =&gt; ... }
</pre>
<p>makes sure that Apache-Test/ is added to @INC.</p> <h2>Public API</h2>
<p>The following functions are a part of the public API. They are described elsewhere in this document.</p> <h3>WriteMakefile()</h3>
<pre>  ModPerl::MM::WriteMakefile(...);
</pre> <h3>get_def_opt()</h3>
<pre>  my $def_val = ModPerl::MM::get_def_opt($key);
</pre>
