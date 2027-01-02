---
title: "Paranoid::Args(3)"
name: "paranoid-args"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-args/"
description: "Paranoid::Args – Command-line argument parsing functions"
---

<p>Paranoid::Args – Command-line argument parsing functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Args.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Args;
  $rv = parseArgs(@templates, %opts);
  $rv = parseArgs(@templates, %opts, @args);
  @errors = Paranoid::Args::listErrors();
  Paranoid::Args::clearMemory();</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this module is to provide simplified but validated parsing and extraction of command-line arguments (otherwise known as the contents of @ARGV). It is meant to be used in lieu of modules like <b>Getopt::Std</b> and <b>Getopt::Long</b>, but that does not mean that this module is functionally equivalent -- it isn't. There are things that those modules do that this doesn't, but that's primarily by design. My priorities are a bit different when it comes to this particular task.</p>
<p>The primary focus of this module is validation, with the secondary focus being preservation of context.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    parseArgs
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    template    PA_DEBUG PA_VERBOSE PA_HELP PA_VERSION
    all         @defaults @template
</pre> <h3>VALIDATION</h3>
<p>When validating the use of options and arguments we concern ourselves primarily the following things:</p>
<dl> 
<dt>1)</dt> 
<dd>Is the option accompanied by the requisite arguments?</dd> 
<dt>2)</dt> 
<dd>Was the option called with the other requisite options?</dd> 
<dt>3)</dt> 
<dd>Was the option called without options meant only for mutually exclusive use?</dd> 
<dt>4)</dt> 
<dd>Were any unrecognized options used?</dd>
</dl>
<p>This module also does basic sanity validation of all option templates to ensure correct usage of this module.</p> <h3>PRESERVATION OF CONTEXT</h3>
<p>Simply put, preservation of context means remembering the order and grouping of associated arguments. Take the hypothetical case of &quot;tagging&quot; files. The traditional approach is to define an option that takes a single string argument and apply them to the remaining contents of @ARGV:</p>

<pre>  ./foo.pl -t &quot;tag1&quot; file1 file2
</pre>
<p>This module supports that model, with the option argument template being '$' for that single string. But what if you wanted to apply different tags to different files with one command execution?</p>

<pre>  ./foo.pl -t &quot;tag1&quot; file1 file2 -t &quot;tag2&quot; file3
</pre>
<p>In this case it is important to keep each group of payloads that you want to operate on separate. With this module you could instead use an argument template of '$@', which would return each set independently:</p>

<pre>  %opt = (
    't' =&gt; [
            [ &quot;tag1&quot;, [ &quot;file1&quot;, &quot;file2&quot; ] ],
            [ &quot;tag2&quot;, [ &quot;file3&quot; ] ],
           ],
          );
</pre>
<p>Notice that we also preserve the context between the '$' and the '@' by putting the '@' arguments in a sublist. With this example that could possible be considered pointless, but we also support templates like '$$@$' which makes this very useful. Now, instead of having to shift or pop off the encapsulating arguments they now have one permanent ordinal index. You also can now just grab the array reference for the '@' portion and iterate over a complete and separate list rather than having to take a splice of the complete argument array.</p>
<p>It's probably just me, but I find that a little easier to track.</p> <h3>SUPPORTED COMMAND-LINE SYNTAX</h3>
<p>The following list of syntactical options are supported:</p>
<dl> 
<dt>o</dt> 
<dd>Short option bundling (i.e., &quot;rm -rf&quot;)</dd> 
<dt>o</dt> 
<dd>Short option counting (i.e., &quot;ssh -vvv&quot;)</dd> 
<dt>o</dt> 
<dd>Short option argument concatenation (i.e., &quot;cut -d' '&quot;)</dd> 
<dt>o</dt> 
<dd>Long option &quot;equals&quot; argument concatenation (i.e., &quot;./configure --prefix=/usr&quot;)</dd> 
<dt>o</dt> 
<dd>The use of '--' to designate all following arguments are strictly that, even if they look like options.</dd>
</dl>
<p>This module don't support the hash key/value pairs (i.e., -s foo=one bar=two) or argument type validation (<b>Getopt::*</b> can validate string, integer, and floating point argument types). And while it supports a short &amp; long option it doesn't support innumerable aliases in addition. In short, if it isn't explicitly documented it isn't supported, though it probably is in <b>Getopt::*</b>.</p>
<p>There are a few restrictions meant to eliminate confusion:</p>
<dl> 
<dt>1)</dt> 
<dd>Long and short argument concatenation is only allowed if the argument template is '$' (expecting a single argument, only).</dd> 
<dt>2)</dt> 
<dd>Short argument concatenation is furthermore only allowed on arguments that aren't allowed to be bundled with other short options.</dd> 
<dt>3)</dt> 
<dd>Short options supporting bundling can require associate arguments as long as '@' is not part of the argument template.</dd>
</dl> <h2>SUBROUTINES/METHODS</h2> <h3>parseArgs</h3>
<pre>  $rv = parseArgs(@templates, %opts);
  $rv = parseArgs(@templates, %opts, @args);
