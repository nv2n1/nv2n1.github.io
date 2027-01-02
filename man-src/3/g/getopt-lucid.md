---
title: "Getopt::Lucid(3)"
name: "getopt-lucid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-lucid/"
description: "Getopt::Lucid – Clear, readable syntax for command line processing"
---

<p>Getopt::Lucid – Clear, readable syntax for command line processing</p> <h2>VERSION</h2>
<p>version 1.10</p> <h2>SYNOPSIS</h2>
<pre><code>   use Getopt::Lucid qw( :all );
 
   # basic option specifications with aliases
 
   @specs = (
     Switch("version|V"),
     Counter("verbose|v"),
     Param("config|C"),
     List("lib|l|I"),
     Keypair("define"),
     Switch("help|h")
   );
 
   $opt = Getopt::Lucid-&gt;getopt( \@specs )-&gt;validate;
 
   $verbosity = $opt-&gt;get_verbose;
   @libs = $opt-&gt;get_lib;
   %defs = $opt-&gt;get_define;
 
   %all_options = $opt-&gt;options;
 
   # advanced option specifications
 
   @adv_spec = (
     Param("input"),
     Param("mode")-&gt;default("tcp"),     # defaults
     Param("host")-&gt;needs("port"),      # dependencies
     Param("port")-&gt;valid(qr/\d+/),     # regex validation
     Param("config")-&gt;valid(sub { -r }),# custom validation
     Param("help")-&gt;anycase,            # case insensitivity
   );
   $opt = Getopt::Lucid-&gt;getopt( \@adv_spec );
   $opt-&gt;validate({ 'requires' =&gt; ['input'] });
 
   # example with a config file
 
   $opt = Getopt::Lucid-&gt;getopt( \@adv_spec );
   use Config::Std;
   if ( -r $opt-&gt;get_config ) {
     read_config( $opt-&gt;get_config() =&gt; my %config_hash );
     $opt-&gt;merge_defaults( $config_hash{''} );
   }</code></pre><h2>DESCRIPTION</h2>
<p>The goal of this module is providing good code readability and clarity of intent for command-line option processing. While readability is a subjective standard, Getopt::Lucid relies on a more verbose, plain-English option specification as compared against the more symbolic approach of Getopt::Long. Key features include:</p>
<ul> <li>Five option types: switches, counters, parameters, lists, and key pairs</li> <li>Three option styles: long, short (including bundled), and bare (without dashes)</li> <li>Specification of defaults, required options and option dependencies</li> <li>Validation of options with regexes or subroutines</li> <li>Negation of options on the command line</li> <li>Support for parsing any array, not just the default @ARGV</li> <li>Incorporation of external defaults (e.g. from a config file) with user control of precedence</li>
</ul> <h2>USAGE</h2> <h3>Option Styles, Naming and &quot;Strictness&quot;</h3>
<p>Getopt::Lucid support three kinds of option styles: long-style (&quot;--foo&quot;), short-style (&quot;-f&quot;) and bareword style (&quot;foo&quot;). Short-style options are automatically unbundled during command line processing if a single dash is followed by more than one letter (e.g. &quot;-xzf&quot; becomes &quot;-x -z -f&quot; ).</p>
<p>Each option is identified in the specification with a string consisting of the option &quot;name&quot; followed by zero or more &quot;aliases&quot;, with any alias (and each subsequent alias) separated by a vertical bar character. E.g.:</p>

