---
title: "Exporter::Tiny::Manual::Exporting(3)"
name: "exporter-tiny-manual-exporting"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tiny-manual-exporting/"
description: "Exporter::Tiny::Manual::Exporting – creating an exporter using Exporter::Tiny"
---

<p>Exporter::Tiny::Manual::Exporting – creating an exporter using Exporter::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>Read Exporter::Tiny::Manual::QuickStart first!</code></pre><h2>DESCRIPTION</h2>
<p>Simple configuration works the same as Exporter; inherit from Exporter::Tiny, and use the @EXPORT, @EXPORT_OK, and %EXPORT_TAGS package variables to list subs to export.</p>
<p>Unlike Exporter, Exporter::Tiny performs most of its internal duties (including resolution of tag names to sub names, resolution of sub names to coderefs, and installation of coderefs into the target package) as <b>method calls</b>, which means that your module (which is a subclass of Exporter::Tiny) can override them to provide interesting behaviour.</p> <h3>Advanced Tag Stuff</h3>
<p>You can define tags using other tags:</p>

<pre>   use Exporter::Shiny qw(
      black white red green blue cyan magenta yellow
   );
   
   our %EXPORT_TAGS = (
      rgb        =&gt; [qw( red green blue )],
      cym        =&gt; [qw( cyan magenta yellow )],
      cymk       =&gt; [qw( black :cym )],
      monochrome =&gt; [qw( black white )],
      all        =&gt; [qw( :rgb :cymk :monochrome )],
   );
</pre>
<p><b>CAVEAT:</b> If you create a cycle in the tags, this could put Exporter::Tiny into an infinite loop expanding the tags. Don't do that.</p> <h3>More on Generators</h3>
<p>Exporter::Tiny has always allowed exported subs to be generated (like Sub::Exporter), but until version 0.025 did not have an especially nice API for it.</p>
<p>Now, it's easy. If you want to generate a sub &quot;foo&quot; to export, list it in @EXPORT or @EXPORT_OK as usual, and then simply give your exporter module a class method called &quot;_generate_foo&quot;.</p>

<pre>   push @EXPORT_OK, 'foo';
   
   sub _generate_foo {
      my $class = shift;
      my ($name, $args, $globals) = @_;
      
      return sub {
         ...;
      }
   }
</pre>
<p>We showed how to do that in Exporter::Tiny::Manual::QuickStart, but one thing we didn't show was that $globals gets passed in there. This is the global options hash, as described in Exporter::Tiny::Manual::Importing. It can often be useful. In particular it will tell you what package the generated sub is destined to be installed into.</p>
<p>To generate non-code symbols, name your generators like this:</p>

<pre>  sub _generateScalar_Foo { ... }  # generate a symbol $Foo
  sub _generateArray_Bar  { ... }  # generate a symbol @Bar
  sub _generateHash_Baz   { ... }  # generate a symbol %Baz
</pre>
<p>You can also generate tags:</p>

<pre>   my %constants;
   BEGIN {
      %constants = (FOO =&gt; 1, BAR =&gt; 2);
   }
   use constant \%constants;
   
   $EXPORT_TAGS{constants} = sub {
      my $class = shift;
      my ($name, $args, $globals) = @_;
      
      return keys(%constants);
   };
</pre> <h3>Hooks</h3>
<p>Sometimes as well as exporting stuff, you want to do some setup or something.</p>
<p>You can define a couple of class methods in your package, and they'll get called at the appropriate time:</p>

<pre>   package MyUtils;
   
   ...;
   
   sub _exporter_validate_opts {
      my $class = shift;
      my ($globals) = @_;
      
      ...;   # do stuff here
      
      $class-&gt;SUPER::_exporter_validate_opts(@_);
   }
   
   sub _exporter_validate_unimport_opts {
      my $class = shift;
      my ($globals) = @_;
      
      ...;   # do stuff here
      
      $class-&gt;SUPER::_exporter_validate_unimport_opts(@_);
   }
