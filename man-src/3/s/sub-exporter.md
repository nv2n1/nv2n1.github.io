---
title: "Sub::Exporter(3)"
name: "sub-exporter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter/"
description: "Sub::Exporter – a sophisticated exporter for custom-built routines"
---

<p>Sub::Exporter – a sophisticated exporter for custom-built routines</p> <h2>VERSION</h2>
<p>version 0.990</p> <h2>SYNOPSIS</h2>
<p>Sub::Exporter must be used in two places. First, in an exporting module:</p><pre><code>  # in the exporting module:
  package Text::Tweaker;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [
      qw(squish titlecase), # always works the same way
      reformat =&gt; \&amp;build_reformatter, # generator to build exported function
      trim     =&gt; \&amp;build_trimmer,
      indent   =&gt; \&amp;build_indenter,
    ],
    collectors =&gt; [ 'defaults' ],
  };</code></pre><p>Then, in an importing module:</p><pre><code>  # in the importing module:
  use Text::Tweaker
    'squish',
    indent   =&gt; { margin =&gt; 5 },
    reformat =&gt; { width =&gt; 79, justify =&gt; 'full', -as =&gt; 'prettify_text' },
    defaults =&gt; { eol =&gt; 'CRLF' };</code></pre><p>With this setup, the importing module ends up with three routines: "squish", "indent", and "prettify_text". The latter two have been built to the specifications of the importer -- they are not just copies of the code in the exporting package.</p><h2>DESCRIPTION</h2>
<p><b>ACHTUNG!</b> If you're not familiar with Exporter or exporting, read Sub::Exporter::Tutorial first!</p> <h3>Why Generators?</h3>
<p>The biggest benefit of Sub::Exporter over existing exporters (including the ubiquitous Exporter.pm) is its ability to build new coderefs for export, rather than to simply export code identical to that found in the exporting package.</p>
<p>If your module's consumers get a routine that works like this:</p>

<pre>  use Data::Analyze qw(analyze);
  my $value = analyze($data, $tolerance, $passes);
</pre>
<p>and they constantly pass only one or two different set of values for the non-$data arguments, your code can benefit from Sub::Exporter. By writing a simple generator, you can let them do this, instead:</p>

<pre>  use Data::Analyze
    analyze =&gt; { tolerance =&gt; 0.10, passes =&gt; 10, -as =&gt; analyze10 },
    analyze =&gt; { tolerance =&gt; 0.15, passes =&gt; 50, -as =&gt; analyze50 };
  my $value = analyze10($data);
</pre>
<p>The package with the generator for that would look something like this:</p>

<pre>  package Data::Analyze;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [
      analyze =&gt; \&amp;build_analyzer,
    ],
  };
  sub build_analyzer {
    my ($class, $name, $arg) = @_;
    return sub {
      my $data      = shift;
      my $tolerance = shift || $arg-&gt;{tolerance}; 
      my $passes    = shift || $arg-&gt;{passes}; 
      analyze($data, $tolerance, $passes);
    }
  }
</pre>
<p>Your module's user now has to do less work to benefit from it -- and remember, you're often your own user! Investing in customized subroutines is an investment in future laziness.</p>
<p>This also avoids a common form of ugliness seen in many modules: package-level configuration. That is, you might have seen something like the above implemented like so:</p>

<pre>  use Data::Analyze qw(analyze);
  $Data::Analyze::default_tolerance = 0.10;
  $Data::Analyze::default_passes    = 10;
</pre>
<p>This might save time, until you have multiple modules using Data::Analyze. Because there is only one global configuration, they step on each other's toes and your code begins to have mysterious errors.</p>
<p>Generators can also allow you to export class methods to be called as subroutines:</p>

<pre>  package Data::Methodical;
  use Sub::Exporter -setup =&gt; { exports =&gt; { some_method =&gt; \&amp;_curry_class } };
  sub _curry_class {
    my ($class, $name) = @_;
    sub { $class-&gt;$name(@_); };
  }
</pre>
<p>Because of the way that exporters and Sub::Exporter work, any package that inherits from Data::Methodical can inherit its exporter and override its &quot;some_method&quot;. If a user imports &quot;some_method&quot; from that package, he'll receive a subroutine that calls the method on the subclass, rather than on Data::Methodical itself. Keep in mind that if you re-setup Sub::Exporter in a package that inherits from Data::Methodical you will, of course, be entirely replacing the exporter from Data::Methodical. &quot;import&quot; is a method, and is hidden by the same means as any other method.</p> <h3>Other Customizations</h3>
<p>Building custom routines with generators isn't the only way that Sub::Exporters allows the importing code to refine its use of the exported routines. They may also be renamed to avoid naming collisions.</p>
<p>Consider the following code:</p>

