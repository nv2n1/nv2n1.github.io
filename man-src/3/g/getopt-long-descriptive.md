---
title: "Getopt::Long::Descriptive(3)"
name: "getopt-long-descriptive"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-long-descriptive/"
description: "Getopt::Long::Descriptive – Getopt::Long, but simpler and more powerful"
---

<p>Getopt::Long::Descriptive – Getopt::Long, but simpler and more powerful</p> <h2>VERSION</h2>
<p>version 0.117</p> <h2>SYNOPSIS</h2>
<pre><code>  use Getopt::Long::Descriptive;
  my ($opt, $usage) = describe_options(
    'my-program %o &lt;some-arg&gt;',
    [ 'server|s=s', "the server to connect to", { required =&gt; 1  } ],
    [ 'port|p=i',   "the port to connect to",   { default  =&gt; 79 } ],
    [],
    [ 'verbose|v',  "print extra stuff"            ],
    [ 'help',       "print usage message and exit", { shortcircuit =&gt; 1 } ],
  );
  print($usage-&gt;text), exit if $opt-&gt;help;
  Client-&gt;connect( $opt-&gt;server, $opt-&gt;port );
  print "Connected!\n" if $opt-&gt;verbose;</code></pre><p>...and running "my-program --help" will produce:</p><pre><code>  my-program [-psv] [long options...] &lt;some-arg&gt;
    -s --server     the server to connect to
    -p --port       the port to connect to
    -v --verbose    print extra stuff
    --help          print usage message and exit</code></pre><h2>DESCRIPTION</h2>
<p>Getopt::Long::Descriptive is yet another Getopt library. It's built atop Getopt::Long, and gets a lot of its features, but tries to avoid making you think about its huge array of options.</p>
<p>It also provides usage (help) messages, data validation, and a few other useful features.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2>
<p>Getopt::Long::Descriptive only exports one routine by default: &quot;describe_options&quot;. All GLD's exports are exported by Sub::Exporter.</p> <h3>describe_options</h3>
<pre>  my ($opt, $usage) = describe_options($usage_desc, @opt_spec, \%arg);
</pre>
<p>This routine inspects @ARGV for options that match the supplied spec. If all the options are valid then it returns the options given and an object for generating usage messages; if not then it dies with an explanation of what was wrong and a usage message.</p>
<p>The $opt object will be a dynamically-generated subclass of Getopt::Long::Descriptive::Opts. In brief, each of the options in @opt_spec becomes an accessor method on the object, using the first-given name, with dashes converted to underscores. For more information, see the documentation for the Opts class.</p>
<p>The $usage object will be a Getopt::Long::Descriptive::Usage object, which provides a &quot;text&quot; method to get the text of the usage message and &quot;die&quot; to die with it. For more methods and options, consults the documentation for the Usage class.</p>
<p><i>$usage_desc</i><i></i></p>
<p>The $usage_desc parameter to &quot;describe_options&quot; is a &quot;sprintf&quot;-like string that is used in generating the first line of the usage message. It's a one-line summary of how the command is to be invoked. A typical usage description might be:</p>

