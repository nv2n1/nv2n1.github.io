---
title: "Getopt::Tabular(3)"
name: "getopt-tabular"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-tabular/"
description: "Getopt::Tabular – table-driven argument parsing for Perl 5"
---

<p>Getopt::Tabular – table-driven argument parsing for Perl 5</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Tabular;
(or)
    use Getopt::Tabular qw/GetOptions 
                           SetHelp SetHelpOption 
                           SetError GetError/;
    ...
    &amp;Getopt::Tabular::SetHelp (long_help, usage_string);
    @opt_table = (
                  [section_description, "section"],
                  [option, type, num_values, option_data, help_string],
                  ...
                 );
    &amp;GetOptions (\@opt_table, \@ARGV [, \@newARGV]) || exit 1;</code></pre><h2>DESCRIPTION</h2>
<p><b>Getopt::Tabular</b> is a Perl 5 module for table-driven argument parsing, vaguely inspired by John Ousterhout's Tk_ParseArgv. All you really need to do to use the package is set up a table describing all your command-line options, and call &amp;GetOptions with three arguments: a reference to your option table, a reference to @ARGV (or something like it), and an optional third array reference (say, to @newARGV). &amp;GetOptions will process all arguments in @ARGV, and copy any leftover arguments (i.e. those that are not options or arguments to some option) to the @newARGV array. (If the @newARGV argument is not supplied, &quot;GetOptions&quot; will replace @ARGV with the stripped-down argument list.) If there are any invalid options, &quot;GetOptions&quot; will print an error message and return 0.</p>
<p>Before I tell you all about why Getopt::Tabular is a wonderful thing, let me explain some of the terminology that will keep popping up here.</p>
<dl> 
<dt>argument</dt> 
<dd>any single word appearing on the command-line, i.e. one element of the @ARGV array.</dd> 
<dt>option</dt> 
<dd>an argument that starts with a certain sequence of characters; the default is &quot;-&quot;. (If you like GNU-style options, you can change this to &quot;--&quot;.) In most Getopt::Tabular-based applications, options can come anywhere on the command line, and their order is unimportant (unless one option overrides a previous option). Also, Getopt::Tabular will allow any non-ambiguous abbreviation of options.</dd> 
<dt>option argument</dt> 
<dd>(or <i>value</i>) an argument that immediately follows certain types of options. For instance, if &quot;-foo&quot; is a scalar-valued integer option, and &quot;-foo 3&quot; appears on the command line, then 3 will be the argument to &quot;-foo&quot;.</dd> 
<dt>option type</dt> 
<dd>controls how &quot;GetOptions&quot; deals with an option and the arguments that follow it. (Actually, for most option types, the type interacts with the &quot;num_values&quot; field, which determines whether the option is scalar- or vector-valued. This will be fully explained in due course.)</dd>
</dl> <h2>FEATURES</h2>
<p>Now for the advertising, i.e. why Getopt::Tabular is a good thing.</p>
<ul> <li>Command-line arguments are carefully type-checked, both by pattern and number---e.g. if an option requires two integers, GetOptions makes sure that exactly two integers follow it!</li> <li>The valid command-line arguments are specified in a data structure separate from the call to GetOptions; this makes it easier to have very long lists of options, and to parse options from multiple sources (e.g. the command line, an environment variable, and a configuration file).</li> <li>Getopt::Tabular can intelligently generate help text based on your option descriptions.</li> <li>The type system is extensible, and if you can define your desired argument type using a single Perl regular expression then it's particularly easy to extend.</li> <li>To make your program look smarter, options can be abbreviated and come in any order.</li> <li>   <pre> You can parse options in a &quot;spoof&quot; mode that has no side-effects -- this
is useful for making a validation pass over the command line without
actually doing anything.
    </pre> </li>
</ul>
<p>In general, I have found that Getopt::Tabular tends to encourage programs with long lists of sophisticated options, leading to great flexibility, intelligent operation, and the potential for insanely long command lines.</p> <h2>BASIC OPERATION</h2>
<p>The basic operation of Getopt::Tabular is driven by an <i>option table</i>, which is just a list of <i>option descriptions</i> (otherwise known as option table entries, or just entries). Each option description tells &quot;GetOptions&quot; everything it needs to know when it encounters a particular option on the command line. For instance,</p>

<pre>    [&quot;-foo&quot;, &quot;integer&quot;, 2, \@Foo, &quot;set the foo values&quot;]
</pre>
<p>means that whenever &quot;-foo&quot; is seen on the command line, &quot;GetOptions&quot; is to make sure that the next two arguments are integers, and copy them into the caller's @Foo array. (Well, really into the @Foo array where the option table is defined. This is almost always the same as &quot;GetOptions&quot;' caller, though.)</p>
<p>Typically, you'll group a bunch of option descriptions together like this:</p>

<pre>    @options = 
        ([&quot;-range&quot;, &quot;integer&quot;, 2, \@Range, 
          &quot;set the range of allowed values&quot;],
         [&quot;-file&quot;, &quot;string&quot;, 1, \$File,
           &quot;set the output file&quot;],
         [&quot;-clobber&quot;, &quot;boolean&quot;, 0, \$Clobber,
           &quot;clobber existing files&quot;], 
         ...
        );
</pre>
<p>and then call &quot;GetOptions&quot; like this:</p>