<pre>  # this program determines to which circle of Hell you will be condemned
  use Morality qw(sin virtue); # for calculating viciousness
  use Math::Trig qw(:all);     # for dealing with circles
</pre>
<p>The programmer has inadvertently imported two &quot;sin&quot; routines. The solution, in Exporter.pm-based modules, would be to import only one and then call the other by its fully-qualified name. Alternately, the importer could write a routine that did so, or could mess about with typeglobs.</p>
<p>How much easier to write:</p>

<pre>  # this program determines to which circle of Hell you will be condemned
  use Morality qw(virtue), sin =&gt; { -as =&gt; 'offense' };
  use Math::Trig -all =&gt; { -prefix =&gt; 'trig_' };
</pre>
<p>and to have at one's disposal &quot;offense&quot; and &quot;trig_sin&quot; -- not to mention &quot;trig_cos&quot; and &quot;trig_tan&quot;.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXPORTER CONFIGURATION</h2>
<p>You can configure an exporter for your package by using Sub::Exporter like so:</p>

<pre>  package Tools;
  use Sub::Exporter
    -setup =&gt; { exports =&gt; [ qw(function1 function2 function3) ] };
</pre>
<p>This is the simplest way to use the exporter, and is basically equivalent to this:</p>

<pre>  package Tools;
  use base qw(Exporter);
  our @EXPORT_OK = qw(function1 function2 function3);
</pre>
<p>Any basic use of Sub::Exporter will look like this:</p>

<pre>  package Tools;
  use Sub::Exporter -setup =&gt; \%config;
</pre>
<p>The following keys are valid in %config:</p>

<pre>  exports - a list of routines to provide for exporting; each routine may be
            followed by generator
  groups  - a list of groups to provide for exporting; each must be followed by
            either (a) a list of exports, possibly with arguments for each
            export, or (b) a generator
  collectors - a list of names into which values are collected for use in
               routine generation; each name may be followed by a validator
</pre>
<p>In addition to the basic options above, a few more advanced options may be passed:</p>

<pre>  into_level - how far up the caller stack to look for a target (default 0)
  into       - an explicit target (package) into which to export routines
</pre>
<p>In other words: Sub::Exporter installs a &quot;import&quot; routine which, when called, exports routines to the calling namespace. The &quot;into&quot; and &quot;into_level&quot; options change where those exported routines are installed.</p>

<pre>  generator  - a callback used to produce the code that will be installed
               default: Sub::Exporter::default_generator
  installer  - a callback used to install the code produced by the generator
               default: Sub::Exporter::default_installer
</pre>
<p>For information on how these callbacks are used, see the documentation for &quot;default_generator&quot; and &quot;default_installer&quot;.</p> <h3>Export Configuration</h3>
<p>The &quot;exports&quot; list may be provided as an array reference or a hash reference. The list is processed in such a way that the following are equivalent:</p>

<pre>  { exports =&gt; [ qw(foo bar baz), quux =&gt; \&amp;quux_generator ] }
  { exports =&gt;
    { foo =&gt; undef, bar =&gt; undef, baz =&gt; undef, quux =&gt; \&amp;quux_generator } }
</pre>
<p>Generators are code that return coderefs. They are called with four parameters:</p>

<pre>  $class - the class whose exporter has been called (the exporting class)
  $name  - the name of the export for which the routine is being build
 \%arg   - the arguments passed for this export
 \%col   - the collections for this import
</pre>
<p>Given the configuration in the &quot;SYNOPSIS&quot;, the following &quot;use&quot; statement:</p>

<pre>  use Text::Tweaker
    reformat =&gt; { -as =&gt; 'make_narrow', width =&gt; 33 },
    defaults =&gt; { eol =&gt; 'CR' };
</pre>
<p>would result in the following call to &amp;build_reformatter:</p>

<pre>  my $code = build_reformatter(
    'Text::Tweaker',
    'reformat',
    { width =&gt; 33 }, # note that -as is not passed in
    { defaults =&gt; { eol =&gt; 'CR' } },
  );
</pre>
<p>The returned coderef ($code) would then be installed as &quot;make_narrow&quot; in the calling package.</p>
<p>Instead of providing a coderef in the configuration, a reference to a method name may be provided. This method will then be called on the invocant of the &quot;import&quot; method. (In this case, we do not pass the $class parameter, as it would be redundant.)</p> <h3>Group Configuration</h3>
<p>The &quot;groups&quot; list can be passed in the same forms as &quot;exports&quot;. Groups must have values to be meaningful, which may either list exports that make up the group (optionally with arguments) or may provide a way to build the group.</p>
<p>The simpler case is the first: a group definition is a list of exports. Here's the example that could go in exporter in the &quot;SYNOPSIS&quot;.</p>