</pre>
<p>Using the option templates passed as the first reference this function populates the options hash with all of the parsed options found in the passed arguments. The args list reference can be omitted if you wish the function to work off of <b>@ARGV</b><b></b>. Please note that this function makes a working copy of the array, so no alterations will be made to it.</p>
<p>If any options and/or arguments fail to match the option template, or if an option is found with no template, a text message is pushed into an errors array and the function will return a boolean false.</p>
<p>When the options hash is populated extracted arguments to the options are stored in both long and short form as the keys, assuming they were defined in the template. Otherwise it will use whatever form of option was defined.</p>
<p>Any arguments not associated with an option are stored in the options hash in a list associated with the key <b>PAYLOAD</b>.</p> <h3>Paranoid::Args::listErrors</h3>
<pre>  @errors = Paranoid::Args::listErrors();
</pre>
<p>If you need a list of everything that was found wrong during a <b>parseArgs</b> run, from template errors to command-line argument validation failures, you can get all of the messages form <b>listErrors</b>. Please note that we show it fully qualified because it is <b>not</b> exported.</p>
<p>Each time <b>parseArgs</b> is invoked this array is reset.</p> <h3>Paranoid::Args::clearMemory</h3>
<pre>  Paranoid::Args::clearMemory();
</pre>
<p>If the existence of a (most likely) lightly populated array bothers you, you may use this function to empty all internal data structures of their contents. Like <b>listErrors</b> this function is not exported.</p> <h2>OPTION TEMPLATES</h2>
<p>The function provided by this module depends on templates to extract and validate the options and arguments. Each option template looks similar to the following:</p>

<pre>  {
    Short         =&gt; 'v',
    Long          =&gt; 'verbose',
    Template      =&gt; '$',
    CountShort    =&gt; 1,
    Multiple      =&gt; 1,
    CanBundle     =&gt; 1,
    ExclusiveOf   =&gt; [],
    AccompaniedBy =&gt; [],
  }
</pre>
<p>This template provides extraction of verbose options in the following (and similar) forms:</p>

<pre>  -vvvvv
  --verbose 5
  --verbose=5
</pre>
<p>If <b>CountShort</b> was instead false you'd have to say '-v 5' instead of '-vvvvv'.</p>
<p>When the <b>parseArgs</b> function is called the options hash passed to it would be populated with:</p>

<pre>  %opts = (
    'v'        =&gt; 5,
    'verbose'  =&gt; 5,
    );
</pre>
<p>The redundancy is intentional. Regardless of whether you look up the short or the long name you will be able to retrieve the cumulative value.</p>
<p>The particulars of all key/value pairs in a template are documented below.</p>
<p><b>NOTES:</b> The default template is as follows:</p>