<pre>    &amp;GetOptions (\@options, \@ARGV) || exit 1;
</pre>
<p>which replaces @ARGV with a new array containing all the arguments left-over after options and their arguments have been removed. You can also call &quot;GetOptions&quot; with three arguments, like this:</p>

<pre>    &amp;GetOptions (\@options, \@ARGV, \@newARGV) || exit 1;
</pre>
<p>in which case @ARGV is untouched, and @newARGV gets the leftover arguments.</p>
<p>In case of error, &quot;GetOptions&quot; prints enough information for the user to figure out what's going wrong. If you supply one, it'll even print out a brief usage message in case of error. Thus, it's enough to just &quot;exit 1&quot; when &quot;GetOptions&quot; indicates an error by returning 0.</p>
<p>Detailed descriptions of the contents of an option table entry are given next, followed by the complete run-down of available types, full details on error handling, and how help text is generated.</p> <h2>OPTION TABLE ENTRIES</h2>
<p>The fields in the option table control how arguments are parsed, so it's important to understand each one in turn. First, the format of entries in the table is fairly rigid, even though this isn't really necessary with Perl. It's done that way to make the Getopt::Tabular code a little easier; the drawback is that some entries will have unused values (e.g. the &quot;num_values&quot; field is never used for boolean options, but you still have to put something there as a place-holder). The fields are as follows:</p>
<dl> 
<dt>option</dt> 
<dd>This is the option name, e.g. &quot;-verbose&quot; or &quot;-some_value&quot;. For most option types, this is simply an option prefix followed by text; for boolean options, however, it can be a little more complicated. (The exact rules are discussed under &quot;OPTION TYPES&quot;.) And yes, even though you tell Getopt::Tabular the valid option prefixes, you still have to put one onto the option names in the table.</dd> 
<dt>type</dt> 
<dd>The option type decides what action will be taken when this option is seen on the command line, and (if applicable) what sort of values will be accepted for this option. There are three broad classes of types: those that imply copying data from the command line into some variable in the caller's space; those that imply copying constant data into the caller's space without taking any more arguments from the command line; and those that imply some other action to be taken. The available option types are covered in greater detail below (see &quot;OPTION TYPES&quot;), but briefly: &quot;string&quot;, &quot;integer&quot;, and &quot;float&quot; all imply copying values from the command line to a variable; &quot;constant&quot;, &quot;boolean&quot;, &quot;copy&quot;, &quot;arrayconst&quot;, and &quot;hashconst&quot; all imply copying some pre-defined data into a variable; &quot;call&quot; and &quot;eval&quot; allow the execution of some arbitrary subroutine or chunk of code; and &quot;help&quot; options will cause &quot;GetOptions&quot; to print out all available help text and return 0.</dd> 
<dt>num_values</dt> 
<dd>for &quot;string&quot;, &quot;integer&quot;, and &quot;float&quot; options, this determines whether the option is a scalar (<b>num_values</b> = 1) or vector (<b>num_values</b> &gt; 1) option. (Note that whether the option is scalar- or vector-valued has an important influence on what you must supply in the <b>option_data</b> field!) For &quot;constant&quot;, &quot;copy&quot;, &quot;arrayconst&quot;, and &quot;hashconst&quot; option types, <b>num_values</b> is a bit of a misnomer: it actually contains the value (or a reference to it, if array or hash) to be copied when the option is encountered. For &quot;call&quot; options, <b>num_values</b> can be used to supply extra arguments to the called subroutine. In any case, though, you can think of <b>num_values</b> as an input value. For &quot;boolean&quot; and &quot;eval&quot; options, <b>num_values</b> is ignored and should be &quot;undef&quot; or 0.</dd> 
<dt>option_data</dt> 
<dd>For &quot;string&quot;, &quot;integer&quot;, &quot;float&quot;, &quot;boolean&quot;, &quot;constant&quot;, &quot;copy&quot;, &quot;arrayconst&quot;, and &quot;hashconst&quot; types, this must be a reference to the variable into which you want &quot;GetOptions&quot; to copy the appropriate thing. The &quot;appropriate thing&quot; is either the argument(s) following the option, the constant supplied as <b>num_values</b>, or 1 or 0 (for boolean options). <p>For &quot;boolean&quot;, &quot;constant&quot;, &quot;copy&quot;, and scalar-valued &quot;string&quot;, &quot;integer&quot;, and &quot;float&quot; options, this must be a scalar reference. For vector-valued &quot;string&quot;, &quot;integer&quot;, and &quot;float&quot; options (<b>num_values</b> &gt; 1), and for &quot;arrayconst&quot; options, this must be an array reference. For &quot;hashconst&quot; options, this must be a hash reference.</p> <p>Finally, <b>option_data</b> is also used as an input value for &quot;call&quot; and &quot;eval&quot; options: for &quot;call&quot;, it should be a subroutine reference, and for &quot;eval&quot; options, it should be a string containing valid Perl code to evaluate when the option is seen. The subroutine called by a &quot;call&quot; option should take at least two arguments: a string, which is the actual option that triggered the call (because the same subroutine could be tied to many options), and an array reference, which contains all command line arguments after that option. (Further arguments can be supplied in the <b>num_values</b> field.) The subroutine may freely modify this array, and those modifications will affect the behaviour of &quot;GetOptions&quot; afterwards.</p> <p>The chunk of code passed to an &quot;eval&quot; option is evaluated in the package from which &quot;GetOptions&quot; is called, and does not have access to any internal Getopt::Tabular data.</p> </dd> 
<dt>help_string</dt> 
<dd>(optional) a brief description of the option. Don't worry about formatting this in any way; when &quot;GetOptions&quot; has to print out your help, it will do so quite nicely without any intervention. If the help string is not defined, then that option will not be included in the option help text. (However, you could supply an empty string -- which is defined -- to make &quot;GetOptions&quot; just print out the option name, but nothing else.)</dd> 
<dt>arg_desc</dt> 
<dd>(optional) an even briefer description of the values that you expect to follow your option. This is mainly used to supply place-holders in the help string, and is specified separately so that &quot;GetOptions&quot; can act fairly intelligently when formatting a help message. See &quot;HELP TEXT&quot; for more information.</dd>
</dl> <h2>OPTION TYPES</h2>
<p>The option type field is the single-most important field in the table, as the type for an option &quot;-foo&quot; determines (along with <b>num_values</b>) what action &quot;GetOptions&quot; takes when it sees &quot;-foo&quot; on the command line: how many following arguments become &quot;-foo&quot;'s arguments, what regular expression those arguments must conform to, or whether some other action should be taken.</p>
<p>As mentioned above, there are three main classes of argument types:</p>
<dl> 
<dt>argument-driven options</dt> 
<dd>These are options that imply taking one or more option arguments from the command line after the option itself is taken. The arguments are then copied into some variable supplied (by reference) in the option table entry.</dd> 
<dt>constant-valued options</dt> 
<dd>These are options that have a constant value associated with them; when the option is seen on the command line, that constant is copied to some variable in the caller's space. (Both the constant and the value are supplied in the option table entry.) Constants can be scalars, arrays, or hashes.</dd> 
<dt>other options</dt> 
<dd>These imply some other action to be taken, usually supplied as a string to &quot;eval&quot; or a subroutine to call.</dd>
</dl> <h3>Argument-driven option types</h3>
<dl> 
<dt>string, integer, float</dt> 
<dd>These are the option types that imply &quot;option arguments&quot;, i.e. arguments after the option that will be consumed when that option is encountered on the command line and copied into the caller's space via some reference. For instance, if you want an option &quot;-foo&quot; to take a single string as an argument, with that string being copied to the scalar variable $Foo, then you would have this entry in your option table:  <pre>    [&quot;-foo&quot;, &quot;string&quot;, 1, \$Foo]
    </pre> <p>(For conciseness, I've omitted the <b>help_string</b> and <b>argdesc</b> entries in all of the example entries in this section. In reality, you should religiously supply help text in order to make your programs easier to use and easier to maintain.)</p> <p>If <b>num_values</b> is some <i>n</i> greater than one, then the <b>option_data</b> field must be an <i>array</i> reference, and <i>n</i> arguments are copied from the command line into that array. (The array is clobbered each time &quot;-foo&quot; is encountered, not appended to.) In this case, &quot;-foo&quot; is referred to as a <i>vector-valued</i> option, as it must be followed by a fixed number of arguments. (Eventually, I plan to add <i>list-valued</i> options, which take a variable number of arguments.) For example an option table like</p>  <pre>    [&quot;-foo&quot;, &quot;string&quot;, 3, \@Foo]
    </pre> <p>would result in the @Foo array being set to the three strings immediately following any &quot;-foo&quot; option on the command line.</p> <p>The only difference between <b>string</b>, <b>integer</b>, and <b>float</b> options is how picky &quot;GetOptions&quot; is about the value(s) it will accept. For <b>string</b> options, anything is OK; for <b>integer</b> options, the values must look like integers (i.e., they must match &quot;/[+-]?\d+/&quot;); for <b>float</b> options, the values must look like C floating point numbers (trust me, you don't want to see the regexp for this). Note that since string options will accept anything, they might accidentally slurp up arguments that are meant to be further options, if the user forgets to put the correct string. For instance, if &quot;-foo&quot; and &quot;-bar&quot; are both scalar-valued string options, and the arguments &quot;-foo -bar&quot; are seen on the command-line, then &quot;-bar&quot; will become the argument to &quot;-foo&quot;, and never be processed as an option itself. (This could be construed as either a bug or a feature. If you feel really strongly that it's a bug, then complain and I'll consider doing something about it.)</p> <p>If not enough arguments are found that match the required regular expression, &quot;GetOptions&quot; prints to standard error a clear and useful error message, followed by the usage summary (if you supplied one), and returns 0. The error messages look something like &quot;-foo option must be followed by an integer&quot;, or &quot;-foo option must be followed by 3 strings&quot;, so it really is enough for your program to &quot;exit 1&quot; without printing any further message.</p> </dd> 
<dt>User-defined patterns</dt> 
<dd>Since the three option types described above are defined by nothing more than a regular expression, it's easy to define your own option types. For instance, let's say you want an option to accept only strings of upper-case letters. You could then call &amp;Getopt::Tabular::AddPatternType as follows:  <pre>    &amp;Getopt::Tabular::AddPatternType
      (&quot;upperstring&quot;, &quot;[A-Z]+&quot;, &quot;uppercase string&quot;)
    </pre> <p>Note that the third parameter is optional, and is only supplied to make error messages clearer. For instance, if you now have a scalar-valued option &quot;-zap&quot; of type &quot;upperstring&quot;:</p>  <pre>   [&quot;-zap&quot;, &quot;upperstring&quot;, 1, \$Zap]
    </pre> <p>and the user gets it wrong and puts an argument that doesn't consist of all uppercase letters after &quot;-zap&quot;, then &quot;GetOptions&quot; will complain that &quot;-zap option must be followed by an uppercase string&quot;. If you hadn't supplied the third argument to &amp;AddType, then the error message would have been the slightly less helpful &quot;-zap option must be followed by an upperstring&quot;. Also, you might have to worry about how &quot;GetOptions&quot; pluralizes your description: in this case, it will simply add an &quot;s&quot;, which works fine much of the time, but not always. Alternately, you could supply a two-element list containing the singular and plural forms:</p>  <pre>    &amp;Getopt::Tabular::AddPatternType
      (&quot;upperstring&quot;, &quot;[A-Z]+&quot;, 
        [&quot;string of uppercase letters&quot;, &quot;strings of uppercase letters&quot;])
    </pre> <p>So, if &quot;-zap&quot; instead expects three &quot;upperstring&quot;s, and the user goofs, then the error message would be (in the first example) &quot;-zap option must be followed by 3 uppercase strings&quot; or &quot;-zap option must be followed by three strings of uppercase letters&quot; (second example).</p> <p>Of course, if you don't intend to have vector-valued options of your new type, pluralization hardly matters. Also, while it might seem that this is a nice stab in the direction of multi-lingual support, the error messages are still hard-coded to English in other places. Maybe in the next version...</p> </dd>
</dl> <h3>Constant-valued option types</h3>
<dl> 
<dt>boolean</dt> 
<dd>For <b>boolean</b> options, <b>option_data</b> must be a scalar reference; <b>num_values</b> is ignored (you can just set it to &quot;undef&quot; or 0). Booleans are slightly weird in that every boolean option implies <i>two</i> possible arguments that will be accepted on the command line, called the positive and negative alternatives. The positive alternative (which is what you specify as the option name) results in a true value, while the negative alternative results in false. Most of the time, you can let &quot;GetOptions&quot; pick the negative alternative for you: it just inserts &quot;no&quot; after the option prefix, so &quot;-clobber&quot; becomes &quot;-noclobber&quot;. (More precisely, &quot;GetOptions&quot; tests all option prefixes until one of them matches at the beginning of the option name. It then inserts &quot;no&quot; between this prefix and the rest of the string. So, if you want to support both GNU-style options (like &quot;--clobber&quot;) and one-hyphen options (&quot;-c&quot;), be sure to give &quot;--&quot; <i>first</i> when setting the option patterns with &amp;SetOptionPatterns. Otherwise, the negative alternative to &quot;--clobber&quot; will be &quot;-no-clobber&quot;, which might not be what you wanted.) Sometimes, though, you want to explicitly specify the negative alternative. This is done by putting both alternatives in the option name, separated by a vertical bar, e.g. &quot;-verbose|-quiet&quot;. <p>For example, the above two examples might be specified as</p>  <pre>    [&quot;-clobber&quot;, &quot;boolean&quot;, undef, \$Clobber],
    [&quot;-verbose|-quiet&quot;, &quot;boolean&quot;, undef, \$Verbose],...);
    </pre> <p>If &quot;-clobber&quot; is seen on the command line, $Clobber will be set to 1; if &quot;-noclobber&quot; is seen, then $Clobber will be set to 0. Likewise, &quot;-verbose&quot; results in $Verbose being set to 1, and &quot;-quiet&quot; will set $Verbose to 0.</p> </dd> 
<dt>const</dt> 
<dd>For <b>const</b> options, put a scalar value (<i>not</i> reference) in <b>num_values</b>, and a scalar reference in <b>option_data</b>. For example:  <pre>    [&quot;-foo&quot;, &quot;const&quot;, &quot;hello there&quot;, \$Foo]
    </pre> <p>On encountering &quot;-foo&quot;, &quot;GetOptions&quot; will copy &quot;hello there&quot; to $Foo.</p> </dd> 
<dt>arrayconst</dt> 
<dd>For <b>arrayconst</b> options, put an array reference (input) (<i>not</i> an array value) in <b>num_values</b>, and another array reference (output) in <b>option_data</b>. For example:  <pre>    [&quot;-foo&quot;, &quot;arrayconst&quot;, [3, 6, 2], \@Foo]
    </pre> <p>On encountering &quot;-foo&quot;, &quot;GetOptions&quot; will copy the array &quot;(3,6,2)&quot; into @Foo.</p> </dd> 
<dt>hashconst</dt> 
<dd>For <b>hashconst</b> options, put a hash reference (input) (<i>not</i> a hash value) in <b>num_values</b>, and another hash reference (output) in <b>option_data</b>. For example:  <pre>    [&quot;-foo&quot;, &quot;hashconst&quot;, { &quot;Perl&quot;   =&gt; &quot;Larry Wall&quot;,
                            &quot;C&quot;      =&gt; &quot;Dennis Ritchie&quot;,
                            &quot;Pascal&quot; =&gt; &quot;Niklaus Wirth&quot; },
     \%Inventors]
    </pre> <p>On encountering &quot;-foo&quot;, &quot;GetOptions&quot; will copy into %Inventors a hash relating various programming languages to the culprits primarily responsible for their invention.</p> </dd> 
<dt>copy</dt> 
<dd><b>copy</b> options act just like <b>const</b> options, except when <b>num_values</b> is undefined. In that case, the option name itself will be copied to the scalar referenced by <b>option_data</b>, rather than the &quot;undef&quot; value that would be copied under these circumstances with a <b>const</b> option. This is useful when one program accepts options that it simply passes to a sub-program; for instance, if <i>prog1</i> calls <i>prog2</i>, and <i>prog2</i> might be run with the -foo option, then <i>prog1</i>'s argument table might have this option:  <pre>    [&quot;-foo&quot;, &quot;copy&quot;, undef, \$Foo, 
     &quot;run prog2 with the -foo option&quot;]
    </pre> <p>and later on, you would run <i>prog2</i> like this:</p>  <pre>    system (&quot;prog2 $Foo ...&quot;);
    </pre> <p>That way, if &quot;-foo&quot; is never seen on <i>prog1</i>'s command line, $Foo will be untouched, and will expand to the empty string when building the command line for <i>prog2</i>.</p> <p>If <b>num_values</b> is anything other than &quot;undef&quot;, then <b>copy</b> options behave just like <b>constant</b> options.</p> </dd>