<pre>   &quot;lib|l|I&quot; means name &quot;lib&quot;, alias &quot;l&quot; and alias &quot;I&quot;
</pre>
<p>Names and aliases must begin with an alphanumeric character, but subsequently may also include both underscore and dash. (E.g. both &quot;input-file&quot; and &quot;input_file&quot; are valid.) While names and aliases are interchangeable when provided on the command line, the &quot;name&quot; portion is used with the accessors for each option (see &quot;Accessors and Mutators&quot;).</p>
<p>Any of the names and aliases in the specification may be given in any of the three styles. By default, Getopt::Lucid works in &quot;magic&quot; mode, in which option names or aliases may be specified with or without leading dashes, and will be parsed from the command line whether or not they have corresponding dashes. Single-character names or aliases may be read with no dash, one dash or two dashes. Multi-character names or aliases must have either no dashes or two dashes. E.g.:</p>
<ul> <li>Both &quot;foo&quot; and &quot;--foo&quot; as names in the specification may be read from the command line as either &quot;--foo&quot; or &quot;foo&quot;</li> <li>The specification name &quot;f&quot; may be read from the command line as &quot;--f&quot;, &quot;-f&quot;, or just &quot;f&quot;</li>
</ul>
<p>In practice, this means that the specification need not use dashes, but if used on the command line, they will be treated appropriately.</p>
<p>Alternatively, Getopt::Lucid can operate in &quot;strict&quot; mode by setting the C&lt;strict&gt; parameter to a true value. In strict mode, option names and aliases may still be specified in any of the three styles, but they will only be parsed from the command line if they are used in exactly the same style. E.g., given the name and alias &quot;--help|-h&quot;, only &quot;--help&quot; and &quot;-h&quot; are valid for use on the command line.</p> <h3>Option Specification Constructors</h3>
<p>Options specifications are provided to Getopt::Lucid in an array. Entries in the array must be created with one of several special constructor functions that return a specification object. These constructor functions may be imported either individually or as a group using the import tag &quot;:all&quot; (e.g. &quot;use Getopt::Lucid qw(:all);&quot;).</p>
<p>The form of the constructor is:</p>

<pre>  TYPE( NAME_ARGUMENT );
</pre>
<p>The constructor function name indicates the type of option. The name argument is a string with the names and aliases separated by vertical bar characters.</p>
<p>The five option specification constructors are:</p>
<p><i></i><b><i>Switch()</i></b><i></i></p>
<p>A true/false value. Defaults to false. The appearance of an option of this type on the command line sets it to true.</p>
<p><i></i><b><i>Counter()</i></b><i></i></p>
<p>A numerical counter. Defaults to 0. The appearance of an option of this type on the command line increments the counter by one.</p>
<p><i></i><b><i>Param()</i></b><i></i></p>
<p>A variable taking an argument. Defaults to &quot;&quot; (the empty string). When an option of this type appears on the command line, the value of the option is set in one of two ways -- appended with an equals sign or from the next argument on the command line:</p>

<pre>   --name=value
   --name value
</pre>
<p>In the case where white space is used to separate the option name and the value, if the value looks like an option, an exception will be thrown:</p>

<pre>   --name --value        # throws an exception
</pre>
<p><i></i><b><i>List()</i></b><i></i></p>
<p>This is like &quot;Param()&quot; but arguments are pushed onto a list. The default list is empty.</p>
<p><i></i><b><i>Keypair()</i></b><i></i></p>
<p>A variable taking an argument pair, which are added to a hash. Arguments are handled as with &quot;Param()&quot;, but the argument itself must have a key and value joined by an equals sign.</p>

<pre>   --name=key=value
   --name key=value
</pre> <h3>Option modifiers</h3>
<p>An option specification can be further modified with the following methods, each of which return the object modified so that modifier chaining is possible. E.g.:</p>

<pre>   @spec = (
     Param(&quot;input&quot;)-&gt;default(&quot;/dev/random&quot;)-&gt;needs(&quot;output&quot;),
     Param(&quot;output&quot;)-&gt;default(&quot;/dev/null&quot;),
   );
</pre>
<p><i></i><b><i>valid()</i></b><i></i></p>
<p>Sets the validation parameter(s) for an option.</p>

<pre>   @spec = (
     Param(&quot;port&quot;)-&gt;valid(qr/\d+/),          # regex validation
     Param(&quot;config&quot;)-&gt;valid(sub { -r }),     # custom validation
     Keypair(&quot;define&quot;)
       -&gt;valid(\&amp;_valid_key, \&amp;valid_value), # keypairs take two
   );