<pre>        {
            Short         =&gt; undef,
            Long          =&gt; undef,
            Template      =&gt; '',
            Multiple      =&gt; 0, 
            ExclusiveOf   =&gt; [],
            AccompaniedBy =&gt; [],
            CanBundle     =&gt; 0,
            CountShort    =&gt; 0,
            Value         =&gt; undef,
         };
</pre>
<p>When creating your option templates you only need to specify those that differ from the defaults. In addition, there's a few options that are also modified automatically for you. If your template consists of a <i>Short</i> option and has a template of <i>''</i> then <i>CanBundle</i> is automatically set to true.</p>
<p>If <i>CountShort</i> is enabled then <i>Multiple</i> and <i>CanBundle</i> is set to be true as well. Additionally, if there is a <i>Long</i> option, the <i>Template</i> is set to <i>'$'</i>.</p> <h3>Short</h3>
<p><b>Short</b> refers to the form of the short option style (minus the normal preceding '-'). If this is left undefined then no short option is supported.</p>
<p>This parameter is set to undef by default.</p>
<p><b>NOTE:</b> All short option names must be only one character in length and consisting only of alphanumeric characters.</p> <h3>Long</h3>
<p><b>Long</b> refers to the from of the long option style (minus the normal preceding '--'). If this is left undefined then no long option is supported.</p>
<p>This parameter is set to undef by default.</p>
<p><b>NOTE:</b> All long option names must be more than one character in length and consisting only of alphanumeric characters and hyphens.</p> <h3>Template</h3>
<p><b>Template</b> refers to the argument template which informs us how many, if any, arguments are required for this option. A template can consist of zero or more of the following characters:</p>

<pre>  Char  Description
  ========================================================
  $     The option will be followed by a mandatory argument
  @     The option will be followed by one or more arguments
  ''    No additional arguments are expected
</pre>
<p>For simple boolean options (like '-f') you'd use a zero-length string as the template. The associated value of the option will be either a scalar or a list reference, depending on various parameters in the option template.</p>
<p>If the option has a template of '' then it is assumed that it is a boolean option. The associated value in the options hash would then be a scalar:</p>

<pre>  # Template: ''
  # @ARGV:  -vvv
  'v' =&gt; 3
</pre>
<p>with the scalar denoting the number of times it was used in the arguments. It is the same if the template is '$' but CountShort is true. In that case, the template really only applies to the long option (whose argument would set the initial scalar value), while the short options operate purely as an incrementer. However, since everything is processed serially, you get the following results:</p>

<pre>  # Template '$', CountShort is true
  # @ARGV: -vvv --verbose=7 -v --verbose=1 -v
  'v' =&gt; 2
</pre>
<p>If the template is '$', but Multiple is false (mandating that the option be used only once) the associated value is again scalar:</p>

<pre>  # Template: '$'
  # @ARGV: -v3
  'v' =&gt; 3
</pre>
<p>If the template is '$' and Multiple is true then the associated value is an array reference, with the contents of the array being every argument associated with each option invocation:</p>

<pre>  # Template: '$'
  # @ARGV:  --file foo  --file bar
  'file' =&gt; [ 'foo', 'bar' ]
</pre>
<p>If the template is two or more '$' or contains '@' anywhere in the template then the associated value is an array reference. The element where '@' would occur would be an array reference to the list containing everything globbed up by the '@':</p>

<pre>  # Template:  '$@'
  # @ARGV: --chmod 0755 foo bar
  'chmod'   =&gt; [ '0755', [ 'foo', 'bar' ] ]
</pre>
<p>If Multiple is true, each element would be a reference to each invocation of the option, with the element organized internally as in the previous example:</p>

<pre>  # Template: '@'
  # @ARGV:  --add 5 7 2 --add 4 9
  'add'   =&gt; [ [ 5, 7, 2 ], [ 4, 9 ] ]
  # Template: '$@$'
  # @ARGV: --perform one two three four --perform five six seven
  'perform' =&gt; [ [ 'one', [ 'two', 'three' ], 'four'],
                 [ 'five', [ 'six' ], 'seven' ] ]