</pre>
<p>The $globals variable is that famous global options hash. In particular, &quot;$globals-&gt;{into}&quot; is useful because it tells you what package has imported you.</p>
<p>As you might have guessed, these methods were originally intended to validate the global options hash, but can be used to perform any general duties before the real exporting work is done.</p> <h3>Overriding Internals</h3>
<p>An important difference between Exporter and Exporter::Tiny is that the latter calls all its internal functions as <i>class methods</i>. This means that your subclass can <i>override them</i> to alter their behaviour.</p>
<p>The following methods are available to be overridden. Despite being named with a leading underscore, they are considered public methods. (The underscore is there to avoid accidentally colliding with any of your own function names.)</p>
<dl> 
<dt>_exporter_validate_opts($globals)</dt> 
<dd>Documented above.</dd> 
<dt>_exporter_validate_unimport_opts($globals)</dt> 
<dd>Documented above.</dd> 
<dt>&quot;_exporter_merge_opts($tag_opts, $globals, @exports)&quot;</dt> 
<dd>Called to merge options which have been provided for a tag into the options provided for the exports that the tag expanded to.</dd> 
<dt>&quot;_exporter_expand_tag($name, $args, $globals)&quot;</dt> 
<dd>This method is called to expand an import tag (e.g. &quot;:constants&quot;). It is passed the tag name (minus the leading &quot;:&quot;), an optional hashref of options (like &quot;{ -prefix =&gt; &quot;foo_&quot; }&quot;), and the global options hashref. <p>It is expected to return a list of ($name, $args) arrayref pairs. These names can be sub names to export, or further tag names (which must have their &quot;:&quot;). If returning tag names, be careful to avoid creating a tag expansion loop!</p> <p>The default implementation uses %EXPORT_TAGS to expand tags, and provides fallbacks for the &quot;:default&quot; and &quot;:all&quot; tags.</p> </dd> 
<dt>&quot;_exporter_expand_regexp($regexp, $args, $globals)&quot;</dt> 
<dd>Like &quot;_exporter_expand_regexp&quot;, but given a regexp-like string instead of a tag name. <p>The default implementation greps through @EXPORT_OK for imports, and the list of already-imported functions for exports.</p> </dd> 
<dt>&quot;_exporter_expand_sub($name, $args, $globals)&quot;</dt> 
<dd>This method is called to translate a sub name to a hash of name =&gt; coderef pairs for exporting to the caller. In general, this would just be a hash with one key and one value, but, for example, Type::Library overrides this method so that &quot;+Foo&quot; gets expanded to:  <pre>   (
      Foo         =&gt; sub { $type },
      is_Foo      =&gt; sub { $type-&gt;check(@_) },
      to_Foo      =&gt; sub { $type-&gt;assert_coerce(@_) },
      assert_Foo  =&gt; sub { $type-&gt;assert_return(@_) },
   )
    </pre> <p>The default implementation checks that the name is allowed to be exported (using the &quot;_exporter_permitted_regexp&quot; method), gets the coderef using the generator if there is one (or by calling &quot;can&quot; on your exporter otherwise) and calls &quot;_exporter_fail&quot; if it's unable to generate or retrieve a coderef.</p> <p>Despite the name, is also called for non-code symbols.</p> </dd> 
<dt>_exporter_permitted_regexp($globals)</dt> 
<dd>This method is called to retrieve a regexp for validating the names of exportable subs. If a sub doesn't match the regexp, then the default implementation of &quot;_exporter_expand_sub&quot; will refuse to export it. (Of course, you may override the default &quot;_exporter_expand_sub&quot;.) <p>The default implementation of this method assembles the regexp from @EXPORT and @EXPORT_OK.</p> </dd> 
<dt>&quot;_exporter_fail($name, $args, $globals)&quot;</dt> 
<dd>Called by &quot;_exporter_expand_sub&quot; if it can't find a coderef to export. <p>The default implementation just throws an exception. But you could emit a warning instead, or just ignore the failed export.</p> <p>If you don't throw an exception then you should be aware that this method is called in list context, and any list it returns will be treated as an &quot;_exporter_expand_sub&quot;-style hash of names and coderefs for export.</p> </dd> 
<dt>&quot;_exporter_install_sub($name, $args, $globals, $coderef)&quot;</dt> 
<dd>This method actually installs the exported sub into its new destination. Its return value is ignored. <p>The default implementation handles sub renaming (i.e. the &quot;-as&quot;, &quot;-prefix&quot; and &quot;-suffix&quot; functions. This method does lot of stuff; if you need to override it, it's probably a good idea to just pre-process the arguments and then call the super method rather than trying to handle all of it yourself.</p> <p>Despite the name, is also called for non-code symbols.</p> </dd> 
<dt>&quot;_exporter_uninstall_sub($name, $args, $globals)&quot;</dt> 
<dd>The opposite of &quot;_exporter_install_sub&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>Exporter::Shiny, Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