</pre>
<p>See the &quot;Validation&quot; section, below, for more.</p>
<p><i></i><b><i>default()</i></b><i></i></p>
<p>Changes the default for the option to the argument(s) of &quot;default()&quot;. List and hashes can take either a list or a reference to an array or hash, respectively.</p>

<pre>   @spec = (
     Switch(&quot;debug&quot;)-&gt;default(1),
     Counter(&quot;verbose&quot;)-&gt;default(3),
     Param(&quot;config&quot;)-&gt;default(&quot;/etc/profile&quot;),
     List(&quot;dirs&quot;)-&gt;default(qw( /var /home )),
     Keypair(&quot;define&quot;)-&gt;default( arch =&gt; &quot;i386&quot; ),
   );
</pre>
<p><i></i><b><i>needs()</i></b><i></i></p>
<p>Takes as an argument a list of option names or aliases of dependencies. If the option this modifies appears on the command line, each of the options given as an argument must appear on the command line as well or an exception is thrown.</p>

<pre>   @spec = (
     Param(&quot;input&quot;)-&gt;needs(&quot;output&quot;),
     Param(&quot;output&quot;),
   );
</pre>
<p><i></i><b><i>anycase()</i></b><i></i></p>
<p>Indicates that the associated option names/aliases may appear on the command line in lowercase, uppercase, or any mixture of the two. No argument is needed.</p>

<pre>   @spec = (
     Switch(&quot;help|h&quot;)-&gt;anycase(),    # &quot;Help&quot;, &quot;HELP&quot;, etc.
   );
</pre>
<p><i></i><b><i>doc()</i></b><i></i></p>
<p>Sets the documentation string for an option.</p>

<pre>     @spec = (
       Param(&quot;output&quot;)-&gt;doc(&quot;write output to the specified file&quot;),
     );
</pre>
<p>This string shows up in the &quot;usage&quot; method.</p> <h3>Validation</h3>
<p>Validation happens in two stages. First, individual parameters may have validation criteria added to them. Second, the parsed options object may be validated by checking that all requirements collectively are met.</p>
<p><i>Parameter validation</i></p>
<p>The Param, List, and Keypair option types may be provided an optional validation specification. Values provided on the command line will be validated according to the specification or an exception will be thrown.</p>
<p>A validation specification can be either a regular expression, or a reference to a subroutine. Keypairs take up to two validation specifiers. The first is applied to keys and the second is applied to values; either can be left undef to ignore validation. (More complex validation of specific values for specific keys must be done manually.)</p>
<p>Validation is also applied to default values provided via the &quot;default()&quot; modifier or later modified with &quot;append_defaults&quot;, &quot;merge_defaults&quot;, or &quot;replace_defaults&quot;. This ensures internal consistency.</p>
<p>If no default is explicitly provided, validation is only applied if the option appears on the command line. (In other words, the built-in defaults are always considered valid if the option does not appear.) If this is not desired, the &quot;required&quot; option to the &quot;validate&quot; method should be used to force users to provide an explicit value.</p>

<pre>   # Must be provided and is thus always validated
   @spec = ( Param(&quot;width&quot;)-&gt;valid(qr/\d+/) );
   $opt = Getopt::Lucid-&gt;getopt(\@spec);
   $opt-&gt;validate( {requires =&gt; ['width']} );
</pre>
<p>For validation subroutines, the value found on the command line is passed as the first element of @_, and $_ is also set equal to the first element. (N.B. Changing $_ will not change the value that is captured.) The value validates if the subroutine returns a true value.</p>
<p>For validation with regular expressions, consider using Regexp::Common for a ready library of validation options.</p>
<p>Older versions of Getopt::Lucid used validation arguments provided in the Spec constructor. This is still supported, but is deprecated and discouraged. It may be removed in a future version of Getopt::Lucid.</p>

<pre>   # deprecated
   Param(&quot;height&quot;, qr/\d+/)
