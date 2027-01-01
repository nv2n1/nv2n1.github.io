---
title: "MooseX::Getopt(3)"
name: "moosex-getopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt/"
description: "MooseX::Getopt – A Moose role for processing command line options"
---

<p>MooseX::Getopt – A Moose role for processing command line options</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Moose;
  with 'MooseX::Getopt';
  has 'out' =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  has 'in'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl -in file.input -out file.dump</code></pre><h2>DESCRIPTION</h2>
<p>This is a role which provides an alternate constructor for creating objects using parameters passed in from the command line.</p> <h2>METHODS</h2> <h3>&quot;new_with_options (%params)&quot;</h3>
<p>This method will take a set of default %params and then collect parameters from the command line (possibly overriding those in %params) and then return a newly constructed object.</p>
<p>The special parameter &quot;argv&quot;, if specified should point to an array reference with an array to use instead of @ARGV.</p>
<p>If &quot;GetOptions&quot; in Getopt::Long fails (due to invalid arguments), &quot;new_with_options&quot; will throw an exception.</p>
<p>If Getopt::Long::Descriptive is installed and any of the following command line parameters are passed, the program will exit with usage information (and the option's state will be stored in the help_flag attribute). You can add descriptions for each option by including a <b>documentation</b> option for each attribute to document.</p>

<pre>  -?
  --?
  -h
  --help
  --usage
</pre>
<p>If you have Getopt::Long::Descriptive the &quot;usage&quot; parameter is also passed to &quot;new&quot; as the usage option.</p> <h3>&quot;ARGV&quot;</h3>
<p>This accessor contains a reference to a copy of the @ARGV array as it originally existed at the time of &quot;new_with_options&quot;.</p> <h3>&quot;extra_argv&quot;</h3>
<p>This accessor contains an arrayref of leftover @ARGV elements that Getopt::Long did not parse. Note that the real @ARGV is left untouched.</p>
<p><b>Important</b>: By default, Getopt::Long will reject unrecognized <i>options</i> (that is, options that do not correspond with attributes using the &quot;Getopt&quot; trait). To disable this, and allow options to also be saved in &quot;extra_argv&quot; (for example to pass along to another class's &quot;new_with_options&quot;), you can either enable the &quot;pass_through&quot; option of Getopt::Long for your class: &quot;use Getopt::Long qw(:config pass_through);&quot; or specify a value for MooseX::Getopt::GLD's &quot;getopt_conf&quot; parameter.</p> <h3>&quot;usage&quot;</h3>
<p>This accessor contains the Getopt::Long::Descriptive::Usage object (if Getopt::Long::Descriptive is used).</p> <h3>&quot;help_flag&quot;</h3>
<p>This accessor contains the boolean state of the --help, --usage and --? options (true if any of these options were passed on the command line).</p> <h3>&quot;print_usage_text&quot;</h3>
<p>This method is called internally when the &quot;help_flag&quot; state is true. It prints the text from the &quot;usage&quot; object (see above) to &quot;STDOUT&quot; (and then after this method is called, the program terminates normally). You can apply a method modification (see Moose::Manual::MethodModifiers) if different behaviour is desired, for example to include additional text.</p> <h3>&quot;meta&quot;</h3>
<p>This returns the role meta object.</p> <h3>&quot;process_argv (%params)&quot;</h3>
<p>This does most of the work of &quot;new_with_options&quot;, analyzing the parameters and &quot;argv&quot;, except for actually calling the constructor. It returns a MooseX::Getopt::ProcessedArgv object. &quot;new_with_options&quot; uses this method internally, so modifying this method via subclasses/roles will affect &quot;new_with_options&quot;.</p>
<p>This module attempts to DWIM as much as possible with the command line parameters by introspecting your class's attributes. It will use the name of your attribute as the command line option, and if there is a type constraint defined, it will configure Getopt::Long to handle the option accordingly.</p>
<p>You can use the trait MooseX::Getopt::Meta::Attribute::Trait or the attribute metaclass MooseX::Getopt::Meta::Attribute to get non-default command-line option names and aliases.</p>
<p>You can use the trait MooseX::Getopt::Meta::Attribute::Trait::NoGetopt or the attribute metaclass MooseX::Getopt::Meta::Attribute::NoGetopt to have &quot;MooseX::Getopt&quot; ignore your attribute in the command-line options.</p>
<p>By default, attributes which start with an underscore are not given command-line argument support, unless the attribute's metaclass is set to MooseX::Getopt::Meta::Attribute. If you don't want your accessors to have the leading underscore in their name, you can do this:</p>

<pre>  # for read/write attributes
  has '_foo' =&gt; (accessor =&gt; 'foo', ...);
  # or for read-only attributes
  has '_bar' =&gt; (reader =&gt; 'bar', ...);
</pre>
<p>This will mean that MooseX::Getopt will not handle a --foo parameter, but your code can still call the &quot;foo&quot; method.</p>
<p>If your class also uses a configfile-loading role based on MooseX::ConfigFromFile, such as MooseX::SimpleConfig, MooseX::Getopt's &quot;new_with_options&quot; will load the configfile specified by the &quot;--configfile&quot; option (or the default you've given for the configfile attribute) for you.</p>
<p>Options specified in multiple places follow the following precedence order: command-line overrides configfile, which overrides explicit new_with_options parameters.</p> <h3>Supported Type Constraints</h3>
<dl> 
<dt><i>Bool</i></dt> 
<dd>A <i>Bool</i> type constraint is set up as a boolean option with Getopt::Long. So that this attribute description:  <pre>  has 'verbose' =&gt; (is =&gt; 'rw', isa =&gt; 'Bool');
    </pre> <p>would translate into &quot;verbose!&quot; as a Getopt::Long option descriptor, which would enable the following command line options:</p>  <pre>  % my_script.pl --verbose
  % my_script.pl --noverbose
    </pre> </dd> 
<dt><i>Int</i>, <i>Float</i>, <i>Str</i></dt> 
<dd>These type constraints are set up as properly typed options with Getopt::Long, using the &quot;=i&quot;, &quot;=f&quot; and &quot;=s&quot; modifiers as appropriate.</dd> 
<dt><i>ArrayRef</i></dt> 
<dd>An <i>ArrayRef</i> type constraint is set up as a multiple value option in Getopt::Long. So that this attribute description:  <pre>  has 'include' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'ArrayRef',
      default =&gt; sub { [] }
  );
    </pre> <p>would translate into &quot;includes=s@&quot; as a Getopt::Long option descriptor, which would enable the following command line options:</p>  <pre>  % my_script.pl --include /usr/lib --include /usr/local/lib
    </pre> </dd> 