<pre>  groups  =&gt; {
    default    =&gt; [ qw(reformat) ],
    shorteners =&gt; [ qw(squish trim) ],
    email_safe =&gt; [
      'indent',
      reformat =&gt; { -as =&gt; 'email_format', width =&gt; 72 }
    ],
  },
</pre>
<p>Groups are imported by specifying their name prefixed be either a dash or a colon. This line of code would import the &quot;shorteners&quot; group:</p>

<pre>  use Text::Tweaker qw(-shorteners);
</pre>
<p>Arguments passed to a group when importing are merged into the groups options and passed to any relevant generators. Groups can contain other groups, but looping group structures are ignored.</p>
<p>The other possible value for a group definition, a coderef, allows one generator to build several exportable routines simultaneously. This is useful when many routines must share enclosed lexical variables. The coderef must return a hash reference. The keys will be used as export names and the values are the subs that will be exported.</p>
<p>This example shows a simple use of the group generator.</p>

<pre>  package Data::Crypto;
  use Sub::Exporter -setup =&gt; { groups =&gt; { cipher =&gt; \&amp;build_cipher_group } };
  sub build_cipher_group {
    my ($class, $group, $arg) = @_;
    my ($encode, $decode) = build_codec($arg-&gt;{secret});
    return { cipher =&gt; $encode, decipher =&gt; $decode };
  }
</pre>
<p>The &quot;cipher&quot; and &quot;decipher&quot; routines are built in a group because they are built together by code which encloses their secret in their environment.</p>
<p><i>Default Groups</i></p>
<p>If a module that uses Sub::Exporter is &quot;use&quot;d with no arguments, it will try to export the group named &quot;default&quot;. If that group has not been specifically configured, it will be empty, and nothing will happen.</p>
<p>Another group is also created if not defined: &quot;all&quot;. The &quot;all&quot; group contains all the exports from the exports list.</p> <h3>Collector Configuration</h3>
<p>The &quot;collectors&quot; entry in the exporter configuration gives names which, when found in the import call, have their values collected and passed to every generator.</p>
<p>For example, the &quot;build_analyzer&quot; generator that we saw above could be rewritten as:</p>

<pre> sub build_analyzer {
   my ($class, $name, $arg, $col) = @_;
   return sub {
     my $data      = shift;
     my $tolerance = shift || $arg-&gt;{tolerance} || $col-&gt;{defaults}{tolerance}; 
     my $passes    = shift || $arg-&gt;{passes}    || $col-&gt;{defaults}{passes}; 
     analyze($data, $tolerance, $passes);
   }
 }
</pre>
<p>That would allow the importer to specify global defaults for his imports:</p>

<pre>  use Data::Analyze
    'analyze',
    analyze  =&gt; { tolerance =&gt; 0.10, -as =&gt; analyze10 },
    analyze  =&gt; { tolerance =&gt; 0.15, passes =&gt; 50, -as =&gt; analyze50 },
    defaults =&gt; { passes =&gt; 10 };
  my $A = analyze10($data);     # equivalent to analyze($data, 0.10, 10);
  my $C = analyze50($data);     # equivalent to analyze($data, 0.15, 50);
  my $B = analyze($data, 0.20); # equivalent to analyze($data, 0.20, 10);
</pre>
<p>If values are provided in the &quot;collectors&quot; list during exporter setup, they must be code references, and are used to validate the importer's values. The validator is called when the collection is found, and if it returns false, an exception is thrown. We could ensure that no one tries to set a global data default easily:</p>

<pre>  collectors =&gt; { defaults =&gt; sub { return (exists $_[0]-&gt;{data}) ? 0 : 1 } }
</pre>
<p>Collector coderefs can also be used as hooks to perform arbitrary actions before anything is exported.</p>
<p>When the coderef is called, it is passed the value of the collection and a hashref containing the following entries:</p>

<pre>  name        - the name of the collector
  config      - the exporter configuration (hashref)
  import_args - the arguments passed to the exporter, sans collections (aref)
  class       - the package on which the importer was called
  into        - the package into which exports will be exported