</dl> <h3>Other option types</h3>
<dl> 
<dt>call</dt> 
<dd>For <b>call</b> options, <b>option_data</b> must be a reference to a subroutine. The subroutine will be called with at least two arguments: a string containing the option that triggered the call (because the same subroutine might be activated by many options), a reference to an array containing all remaining command-line arguments after the option, and other arguments specified using the <b>num_values</b> field. (To be used for this purpose, <b>num_values</b> must be an array reference; otherwise, it is ignored.) For example, you might define a subroutine  <pre>    sub process_foo
    {
       my ($opt, $args, $dest) = @_;
       $$dest = shift @$args;    # not quite right! (see below)
    }
    </pre> <p>with a corresponding option table entry:</p>  <pre>    [&quot;-foo&quot;, &quot;call&quot;, [\$Foo], \&amp;process_foo]
    </pre> <p>and then &quot;-foo&quot; would act just like a scalar-valued string option that copies into $Foo. (Well, <i>almost</i> ... read on.)</p> <p>A subtle point that might be missed from the above code: the value returned by &amp;process_foo <i>does</i> matter: if it is false, then &quot;GetOptions&quot; will return 0 to its caller, indicating failure. To make sure that the user gets a useful error message, you should supply one by calling &quot;SetError&quot;; doing so will prevent &quot;GetOptions&quot; from printing out a rather mysterious (to the end user, at least) message along the lines of &quot;subroutine call failed&quot;. The above example has two subtle problems: first, if the argument following &quot;-foo&quot; is an empty string, then &quot;process_foo&quot; will return the empty string---a false value---thus causing &quot;GetOptions&quot; to fail confusingly. Second, if there no arguments after &quot;-foo&quot;, then &quot;process_foo&quot; will return &quot;undef&quot;---again, a false value, causing &quot;GetOptions&quot; to fail.</p> <p>To solve these problems, we have to define the requirements for the &quot;-foo&quot; option a little more rigorously. Let's say that any string (including the empty string) is valid, but that there must be something there. Then &quot;process_foo&quot; is written as follows:</p>  <pre>    sub process_foo
    {
       my ($opt, $args, $dest) = @_;
       $$dest = shift @$args;
       (defined $$dest) &amp;&amp; return 1;
       &amp;Getopt::Tabular::SetError 
         (&quot;bad_foo&quot;, &quot;$opt option must be followed by a string&quot;);
       return 0;
    }
    </pre> <p>The &quot;SetError&quot; routine actually takes two arguments: an error class and an error message. This is explained fully in the &quot;ERROR HANDLING&quot; section, below. And, if you find yourself writing a lot of routines like this, &quot;SetError&quot; is optionally exported from &quot;Getopt::Tabular&quot;, so you can of course import it into your main package like this:</p>  <pre>    use Getopt::Tabular qw/GetOptions SetError/;
    </pre> </dd> 