</pre>
<p><i>Options object validation</i></p>
<p>The &quot;validate&quot; method should be called on the result of &quot;getopt&quot;. This will check that all parameter prerequisites defined by &quot;needs&quot; have been met. It also takes a hashref of arguments. The optional &quot;requires&quot; argument gives an arrayref of parameters that must exist.</p>
<p>The reason that object validation is done separate from &quot;getopt&quot; is to allow for better control over different options that might be required or to allow some dependencies (i.e. from &quot;needs&quot;) to be met via a configuration file.</p>

<pre>   @spec = (
     Param(&quot;action&quot;)-&gt;needs(qw/user password/),
     Param(&quot;user&quot;),
     Param(&quot;password&quot;),
   );
   $opt = Getopt::Lucid-&gt;getopt(\@spec);
   $opt-&gt;merge_defaults( read_config() ); # provides 'user' &amp; 'password'
   $opt-&gt;validate({requires =&gt; ['action']});
</pre> <h3>Parsing the Command Line</h3>
<p>Technically, Getopt::Lucid scans an array for command line options, not a command-line string. By default, this array is @ARGV (though other arrays can be used -- see &quot;new()&quot;), which is typically provided by the operating system according to system-specific rules.</p>
<p>When Getopt::Lucid processes the array, it scans the array in order, removing any specified command line options and any associated arguments, and leaving behind any unrecognized elements in the array. If an element consisting solely of two-dashes (&quot;--&quot;) is found, array scanning is terminated at that point. Any options found during scanning are applied in order. E.g.:</p>

<pre>   @ARGV = qw( --lib /tmp --lib /var );
   my $opt = Getopt::Lucid-&gt;getopt( [ List(&quot;lib&quot;) ] );
   print join &quot;, &quot; $opt-&gt;lib;
   # prints &quot;/tmp, /var&quot;
</pre>
<p>If an element encountered in processing begins with a dash, but is not recognized as a short-form or long-form option name or alias, an exception will be thrown.</p> <h3>Negation</h3>
<p>Getopt::Lucid also supports negating options. Options are negated if the option is specified with &quot;no-&quot; or &quot;--no-&quot; prefixed to a name or alias. By default, negation clears the option: Switch and Counter options are set to zero; Param options are set to &quot;&quot;; List and Keypair options are set to an empty list and empty hash, respectively. For List and Keypair options, it is also possible to negate a specific list element or hash key by placing an equals sign and the list element or key immediately after the option name:</p>

<pre>   --no-lib=/tmp --no-define=arch
   # removes &quot;/tmp&quot; from lib and the &quot;arch&quot; key from define
</pre>
<p>As with all options, negation is processed in order, allowing a &quot;reset&quot; in the middle of command line processing. This may be useful for those using command aliases who wish to &quot;switch off&quot; options in the alias. E.g, in Unix:</p>

<pre>   $ alias wibble = wibble.pl --verbose
   $ wibble --no-verbose
 
   # @ARGV would contain ( &quot;--verbose&quot;, &quot;--no-verbose&quot; )
</pre>
<p>This also may have applications in post-processing configuration files (see &quot;Managing Defaults and Config Files&quot;).</p> <h3>Accessors and Mutators</h3>
<p>After processing the command-line array, the values of the options may be read or modified using accessors/mutators of the form &quot;get_NAME&quot; and &quot;set_NAME&quot;, where NAME represents the option name in the specification without any leading dashes. E.g.</p>

<pre>   @spec = (
     Switch(&quot;--test|-t&quot;),
     List(&quot;--lib|-L&quot;),
     Keypair(&quot;--define|-D&quot;),
   );
 
   $opt = Getopt::Lucid-&gt;getopt( \@spec );
   print $opt-&gt;get_test ? &quot;True&quot; : &quot;False&quot;;
   $opt-&gt;set_test(1);
</pre>
<p>For option names with dashes, underscores should be substituted in the accessor calls. E.g.</p>