<dt><i>HashRef</i></dt> 
<dd>A <i>HashRef</i> type constraint is set up as a hash value option in Getopt::Long. So that this attribute description:  <pre>  has 'define' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'HashRef',
      default =&gt; sub { {} }
  );
    </pre> <p>would translate into &quot;define=s%&quot; as a Getopt::Long option descriptor, which would enable the following command line options:</p>  <pre>  % my_script.pl --define os=linux --define vendor=debian
    </pre> </dd>
</dl> <h3>Custom Type Constraints</h3>
<p>It is possible to create custom type constraint to option spec mappings if you need them. The process is fairly simple (but a little verbose maybe). First you create a custom subtype, like so:</p>

<pre>  subtype 'ArrayOfInts'
      =&gt; as 'ArrayRef'
      =&gt; where { scalar (grep { looks_like_number($_) } @$_)  };
</pre>
<p>Then you register the mapping, like so:</p>

<pre>  MooseX::Getopt::OptionTypeMap-&gt;add_option_type_to_map(
      'ArrayOfInts' =&gt; '=i@'
  );
</pre>
<p>Now any attribute declarations using this type constraint will get the custom option spec. So that, this:</p>

<pre>  has 'nums' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'ArrayOfInts',
      default =&gt; sub { [0] }
  );
</pre>
<p>Will translate to the following on the command line:</p>

<pre>  % my_script.pl --nums 5 --nums 88 --nums 199
</pre>
<p>This example is fairly trivial, but more complex validations are easily possible with a little creativity. The trick is balancing the type constraint validations with the Getopt::Long validations.</p>
<p>Better examples are certainly welcome :)</p> <h3>Inferred Type Constraints</h3>
<p>If you define a custom subtype which is a subtype of one of the standard &quot;Supported Type Constraints&quot; above, and do not explicitly provide custom support as in &quot;Custom Type Constraints&quot; above, MooseX::Getopt will treat it like the parent type for Getopt purposes.</p>
<p>For example, if you had the same custom &quot;ArrayOfInts&quot; subtype from the examples above, but did not add a new custom option type for it to the &quot;OptionTypeMap&quot;, it would be treated just like a normal &quot;ArrayRef&quot; type for Getopt purposes (that is, &quot;=s@&quot;).</p> <h3>More Customization Options</h3>
<p>See &quot;Configuring Getopt::Long&quot; in Getopt::Long for many other customizations you can make to how options are parsed. Simply &quot;use Getopt::Long qw(:config other_options...)&quot; in your class to set these.</p>
<p>Note in particular that the default setting for case sensitivity has changed over time in Getopt::Long::Descriptive, so if you rely on a particular setting, you should set it explicitly, or enforce the version of Getopt::Long::Descriptive that you install.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Getopt::Usage, an extension to generate man pages, with colour</li> <li>MooX::Options, similar functionality for Moo</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Brandon L Black &lt;blblack@gmail.com&gt;</li> <li>Shlomi Fish &lt;shlomif@cpan.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Nelo Onyiah &lt;nelo.onyiah@gmail.com&gt;</li> <li>Ryan D Johnson &lt;ryan@innerfence.com&gt;</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li> <li>Ævar Arnfjörð Bjarmason &lt;avarab@gmail.com&gt;</li> <li>Damien Krotkine &lt;dkrotkine@weborama.com&gt;</li> <li>Hinrik Örn Sigurðsson &lt;hinrik.sig@gmail.com&gt;</li> <li>Andreas Koenig &lt;andk@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Devin Austin &lt;dhoss@cpan.org&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Jose Luis Martinez &lt;jlmartinez@capside.com&gt;</li> <li>Todd Hepler &lt;thepler@employees.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Damyan Ivanov &lt;dmn@debian.org&gt;</li> <li>Drew Taylor &lt;drew@drewtaylor.com&gt;</li> <li>Gordon Irving &lt;goraxe@goraxe.me.uk&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>John Goulah &lt;jgoulah@cpan.org&gt;</li> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Michael Schout &lt;mschout@gkg.net&gt;</li> <li>Stuart A Johnston &lt;saj_git@thecommune.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