</pre>
<p>Collectors with all-caps names (that is, made up of underscore or capital A through Z) are reserved for special use. The only currently implemented special collector is &quot;INIT&quot;, whose hook (if present in the exporter configuration) is always run before any other hook.</p> <h2>CALLING THE EXPORTER</h2>
<p>Arguments to the exporter (that is, the arguments after the module name in a &quot;use&quot; statement) are parsed as follows:</p>
<p>First, the collectors gather any collections found in the arguments. Any reference type may be given as the value for a collector. For each collection given in the arguments, its validator (if any) is called.</p>
<p>Next, groups are expanded. If the group is implemented by a group generator, the generator is called. There are two special arguments which, if given to a group, have special meaning:</p>

<pre>  -prefix - a string to prepend to any export imported from this group
  -suffix - a string to append to any export imported from this group
</pre>
<p>Finally, individual export generators are called and all subs, generated or otherwise, are installed in the calling package. There is only one special argument for export generators:</p>

<pre>  -as     - where to install the exported sub
</pre>
<p>Normally, &quot;-as&quot; will contain an alternate name for the routine. It may, however, contain a reference to a scalar. If that is the case, a reference the generated routine will be placed in the scalar referenced by &quot;-as&quot;. It will not be installed into the calling package.</p> <h3>Special Exporter Arguments</h3>
<p>The generated exporter accept some special options, which may be passed as the first argument, in a hashref.</p>
<p>These options are:</p>

<pre>  into_level
  into
  generator
  installer
</pre>
<p>These override the same-named configuration options described in &quot;EXPORTER CONFIGURATION&quot;.</p> <h2>SUBROUTINES</h2> <h3>setup_exporter</h3>
<p>This routine builds and installs an &quot;import&quot; routine. It is called with one argument, a hashref containing the exporter configuration. Using this, it builds an exporter and installs it into the calling package with the name &quot;import.&quot; In addition to the normal exporter configuration, a few named arguments may be passed in the hashref:</p>

<pre>  into       - into what package should the exporter be installed
  into_level - into what level up the stack should the exporter be installed
  as         - what name should the installed exporter be given
</pre>
<p>By default the exporter is installed with the name &quot;import&quot; into the immediate caller of &quot;setup_exporter&quot;. In other words, if your package calls &quot;setup_exporter&quot; without providing any of the three above arguments, it will have an &quot;import&quot; routine installed.</p>
<p>Providing both &quot;into&quot; and &quot;into_level&quot; will cause an exception to be thrown.</p>
<p>The exporter is built by &quot;build_exporter&quot;.</p> <h3>build_exporter</h3>
<p>Given a standard exporter configuration, this routine builds and returns an exporter -- that is, a subroutine that can be installed as a class method to perform exporting on request.</p>
<p>Usually, this method is called by &quot;setup_exporter&quot;, which then installs the exporter as a package's import routine.</p> <h3>default_generator</h3>
<p>This is Sub::Exporter's default generator. It takes bits of configuration that have been gathered during the import and turns them into a coderef that can be installed.</p>

<pre>  my $code = default_generator(\%arg);
</pre>
<p>Passed arguments are:</p>

<pre>  class - the class on which the import method was called
  name  - the name of the export being generated
  arg   - the arguments to the generator
  col   - the collections
  generator - the generator to be used to build the export (code or scalar ref)
</pre> <h3>default_installer</h3>
<p>This is Sub::Exporter's default installer. It does what Sub::Exporter promises: it installs code into the target package.</p>

<pre>  default_installer(\%arg, \@to_export);
</pre>
<p>Passed arguments are:</p>

<pre>  into - the package into which exports should be delivered
</pre>
<p>@to_export is a list of name/value pairs. The default exporter assigns code (the values) to named slots (the names) in the given package. If the name is a scalar reference, the scalar reference is made to point to the code reference instead.</p> <h2>EXPORTS</h2>
<p>Sub::Exporter also offers its own exports: the &quot;setup_exporter&quot; and &quot;build_exporter&quot; routines described above. It also provides a special &quot;setup&quot; collector, which will set up an exporter using the parameters passed to it.</p>
<p>Note that the &quot;setup&quot; collector (seen in examples like the &quot;SYNOPSIS&quot; above) uses &quot;build_exporter&quot;, not &quot;setup_exporter&quot;. This means that the special arguments like &quot;into&quot; and &quot;as&quot; for &quot;setup_exporter&quot; are not accepted here. Instead, you may write something like:</p>

<pre>  use Sub::Exporter
    { into =&gt; 'Target::Package' },
    -setup =&gt; {
      -as     =&gt; 'do_import',
      exports =&gt; [ ... ],
    }
  ;