<dt>eval</dt> 
<dd>An <b>eval</b> option specifies a chunk of Perl code to be executed (&quot;eval&quot;'d) when the option is encountered on the command line. The code is supplied (as a string) in the <b>option_data</b> field; again, <b>num_values</b> is ignored. For example:  <pre>    [&quot;-foo&quot;, &quot;eval&quot;, undef, 
     'print &quot;-foo seen on command line\n&quot;']
    </pre> <p>will cause &quot;GetOptions&quot; to print out (via an &quot;eval&quot;) the string &quot;-foo seen on the command line\n&quot; when -foo is seen. No other action is taken apart from what you include in the eval string. The code is evaluated in the package from which &quot;GetOptions&quot; was called, so you can access variables and subroutines in your program easily. If any error occurs in the &quot;eval&quot;, &quot;GetOptions&quot; complains loudly and returns 0.</p> <p>Note that the supplied code is always evaluated in a &quot;no strict&quot; environment---that's because <i>Getopt::Tabular</i> is itself &quot;use strict&quot;-compliant, and I didn't want to force strictness on every quick hack that uses the module. (Especially since <b>eval</b> options seem to be used mostly in quick hacks.) (Anyone who knows how to fetch the strictness state for another package or scope is welcome to send me hints!) However, the <b>-w</b> state is untouched.</p> </dd> 