<pre>  $usage_desc = &quot;%c %o &lt;source&gt; &lt;desc&gt;&quot;;
</pre>
<p>%c will be replaced with what Getopt::Long::Descriptive thinks is the program name (it's computed from $0, see &quot;prog_name&quot;).</p>
<p>%o will be replaced with a list of the short options, as well as the text &quot;[long options...]&quot; if any have been defined.</p>
<p>The rest of the usage description can be used to summarize what arguments are expected to follow the program's options, and is entirely free-form.</p>
<p>Literal &quot;%&quot; characters will need to be written as &quot;%%&quot;, just like with &quot;sprintf&quot;.</p>
<p><i>@opt_spec</i><i></i></p>
<p>The @opt_spec part of the args to &quot;describe_options&quot; is used to configure option parsing and to produce the usage message. Each entry in the list is an arrayref describing one option, like this:</p>

<pre>  @opt_spec = (
    [ &quot;verbose|V&quot; =&gt; &quot;be noisy&quot;       ],
    [ &quot;logfile=s&quot; =&gt; &quot;file to log to&quot; ],
  );
</pre>
<p>The first value in the arrayref is a Getopt::Long-style option specification. In brief, they work like this: each one is a pipe-delimited list of names, optionally followed by a type declaration. Type declarations are '=x' or ':x', where &quot;=&quot; means a value is required and &quot;:&quot; means it is optional. <i>x</i> may be 's' to indicate a string is required, 'i' for an integer, or 'f' for a number with a fractional part. The type spec may end in &quot;@&quot; to indicate that the option may appear multiple times.</p>
<p>For more information on how these work, see the Getopt::Long documentation.</p>
<p>The first name given should be the canonical name, as it will be used as the accessor method on the $opt object. Dashes in the name will be converted to underscores, and all letters will be lowercased. For this reason, all options should generally have a long-form name.</p>
<p>The second value in the arrayref is a description of the option, for use in the usage message.</p>
<p>Special Option Specifications</p>
<p>If the option specification (arrayref) is empty, it will have no effect other than causing a blank line to appear in the usage message.</p>
<p>If the option specification contains only one element, it will be printed in the usage message with no other effect. If the element is a reference, its referent will be printed as-is. Otherwise, it will be reformatted like other text in the usage message.</p>
<p>If the option specification contains a third element, it adds extra constraints or modifiers to the interpretation and validation of the value. These are the keys that may be present in that hashref, and how they behave:</p>
<dl> 
<dt>implies</dt> 
<dd> <pre>  implies =&gt; 'bar'
  implies =&gt; [qw(foo bar)]
  implies =&gt; { foo =&gt; 1, bar =&gt; 2 }
    </pre> <p>If option <i>A</i> has an &quot;implies&quot; entry, then if <i>A</i> is given, other options will be enabled. The value may be a single option to set, an arrayref of options to set, or a hashref of options to set to specific values.</p> </dd> 
<dt>required</dt> 
<dd> <pre>  required =&gt; 1
    </pre> <p>If an option is required, failure to provide the option will result in &quot;describe_options&quot; printing the usage message and exiting.</p> </dd> 
<dt>hidden</dt> 
<dd> <pre>  hidden =&gt; 1
    </pre> <p>This option will not show up in the usage text.</p> <p>You can achieve the same behavior by using the string &quot;hidden&quot; for the option's description.</p> </dd> 
<dt>one_of</dt> 
<dd> <pre>  one_of =&gt; \@subopt_specs
    </pre> <p>This is useful for a group of options that are related. Each option spec is added to the list for normal parsing and validation.</p> <p>Your option name will end up with a value of the name of the option that was chosen. For example, given the following spec:</p>  <pre>  [ &quot;mode&quot; =&gt; hidden =&gt; { one_of =&gt; [
    [ &quot;get|g&quot;  =&gt; &quot;get the value&quot; ],
    [ &quot;set|s&quot;  =&gt; &quot;set the value&quot; ],
    [ &quot;delete&quot; =&gt; &quot;delete it&quot; ],
  ] } ],
    </pre> <p>No usage text for 'mode' will be displayed, but text for get, set, and delete will be displayed.</p> <p>If more than one of get, set, or delete is given, an error will be thrown.</p> <p>So, given the @opt_spec above, and an @ARGV of &quot;('--get')&quot;, the following would be true:</p>  <pre>  $opt-&gt;get == 1;
  $opt-&gt;mode eq 'get';
    </pre> <p><b>Note</b>: &quot;get&quot; would not be set if &quot;mode&quot; defaulted to 'get' and no arguments were passed in.</p> <p>Even though the option sub-specs for &quot;one_of&quot; are meant to be 'first class' specs, some options don't make sense with them, e.g. &quot;required&quot;.</p> <p>As a further shorthand, you may specify &quot;one_of&quot; options using this form:</p>  <pre>  [ mode =&gt; \@option_specs, \%constraints ]
    </pre> </dd> 
<dt>shortcircuit</dt> 
<dd> <pre>  shortcircuit =&gt; 1
    </pre> <p>If this option is present no other options will be returned. Other options present will be checked for proper types, but <i>not</i> for constraints. This provides a way of specifying &quot;--help&quot; style options.</p> </dd> 
<dt>Params::Validate</dt> 
<dd>In addition, any constraint understood by Params::Validate may be used. <p>For example, to accept positive integers:</p>  <pre>  [ 'max-iterations=i', &quot;maximum number of iterations&quot;,
    { callbacks =&gt; { positive =&gt; sub { shift() &gt; 0 } } } ],
    </pre> <p>(Internally, all constraints are translated into Params::Validate options or callbacks.)</p> </dd>
</dl>
<p><i>%arg</i><i></i></p>
<p>The %arg to &quot;describe_options&quot; is optional. If the last parameter is a hashref, it contains extra arguments to modify the way &quot;describe_options&quot; works. Valid arguments are:</p>

<pre>  getopt_conf   - an arrayref of strings, passed to Getopt::Long::Configure
  show_defaults - a boolean which controls whether an option's default
                  value (if applicable) is shown as part of the usage message
                  (for backward compatibility this defaults to false)
</pre> <h3>prog_name</h3>
<p>This routine, exported on demand, returns the basename of $0, grabbed at compile-time. You can override this guess by calling prog_name($string) yourself.</p> <h2>OTHER EXPORTS</h2> <h3>&quot;-types&quot;</h3>
<p>Any of the Params::Validate type constants (&quot;SCALAR&quot;, etc.) can be imported as well. You can get all of them at once by importing &quot;-types&quot;.</p> <h3>&quot;-all&quot;</h3>
<p>This import group will import &quot;-type&quot;, &quot;describe_options&quot;, and &quot;prog_name&quot;.</p> <h2>CUSTOMIZING</h2>
<p>Getopt::Long::Descriptive uses Sub::Exporter to build and export the &quot;describe_options&quot; routine. By writing a new class that extends Getopt::Long::Descriptive, the behavior of the constructed &quot;describe_options&quot; routine can be changed.</p>
<p>The following methods can be overridden:</p> <h3>usage_class</h3>
<pre>  my $class = Getopt::Long::Descriptive-&gt;usage_class;
</pre>
<p>This returns the class to be used for constructing a Usage object, and defaults to Getopt::Long::Descriptive::Usage.</p> <h2>SEE ALSO</h2>
<ul> <li>Getopt::Long</li> <li>Params::Validate</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Diab Jerius &lt;djerius@cfa.harvard.edu&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Harley Pig &lt;harleypig@gmail.com&gt;</li> <li>hdp@cpan.org &lt;hdp@cpan.org@fc0e91e4-031c-0410-8307-be39b06d7656&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Michael McClimon &lt;michael@mcclimon.org&gt;</li> <li>Niels Thykier &lt;niels@thykier.net&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Roman Hubacek &lt;roman.hubacek@centrum.cz&gt;</li> <li>Smylers &lt;SMYLERS@cpan.fsck.com&gt;</li> <li>Thomas Neumann &lt;blacky+perl@fluffbunny.de&gt;</li> <li>zhouzhen1 &lt;zhouzhen1@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Hans Dieter Pearcey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