</pre>
<p>Finding a good reason for wanting to do this is left as an exercise for the reader.</p> <h2>COMPARISONS</h2>
<p>There are a whole mess of exporters on the CPAN. The features included in Sub::Exporter set it apart from any existing Exporter. Here's a summary of some other exporters and how they compare.</p>
<ul> <li>Exporter and co. <p>This is the standard Perl exporter. Its interface is a little clunky, but it's fast and ubiquitous. It can do some things that Sub::Exporter can't: it can export things other than routines, it can import &quot;everything in this group except this symbol,&quot; and some other more esoteric things. These features seem to go nearly entirely unused.</p> <p>It always exports things exactly as they appear in the exporting module; it can't rename or customize routines. Its groups (&quot;tags&quot;) can't be nested.</p> <p>Exporter::Lite is a whole lot like Exporter, but it does significantly less: it supports exporting symbols, but not groups, pattern matching, or negation.</p> <p>The fact that Sub::Exporter can't export symbols other than subroutines is a good idea, not a missing feature.</p> <p>For simple uses, setting up Sub::Exporter is about as easy as Exporter. For complex uses, Sub::Exporter makes hard things possible, which would not be possible with Exporter.</p> <p>When using a module that uses Sub::Exporter, users familiar with Exporter will probably see no difference in the basics. These two lines do about the same thing in whether the exporting module uses Exporter or Sub::Exporter.</p>  <pre>  use Some::Module qw(foo bar baz);
  use Some::Module qw(foo :bar baz);
    </pre> <p>The definition for exporting in Exporter.pm might look like this:</p>  <pre>  package Some::Module;
  use base qw(Exporter);
  our @EXPORT_OK   = qw(foo bar baz quux);
  our %EXPORT_TAGS = (bar =&gt; [ qw(bar baz) ]);
    </pre> <p>Using Sub::Exporter, it would look like this:</p>  <pre>  package Some::Module;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ qw(foo bar baz quux) ],
    groups  =&gt; { bar =&gt; [ qw(bar baz) ]}
  };
    </pre> <p>Sub::Exporter respects inheritance, so that a package may export inherited routines, and will export the most inherited version. Exporting methods without currying away the invocant is a bad idea, but Sub::Exporter allows you to do just that -- and anyway, there are other uses for this feature, like packages of exported subroutines which use inheritance specifically to allow more specialized, but similar, packages.</p> <p>Exporter::Easy provides a wrapper around the standard Exporter. It makes it simpler to build groups, but doesn't provide any more functionality. Because it is a front-end to Exporter, it will store your exporter's configuration in global package variables.</p> </li> <li>Attribute-Based Exporters <p>Some exporters use attributes to mark variables to export. Exporter::Simple supports exporting any kind of symbol, and supports groups. Using a module like Exporter or Sub::Exporter, it's easy to look at one place and see what is exported, but it's impossible to look at a variable definition and see whether it is exported by that alone. Exporter::Simple makes this trade in reverse: each variable's declaration includes its export definition, but there is no one place to look to find a manifest of exports.</p> <p>More importantly, Exporter::Simple does not add any new features to those of Exporter. In fact, like Exporter::Easy, it is just a front-end to Exporter, so it ends up storing its configuration in global package variables. (This means that there is one place to look for your exporter's manifest, actually. You can inspect the @EXPORT package variables, and other related package variables, at runtime.)</p> <p>Perl6::Export isn't actually attribute based, but looks similar. Its syntax is borrowed from Perl 6, and implemented by a source filter. It is a prototype of an interface that is still being designed. It should probably be avoided for production work. On the other hand, Perl6::Export::Attrs implements Perl 6-like exporting, but translates it into Perl 5 by providing attributes.</p> </li> <li>Other Exporters <p>Exporter::Renaming wraps the standard Exporter to allow it to export symbols with changed names.</p> <p>Class::Exporter performs a special kind of routine generation, giving each importing package an instance of your class, and then exporting the instance's methods as normal routines. (Sub::Exporter, of course, can easily emulate this behavior, as shown above.)</p> <p>Exporter::Tidy implements a form of renaming (using its &quot;_map&quot; argument) and of prefixing, and implements groups. It also avoids using package variables for its configuration.</p> </li>
</ul> <h2>TODO</h2>
<ul> <li>write a set of longer, more demonstrative examples</li> <li>solidify the &quot;custom exporter&quot; interface (see &amp;default_exporter)</li> <li>add an &quot;always&quot; group</li>
</ul> <h2>THANKS</h2>
<p>Hans Dieter Pearcey provided helpful advice while I was writing Sub::Exporter. Ian Langworth and Shawn Sorichetti asked some good questions and helped me improve my documentation quite a bit. Yuval Kogman helped me find a bunch of little problems.</p>
<p>Thanks, friends!</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>everybody &lt;evrybod@gmail.com&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li> <li>Yves Orton &lt;demerphq@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