<dt>section</dt> 
<dd><b>section</b> options are just used to help formatting the help text. See &quot;HELP TEXT&quot; below for more details.</dd>
</dl> <h2>ERROR HANDLING</h2>
<p>Generally, handling errors in the argument list is pretty transparent: &quot;GetOptions&quot; (or one of its minions) generates an error message and assigns an error class, &quot;GetOptions&quot; prints the message to the standard error, and returns 0. You can access the error class and error message using the &quot;GetError&quot; routine:</p>

<pre>    ($err_class, $err_msg) = &amp;Getopt::Tabular::GetError ();
</pre>
<p>(Like &quot;SetError&quot;, &quot;GetError&quot; can also be exported from <i>Getopt::Tabular</i>.) The error message is pretty simple---it is an explanation for the end user of what went wrong, which is why &quot;GetOptions&quot; just prints it out and forgets about it. The error class is further information that might be useful for your program; the current values are:</p>
<dl> 
<dt>bad_option</dt> 
<dd>set when something that looks like an option is found on the command line, but it's either unknown or an ambiguous abbreviation.</dd> 
<dt>bad_value</dt> 
<dd>set when an option is followed by an invalid argument (i.e., one that doesn't match the regexp for that type), or the wrong number of arguments.</dd> 
<dt>bad_call</dt> 
<dd>set when a subroutine called via a <b>call</b> option or the code evaluated for an <b>eval</b> option returns a false value. The subroutine or eval'd code can override this by calling &quot;SetError&quot; itself.</dd> 
<dt>bad_eval</dt> 
<dd>set when the code evaluted for an <b>eval</b> option has an error in it.</dd> 
<dt>help</dt> 
<dd>set when the user requests help</dd>
</dl>
<p>Note that most of these are errors on the end user's part, such as bad or missing arguments. There are also errors that can be caused by you, the programmer, such as bad or missing values in the option table; these generally result in &quot;GetOptions&quot; croaking so that your program dies immediately with enough information that you can figure out where the mistake is. <b>bad_eval</b> is a borderline case; there are conceivably cases where the end user's input can result in bogus code to evaluate, so I grouped this one in the &quot;user errors&quot; class. Finally, asking for help isn't really an error, but the assumption is that you probably shouldn't continue normal processing after printing out the help---so &quot;GetOptions&quot; returns 0 in this case. You can always fetch the error class with &quot;GetError&quot; if you want to treat real errors differently from help requests.</p> <h2>HELP TEXT</h2>
<p>One of Getopt::Tabular's niftier features is the ability to generate and format a pile of useful help text from the snippets of help you include in your option table. The best way to illustrate this is with a couple of brief examples. First, it's helpful to know how the user can trigger a help display. This is quite simple: by default, &quot;GetOptions&quot; always has a &quot;-help&quot; option, presence of which on the command line triggers a help display. (Actually, the help option is really your preferred option prefix plus &quot;help&quot;. So, if you like to make GNU-style options to take precedence as follows:</p>

<pre>    &amp;Getopt::Tabular::SetOptionPatterns qw|(--)([\w-]+) (-)(\w+)|;
</pre>
<p>then the help option will be &quot;--help&quot;. There is only one help option available, and you can set it by calling &amp;SetHelpOption (another optional export).</p>
<p>Note that in addition to the option help embedded in the option table, &quot;GetOptions&quot; can optionally print out two other messages: a descriptive text (usually a short paragraph giving a rough overview of what your program does, possibly referring the user to the fine manual page), and a usage text. These are both supplied by calling &amp;SetHelp, e.g.</p>

<pre>    $Help = &lt;&lt;HELP;
    This is the foo program.  It reads one file (specified by -infile),
    operates on it some unspecified way (possibly modified by
    -threshold), and does absolutely nothing with the results.
    (The utility of the -clobber option has yet to be established.)
    HELP
    $Usage = &lt;&lt;USAGE;
    usage: foo [options]
           foo -help to list options
    USAGE
    &amp;Getopt::Tabular::SetHelp ($Help, $Usage)
</pre>
<p>Note that either of the long help or usage strings may be empty, in which case &quot;GetOptions&quot; simply won't print them. In the case where both are supplied, the long help message is printed first, followed by the option help summary, followed by the usage. &quot;GetOptions&quot; inserts enough blank lines to make the output look just fine on its own, so you shouldn't pad either the long help or usage message with blanks. (It looks best if each ends with a newline, though, so setting the help strings with here-documents---as in this example---is the recommended approach.)</p>
<p>As an example of the help display generated by a typical option table, let's take a look at the following:</p>

<pre>    $Verbose = 1;
    $Clobber = 0;
    undef $InFile;
    @Threshold = (0, 1);
    @argtbl = ([&quot;-verbose|-quiet&quot;, &quot;boolean&quot;, 0, \$Verbose,
                &quot;be noisy&quot;],
               [&quot;-clobber&quot;, &quot;boolean&quot;, 0, \$Clobber,
                &quot;overwrite existing files&quot;],
               [&quot;-infile&quot;, &quot;string&quot;, 1, \$InFile,
                &quot;specify the input file from which to read a large &quot; .
                &quot;and sundry variety of data, to which many &quot; .
                &quot;interesting operations will be applied&quot;, &quot;&lt;f&gt;&quot;],
               [&quot;-threshold&quot;, &quot;float&quot;, 2, \@Threshold,
                &quot;only consider values between &lt;v1&gt; and &lt;v2&gt;&quot;,
                &quot;&lt;v1&gt; &lt;v2&gt;&quot;]);
</pre>
<p>Assuming you haven't supplied long help or usage strings, then when &quot;GetOptions&quot; encounters the help option, it will immediately stop parsing arguments and print out the following option summary:</p>

<pre>    Summary of options:
       -verbose    be noisy [default]
       -quiet      opposite of -verbose
       -clobber    overwrite existing files
       -noclobber  opposite of -clobber [default]
       -infile &lt;f&gt; specify the input file from which to read a large and
                   sundry variety of data, to which many interesting
                   operations will be applied
       -threshold &lt;v1&gt; &lt;v2&gt;
                   only consider values between &lt;v1&gt; and &lt;v2&gt; [default: 0 1]
</pre>
<p>There are a number of interesting things to note here. First, there are three option table fields that affect the generation of help text: <b>option</b>, <b>help_string</b>, and <b>argdesc</b>. Note how the <b>argdesc</b> strings are simply option placeholders, usually used to 1) indicate how many values are expected to follow an option, 2) (possibly) imply what form they take (although that's not really shown here), and 3) explain the exact meaning of the values in the help text. <b>argdesc</b> is just a string like the help string; you can put whatever you like in it. What I've shown above is just my personal preference (which may well evolve).</p>
<p>A new feature with version 0.3 of Getopt::Tabular is the inclusion of default values with the help for certain options. A number of conditions must be fulfilled for this to happen for a given option: first, the option type must be one of the &quot;argument-driven&quot; types, such as &quot;integer&quot;, &quot;float&quot;, &quot;string&quot;, or a user-defined type. Second, the option data field must refer either to a defined scalar value (for scalar-valued options) or to a list of one or more defined values (for vector-valued options). Thus, in the above example, the &quot;-infile&quot; option doesn't have its default printed because the $InFile scalar is undefined. Likewise, if the @Threshold array were the empty list &quot;()&quot;, or a list of undefined values &quot;(undef,undef)&quot;, then the default value for &quot;-threshold&quot; also would not have been printed.</p>
<p>The formatting is done as follows: enough room is made on the right hand side for the longest option name, initially omitting the argument placeholders. Then, if an option has placeholders, and there is room for them in between the option and the help string, everything (option, placeholders, help string) is printed together. An example of this is the &quot;-infile&quot; option: here, &quot;-infile &lt;f&gt;&quot; is just small enough to fit in the 12-character column (10 characters because that is the length of the longest option, and 2 blanks), so the help text is placed right after it on the same line. However, the &quot;-threshold&quot; option becomes too long when its argument placeholders are appended to it, so the help text is pushed onto the next line.</p>
<p>In any event, the help string supplied by the caller starts at the same column, and is filled to make a nice paragraph of help. &quot;GetOptions&quot; will fill to the width of the terminal (or 80 columns if it fails to find the terminal width).</p>
<p>Finally, you can have pseudo entries of type <b>section</b>, which are important to make long option lists readable (and one consequence of using Getopt::Tabular is programs with ridiculously long option lists -- not altogether a bad thing, I suppose). For example, this table fragment:</p>

<pre>    @argtbl = (...,
               [&quot;-foo&quot;, &quot;integer&quot;, 1, \$Foo,
                &quot;set the foo value&quot;, &quot;f&quot;],
               [&quot;-enterfoomode&quot;, &quot;call&quot;, 0, \&amp;enter_foo_mode,
                &quot;enter foo mode&quot;],
               [&quot;Non-foo related options&quot;, &quot;section&quot;],
               [&quot;-bar&quot;, &quot;string&quot;, 2, \@Bar,
                &quot;set the bar strings (which have nothing whatsoever &quot; .
                &quot;to do with foo&quot;, &quot;&lt;bar1&gt; &lt;bar2&gt;&quot;], 
               ...);
</pre>
<p>results in the following chunk of help text:</p>

<pre>       -foo f         set the foo value
       -enterfoomode  enter foo mode
    
    -- Non-foo related options ---------------------------------
       -bar b1 b2     set the bar strings (which have nothing
                      whatsoever to do with foo
</pre>
<p>(This example also illustrates a slightly different style of argument placeholder. Take your pick, or invent your own!)</p> <h2>SPOOF MODE</h2>
<p>Since callbacks from the command line (&quot;call&quot; and &quot;eval&quot; options) can do anything, they might be quite expensive. In certain cases, then, you might want to make an initial pass over the command line to ensure that everything is OK before parsing it &quot;for real&quot; and incurring all those expensive callbacks. Thus, &quot;Getopt::Tabular&quot; provides a &quot;spoof&quot; mode for parsing a command line without side-effects. In the simplest case, you can access spoof mode like this:</p>

<pre>   use Getopt::Tabular qw(SpoofGetOptions GetOptions);
     .
     .
     .
   &amp;SpoofGetOptions (\@options, \@ARGV, \@newARGV) || exit 1;
</pre>
<p>and then later on, you would call &quot;GetOptions&quot; with the <i>original</i> @ARGV (so it can do what &quot;SpoofGetOptions&quot; merely pretended to do):</p>

<pre>   &amp;GetOptions (\@options, \@ARGV, \@newARGV) || exit 1;
</pre>
<p>For most option types, any errors that &quot;GetOptions&quot; would catch should also be caught by &quot;SpoofGetOptions&quot; -- so you might initially think that you can get away without that &quot;|| exit 1&quot; after calling &quot;GetOptions&quot;. However, it's a good idea for a couple of reasons. First, you might inadvertently changed @ARGV -- this is usually a bug and a silly thing to do, so you'd probably want your program to crash loudly rather than fail mysteriously later on. Second, and more likely, some of those expensive operations that you're initially avoiding by using &quot;SpoofGetOptions&quot; might themselves fail -- which would cause &quot;GetOptions&quot; to return false where &quot;SpoofGetOption&quot; completes without a problem. (Finally, there's the faint possiblity of bugs in &quot;Getopt::Tabular&quot; that would cause different behaviour in spoof mode and real mode -- this really shouldn't happen, though.)</p>
<p>In reality, using spoof mode requires a bit more work. In particular, the whole reason for spoof argument parsing is to avoid expensive callbacks, but since callbacks can eat any number of command line arguments, you have to emulate them in some way. It's not possible for &quot;SpoofGetOptions&quot; to do this for you, so you have to help out by supplying &quot;spoof&quot; callbacks. As an example, let's say you have a callback option that eats one argument (a filename) and immediately reads that file:</p>

<pre>   @filedata = ();
   sub read_file
   {
      my ($opt, $args) = @_;
      warn (&quot;$opt option requires an argument\n&quot;), return 0 unless @$args;
      my $file = shift @$args;
      open (FILE, $file) ||
         (warn (&quot;$file: $!\n&quot;), return 0);
      push (@filedata, &lt;FILE&gt;);
      close (FILE);
      return 1;
   }
   @options = 
      (['-read_file', 'call', undef, \&amp;read_file]);
</pre>
<p>Since &quot;-read_file&quot; could occur any number of times on the command line, we might end up reading an awful lot of files, and thus it might be a long time before we catch errors late in the command line. Thus, we'd like to do a &quot;spoof&quot; pass over the command line to catch all errors. A simplistic approach would be to supply a spoof callback that just eats one argument and returns success:</p>

<pre>   sub spoof_read_file
   {
      my ($opt, $args) = @_;
      (warn (&quot;$opt option requires an argument\n&quot;), return 0)
         unless @$args;
      shift @$args;
      return 1;
   }
</pre>
<p>Then, you have to tell &quot;Getopt::Tabular&quot; about this alternate callback with no side-effects (apart from eating that one argument):</p>

<pre>   &amp;Getopt::Tabular::SetSpoofCodes (-read_file =&gt; \&amp;spoof_read_file);
</pre>
<p>(&quot;SetSpoofCodes&quot; just takes a list of key/value pairs, where the keys are &quot;call&quot; or &quot;eval&quot; options, and the values are the &quot;no side-effects&quot; callbacks. Naturally, the replacement callback for an &quot;eval&quot; option should be a string, and for a &quot;call&quot; option it should be a code reference. This is not actually checked, however, until you call &quot;SpoofGetOptions&quot;, because &quot;SetSpoofCodes&quot; doesn't know whether options are &quot;call&quot; or &quot;eval&quot; or what.)</p>
<p>A more useful &quot;spoof_read_file&quot;, however, would actually check if the requested file exists -- i.e., we should try to catch as many errors as possible, as early as possible:</p>

<pre>   sub spoof_read_file
   {
      my ($opt, $args) = @_;
      warn (&quot;$opt option requires an argument\n&quot;), return 0
         unless @$args;
      my $file = shift @$args;
      warn (&quot;$file does not exist or is not readable\n&quot;), return 0
         unless -r $file;
      return 1;
   }
</pre>
<p>Finally, you can frequently merge the &quot;real&quot; and &quot;spoof&quot; callback into one subroutine:</p>

<pre>   sub read_file
   {
      my ($opt, $args, $spoof) = @_;
      warn (&quot;$opt option requires an argument\n&quot;), return 0 unless @$args;
      my $file = shift @$args;
      warn (&quot;$file does not exist or is not readable\n&quot;), return 0
         unless -r $file;
      return 1 if $spoof;
      open (FILE, $file) ||
         (warn (&quot;$file: $!\n&quot;), return 0);
      push (@filedata, &lt;FILE&gt;);
      close (FILE);
      return 1;
   }
</pre>
<p>And then, when specifying the replacement callback to &quot;SetSpoofCodes&quot;, just create an anonymous sub that calls &quot;read_file&quot; with $spoof true:</p>

<pre>   &amp;Getopt::Tabular::SetSpoofCodes 
      (-read_file =&gt; sub { &amp;read_file (@_[0,1], 1) });
</pre>
<p>Even though this means a bigger and more complicated callback, you only need <i>one</i> such callback -- the alternative is to carry around both &quot;read_file&quot; and &quot;spoof_read_file&quot;, which might do redundant processing of the argument list.</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;greg@bic.mni.mcgill.ca&gt;</p>
<p>Started in July, 1995 as ParseArgs.pm, with John Ousterhout's Tk_ParseArgv.c as a loose inspiration. Many many features added over the ensuing months; documentation written in a mad frenzy 16-18 April, 1996. Renamed to Getopt::Tabular, revamped, reorganized, and documentation expanded 8-11 November, 1996.</p>
<p>Copyright (c) 1995-97 Greg Ward. All rights reserved. This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>The documentation is bigger than the code, and I still haven't covered option patterns or extending the type system (apart from pattern types). Yow!</p>
<p>No support for list-valued options, although you can roll your own with <b>call</b> options. (See the demo program included with the distribution for an example.)</p>
<p>Error messages are hard-coded to English.</p>