<pre>   @spec = (
     Param(&quot;--input-file|-i&quot;)
   );
 
   $opt = Getopt::Lucid-&gt;getopt( \@spec );
   print $opt-&gt;get_input_file;
</pre>
<p>This can create an ambiguous case if a similar option exists with underscores in place of dashes. (E.g. &quot;input_file&quot; and &quot;input-file&quot;.) Users can safely avoid these problems by choosing to use either dashes or underscores exclusively and not mixing the two styles.</p>
<p>List and Keypair options are returned as flattened lists:</p>

<pre>   my @lib = $opt-&gt;get_lib;
   my %define = $opt-&gt;get_define;
</pre>
<p>Using the &quot;set_NAME&quot; mutator is not recommended and should be used with caution. No validation is performed and changes will be lost if the results of processing the command line array are recomputed (e.g, such as occurs if new defaults are applied). List and Keypair options mutators take a list, not references.</p> <h3>Managing Defaults and Config Files</h3>
<p>A typical problem for command-line option processing is the precedence relationship between default option values specified within the program, default option values stored in a configuration file or in environment variables, and option values specified on the command-line, particularly when the command-line specifies an alternate configuration file.</p>
<p>Getopt::Lucid takes the following approach to this problem:</p>
<ul> <li>Initial default values may be specified as part of the option specification (using the &quot;default()&quot; modifier)</li> <li>Default values from the option specification may be modified or replaced entirely with default values provided in an external hash (such as from a standard config file or environment variables)</li> <li>When the command-line array is processed, options and their arguments are stored in the order they appeared in the command-line array</li> <li>The stored options are applied in-order to modify or replace the set of &quot;current&quot; default option values</li> <li>If default values are subsequently changed (such as from an alternative configuration file), the stored options are re-applied in-order to the new set of default option values</li>
</ul>
<p>With this approach, the resulting option set is always the result of applying options (or negations) from the command-line array to a set of default-values. Users have complete freedom to apply whatever precedence rules they wish to the default values and may even change default values after the command-line array is processed without losing the options given on the command line.</p>
<p>Getopt::Lucid provides several functions to assist in manipulating default values:</p>
<ul> <li>&quot;merge_defaults()&quot; -- new defaults overwrite any matching, existing defaults. KeyPairs hashes and List arrays are replaced entirely with new defaults</li> <li>&quot;append_defaults()&quot; -- new defaults overwrite any matching, existing defaults, except for Counter and List options, which have the new defaults added and appended, respectively, and KeyPair options, which are flattened into any existing default hash</li> <li>&quot;replace_defaults()&quot; -- new defaults replace existing defaults; any options not provided in the new defaults are reset to zero/empty, ignoring any default given in the option specification</li> <li>&quot;reset_defaults()&quot; -- returns defaults to values given in the options specification</li>
</ul> <h3>Exceptions and Error Handling</h3>
<p>Getopt::Lucid uses Exception::Class for exceptions. When a major error occurs, Getopt::Lucid will die and throw one of three Exception::Class subclasses:</p>
<ul> <li>&quot;Getopt::Lucid::Exception::Usage&quot; -- thrown when Getopt::Lucid methods are called incorrectly</li> <li>&quot;Getopt::Lucid::Exception::Spec&quot; -- thrown when the specification array contains incorrect or invalid data</li> <li>&quot;Getopt::Lucid::Exception::ARGV&quot; -- thrown when the command-line is processed and fails to pass specified validation, requirements, or is otherwise determined to be invalid</li>
</ul>
<p>These exceptions may be caught using an &quot;eval&quot; block and allow the calling program to respond differently to each class of exception.</p> <h3>Ambiguous Cases and Gotchas</h3>
<p><i>One-character aliases and </i><i>&quot;anycase&quot;</i><i></i></p>

<pre>   @spec = (
     Counter(&quot;verbose|v&quot;)-&gt;anycase,
     Switch(&quot;version|V&quot;)-&gt;anycase,
   );
