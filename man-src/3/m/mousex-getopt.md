---
title: "MouseX::Getopt(3)"
name: "mousex-getopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-getopt/"
description: "MouseX::Getopt – This is a role which provides an alternate constructor for creating objects using parameters passed in from the command line."
---

<h2>NAME MouseX::Getopt - A Mouse role for processing command line options</h2> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Mouse;
  with 'MouseX::Getopt';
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
<p>This is a role which provides an alternate constructor for creating objects using parameters passed in from the command line.</p>
<p>This module attempts to DWIM as much as possible with the command line params by introspecting your class's attributes. It will use the name of your attribute as the command line option, and if there is a type constraint defined, it will configure Getopt::Long to handle the option accordingly.</p>
<p>You can use the trait MouseX::Getopt::Meta::Attribute::Trait or the attribute metaclass MouseX::Getopt::Meta::Attribute to get non-default commandline option names and aliases.</p>
<p>You can use the trait MouseX::Getopt::Meta::Attribute::Trait::NoGetopt or the attribute metaclass MouseX::Getopt::Meta::Attribute::NoGetopt to have &quot;MouseX::Getopt&quot; ignore your attribute in the commandline options.</p>
<p>By default, attributes which start with an underscore are not given commandline argument support, unless the attribute's metaclass is set to MouseX::Getopt::Meta::Attribute. If you don't want your accessors to have the leading underscore in their name, you can do this:</p>

<pre>  # for read/write attributes
  has '_foo' =&gt; (accessor =&gt; 'foo', ...);
  # or for read-only attributes
  has '_bar' =&gt; (reader =&gt; 'bar', ...);
</pre>
<p>This will mean that Getopt will not handle a --foo param, but your code can still call the &quot;foo&quot; method.</p>
<p>If your class also uses a configfile-loading role based on MouseX::ConfigFromFile, such as MouseX::SimpleConfig, MouseX::Getopt's &quot;new_with_options&quot; will load the configfile specified by the &quot;--configfile&quot; option (or the default you've given for the configfile attribute) for you.</p>
<p>Options specified in multiple places follow the following precedence order: commandline overrides configfile, which overrides explicit new_with_options parameters.</p> <h3>Supported Type Constraints</h3>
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

<pre>  MouseX::Getopt::OptionTypeMap-&gt;add_option_type_to_map(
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
<p>If you define a custom subtype which is a subtype of one of the standard &quot;Supported Type Constraints&quot; above, and do not explicitly provide custom support as in &quot;Custom Type Constraints&quot; above, MouseX::Getopt will treat it like the parent type for Getopt purposes.</p>
<p>For example, if you had the same custom &quot;ArrayOfInts&quot; subtype from the examples above, but did not add a new custom option type for it to the &quot;OptionTypeMap&quot;, it would be treated just like a normal &quot;ArrayRef&quot; type for Getopt purposes (that is, &quot;=s@&quot;).</p>
<dl> 
<dt><b>new_with_options (%params)</b></dt> 
<dd>This method will take a set of default %params and then collect params from the command line (possibly overriding those in %params) and then return a newly constructed object. <p>The special parameter &quot;argv&quot;, if specified should point to an array reference with an array to use instead of @ARGV.</p> <p>If &quot;GetOptions&quot; in Getopt::Long fails (due to invalid arguments), &quot;new_with_options&quot; will throw an exception.</p> <p>If Getopt::Long::Descriptive is installed and any of the following command line params are passed, the program will exit with usage information (and the option's state will be stored in the help_flag attribute). You can add descriptions for each option by including a <b>documentation</b> option for each attribute to document.</p>  <pre>  --?
  --help
  --usage
    </pre> <p>If you have Getopt::Long::Descriptive the &quot;usage&quot; param is also passed to &quot;new&quot; as the usage option.</p> </dd> 
<dt><b>ARGV</b></dt> 
<dd>This accessor contains a reference to a copy of the @ARGV array as it originally existed at the time of &quot;new_with_options&quot;.</dd> 
<dt><b>extra_argv</b></dt> 
<dd>This accessor contains an arrayref of leftover @ARGV elements that Getopt::Long did not parse. Note that the real @ARGV is left un-mangled.</dd> 
<dt><b>usage</b></dt> 
<dd>This accessor contains the Getopt::Long::Descriptive::Usage object (if Getopt::Long::Descriptive is used).</dd> 
<dt><b>help_flag</b></dt> 
<dd>This accessor contains the boolean state of the --help, --usage and --? options (true if any of these options were passed on the command line).</dd> 
<dt><b>meta</b></dt> 
<dd>This returns the role meta object.</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>NAKAGAWA Masaki &lt;masaki@cpan.org&gt;</dt> 
 
<dt>FUJI Goro &lt;gfuji@cpan.org&gt;</dt> 
 
<dt>Stevan Little &lt;stevan@iinteractive.com&gt;</dt> 
 
<dt>Brandon L. Black &lt;blblack@gmail.com&gt;</dt> 
 
<dt>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</dt> 
 
<dt>Ryan D Johnson &lt;ryan@innerfence.com&gt;</dt> 
 
<dt>Drew Taylor &lt;drew@drewtaylor.com&gt;</dt> 
 
<dt>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</dt> 
 
<dt>Florian Ragwitz &lt;rafl@debian.org&gt;</dt> 
 
<dt>Dagfinn Ilmari Mannsaker &lt;ilmari@ilmari.org&gt;</dt> 
 
<dt>Avar Arnfjord Bjarmason &lt;avar@cpan.org&gt;</dt> 
 
<dt>Chris Prather &lt;perigrin@cpan.org&gt;</dt> 
 
<dt>Mark Gardner &lt;mjgardner@cpan.org&gt;</dt> 
 
<dt>Tokuhiro Matsuno &lt;tokuhirom@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