</pre>
<p>NOTE: You cannot use the '@' character if the short option is allowed to be bundled with other options.</p>
<p>This parameter defaults to '' (boolean options).</p> <h3>Multiple</h3>
<p><b>Multiple</b> is a boolean parameter which, if set, allows an option to be used more than once on the command-line.</p>
<p>This parameter defaults to false.</p> <h3>ExclusiveOf</h3>
<p><b>ExclusiveOf</b> is an array of options that this option cannot be used in conjunction with. If the options in this list contain both short and long names you do not have to list them both. Listing only one of the names will suffice.</p>
<p>This parameter defaults to an empty list.</p> <h3>AccompaniedBy</h3>
<p><b>AccompaniedBy</b> is array of options that this option must be accompanied by. If the options in this list contain both short and long names you do not have to list them both. Listing only one of the names will suffice.</p>
<p>This parameter defaults to an empty list.</p> <h3>CanBundle</h3>
<p><b>CanBundle</b> is a boolean parameter which, if set, allows short options to be bundled as part of a single argument (i.e., combining '-r' and '-f' as '-rf').</p>
<p>This parameter defaults to false.</p>
<p><b>NOTE:</b> if you wish to be able to concatenate a short option and its requisite argument then <b>CanBundle</b> must be set to false.</p>
<p><b>NOTE:</b> if <b>CanBundle</b> is true and each short option requires a mandatory argument those arguments will be associated with each option in the order in which the options were specified. For example, if 'v' and 'S' each expected a mandatory single argument:</p>

<pre>  -vuS foo bar
</pre>
<p>v would be associated with foo, and S with bar. Bundling of short options that use '@' as part of their template is not allowed due to the obvious guaranteed problems which will result.</p> <h2>TEMPLATES</h2>
<p>There are a few convenience templates available to code down on code generation. These are not exported by default, however, so you'll need explicitly import the ones you want or import them with the <b>:all</b> tag.</p> <h3>PA_DEBUG</h3>
<pre>    {
        Short      =&gt; 'D',
        Long       =&gt; 'debug',
        CountShort =&gt; 1,
    };
</pre> <h3>PA_VERBOSE</h3>
<pre>    {
        Short      =&gt; 'v',
        Long       =&gt; 'verbose',
        CountShort =&gt; 1,
     };
</pre> <h3>PA_HELP</h3>
<pre>    {
        Short =&gt; 'h',
        Long  =&gt; 'help',
    };
</pre> <h3>PA_VERSION</h3>
<pre>    {
        Short =&gt; 'V',
        Long  =&gt; 'version',
    };
</pre> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  @otemplates = (
      {
        Short       =&gt; 'v',
        Long        =&gt; 'verbose',
        CountShort  =&gt; 1,
      },
      {
        Short       =&gt; 'f',
        Long        =&gt; 'force',
      },
      {
        Short       =&gt; 'h',
        Long        =&gt; 'host',
        Multiple    =&gt; 1,
        CanBundle   =&gt; 1,
        Template    =&gt; '$',
      },
    );
  # Process @ARGV:  -vvvfh host1 file1 file2 file3
  if (parseArgs(@templates, %opts )) {
    setVerbosity($opts{'verbose'});
    if ($opts{'force'}) {
      foreach (@{ $opts{'host'} }) {
        if (connectToHost($_)) {
          transferFiles(@{ $opts{'PAYLOAD'} });
        }
      }
    }
  } else {
    foreach (@errors) { warn &quot;$_\n&quot; };
  }
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>It is not advisable for you to call <b>parseArgs</b> multiple times in a program to process a list of arguments in sections. parseArgs uses an internal flag to note whether or not its seen the '--' argument, which disables all further recognition of arguments as options. That flag is set to false with every invocation, possibly causing problems for later sections if that flag had been used in a prior section.</p>
<p>This doesn't offer the same range of functionality or flexibility of <b>Getopt::Long</b>.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