</pre>
<p>Consider the spec above. By specifying &quot;anycase&quot; on these, &quot;verbose&quot;, &quot;Verbose&quot;, &quot;VERBOSE&quot; are all acceptable, as are &quot;version&quot;, &quot;Version&quot; and so on. (Including long-form versions of these, too, if &quot;magic&quot; mode is used.) However, what if the command line has &quot;-v&quot; or even &quot;-v -V&quot;? In this case, the rule is that exact case matches are used before case-insensitive matches are searched. Thus, &quot;-v&quot; can only match &quot;verbose&quot;, despite the &quot;anycase&quot; modification, and likewise &quot;-V&quot; can only match &quot;version&quot;.</p>
<p><i>Identical names except for dashes and underscores</i></p>

<pre>   @spec = (
     Param(&quot;input-file&quot;),
     Switch(&quot;input_file&quot;),
   );
</pre>
<p>Consider the spec above. These are two, separate, valid options, but a call to the accessor &quot;get_input_file&quot; is ambiguous and may return either option, depending on which first satisfies a &quot;fuzzy-matching&quot; algorithm inside the accessor code. Avoid identical names with mixed dash and underscore styles.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  $opt = Getopt::Lucid-&gt;new( \@option_spec );
  $opt = Getopt::Lucid-&gt;new( \@option_spec, \%parameters );
  $opt = Getopt::Lucid-&gt;new( \@option_spec, \@option_array );
  $opt = Getopt::Lucid-&gt;new( \@option_spec, \@option_array, \%parameters );
</pre>
<p>Creates a new Getopt::Lucid object. An array reference to an option spec is required as an argument. (See &quot;USAGE&quot; for a description of the object spec). By default, objects will be set to read @ARGV for command line options. An optional second argument with a reference to an array will use that array for option processing instead. The final argument may be a hashref of parameters. The only valid parameter currently is:</p>
<dl> 
<dt>•</dt> 
<dd>strict -- enables strict mode when true</dd>
</dl>
<p>For typical cases, users will likely prefer to call &quot;getopt&quot; instead, which creates a new object and parses the command line with a single function call.</p> <h3><b>validate()</b></h3>
<pre>   $opt-&gt;validate();
   $opt-&gt;validate( \%arguments );
</pre>
<p>Takes an optional argument hashref, validates that all requirements and prerequisites are met or throws an error. Valid argument keys are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;requires&quot; -- an arrayref of options that must exist in the options object.</dd>
</dl>
<p>This method returns the object for convenient chaining:</p>

<pre>   $opt = Getopt::Lucid-&gt;getopt(\@spec)-&gt;validate;
</pre> <h3><b>append_defaults()</b></h3>
<pre>  %options = append_defaults( %config_hash );
  %options = append_defaults( \%config_hash );
</pre>
<p>Takes a hash or hash reference of new default values, modifies the stored defaults, recalculates the result of processing the command line with the revised defaults, and returns a hash with the resulting options. Each key/value pair in the passed hash is added to the stored defaults. For Switch and Param options, the value in the passed hash will overwrite any preexisting value. For Counter options, the value is added to any preexisting value. For List options, the value (or values, if the value is an array reference) will be pushed onto the end of the list of existing values. For Keypair options, the key/value pairs will be added to the existing hash, overwriting existing key/value pairs (just like merging two hashes). Keys which are not valid names from the options specification will be ignored.</p> <h3><b>defaults()</b></h3>
<pre>  %defaults = $opt-&gt;defaults();
</pre>
<p>Returns a hash containing current default values. Keys are names from the option specification (without any leading dashes). These defaults represent the baseline values that are modified by the parsed command line options.</p> <h3><b>getopt()</b></h3>
<pre>  $opt = Getopt::Lucid-&gt;getopt( \@option_spec );
  $opt = Getopt::Lucid-&gt;getopt( \@option_spec, \@option_array );
  $opt-&gt;getopt();
</pre>
<p>Parses the command line array (@ARGV by default). When called as a class function, &quot;getopt&quot; takes the same arguments as &quot;new&quot;, calls &quot;new&quot; to create an object before parsing the command line, and returns the new object. When called as an object method, it takes no arguments and returns itself.</p>
<p>For convenience, C&lt;<b>getopts()</b>&gt; is a alias for C&lt;<b>getopt()</b>&gt;.</p> <h3><b>merge_defaults()</b></h3>
<pre>  %options = merge_defaults( %config_hash );
  %options = merge_defaults( \%config_hash );
</pre>
<p>Takes a hash or hash reference of new default values, modifies the stored defaults, recalculates the result of processing the command line with the revised defaults, and returns a hash with the resulting options. Each key/value pair in the passed hash is added to the stored defaults, overwriting any preexisting value. Keys which are not valid names from the options specification will be ignored.</p> <h3><b>names()</b></h3>
<pre>  @names = $opt-&gt;names();
</pre>
<p>Returns the list of names in the options specification. Each name represents a key in the hash of options provided by &quot;options&quot;.</p> <h3><b>options()</b></h3>
<pre>  %options = $opt-&gt;options();
</pre>
<p>Returns a deep copy of the options hash. Before &quot;getopt&quot; is called, its behavior is undefined. After &quot;getopt&quot; is called, this will return the result of modifying the defaults with the results of command line processing.</p> <h3><b>replace_defaults()</b></h3>
<pre>  %options = replace_defaults( %config_hash );
  %options = replace_defaults( \%config_hash );
</pre>
<p>Takes a hash or hash reference of new default values, replaces the stored defaults, recalculates the result of processing the command line with the revised defaults, and returns a hash with the resulting options. Each key/value pair in the passed hash replaces existing defaults, including those given in the option specifications. Keys which are not valid names from the option specification will be ignored.</p> <h3><b>reset_defaults()</b></h3>
<pre>  %options = reset_defaults();
</pre>
<p>Resets the stored defaults to the original values from the options specification, recalculates the result of processing the command line with the restored defaults, and returns a hash with the resulting options. This undoes the effect of a &quot;merge_defaults&quot; or &quot;add_defaults&quot; call.</p> <h3><b>usage()</b></h3>
<p>Returns a string of usage information derived from the options spec, including any &quot;doc&quot; modifiers. Because invalid options throw exceptions, if you want to provide usage, you should separately invoke &quot;new&quot; and &quot;getopt&quot;</p>

<pre>   my $opt = Getopt::Lucid-&gt;new( \@spec );
   eval { $opt-&gt;getopt() };
   if ($@) {
     print &quot;$@\n&quot; &amp;&amp; print $opt-&gt;usage and exit 1
       if ref $@ eq 'Getopt::Lucid::Exception::ARGV';
     ref $@ ? $@-&gt;rethrow : die $@;
   }
</pre> <h2>API CHANGES</h2>
<p>In 1.00, the following API changes have been made:</p>
<ul> <li>&quot;new()&quot; now takes an optional hashref of parameters as the last argument</li> <li>The global $STRICT variable has been replaced with a per-object parameter &quot;strict&quot;</li> <li>The &quot;required&quot; modifier has been removed and a new &quot;validate&quot; method has been added to facilitate late/custom checks of required options</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Config::Tiny</li> <li>Config::Simple</li> <li>Config::Std</li> <li>Getopt::Long</li> <li>Regexp::Common</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Getopt-Lucid&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Getopt-Lucid/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Getopt-Lucid&gt;</p>

<pre>  git clone https://github.com/dagolden/Getopt-Lucid.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Chris White &lt;cxwembedded@gmail.com&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>David Precious &lt;davidp@preshweb.co.uk&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>Kevin McGrath &lt;kmcgrath@cpan.org&gt;</li> <li>Nova Patch &lt;patch@cpan.org&gt;</li> <li>Robert Bohne &lt;rbo@cpan.org&gt;</li> <li>thilp &lt;thilp@thilp.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
