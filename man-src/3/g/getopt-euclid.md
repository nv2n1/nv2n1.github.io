---
title: "Getopt::Euclid(3)"
name: "getopt-euclid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-euclid/"
description: "Getopt::Euclid – Executable Uniform Command-Line Interface Descriptions"
---

<p>Getopt::Euclid – Executable Uniform Command-Line Interface Descriptions</p> <h2>VERSION</h2>
<p>This document describes Getopt::Euclid version 0.4.5</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Euclid;
    if ($ARGV{-i}) {
        print "Interactive mode...\n";
    }
    for my $x (0..$ARGV{-size}{h}-1) {
        for my $y (0..$ARGV{-size}{w}-1) {
            do_something_with($x, $y);
        }
    }
    __END__
    =head1 NAME
    yourprog - Your program here
    =head1 VERSION
    This documentation refers to yourprog version 1.9.4
    =head1 USAGE
        yourprog [options]  -s[ize]=&lt;h&gt;x&lt;w&gt;  -o[ut][file] &lt;file&gt;
    =head1 REQUIRED ARGUMENTS
    =over
    =item  -s[ize]=&lt;h&gt;x&lt;w&gt;    
    Specify size of simulation
    =for Euclid:
        h.type:    int &gt; 0
        h.default: 24
        w.type:    int &gt;= 10
        w.default: 80
    =item  -o[ut][file] &lt;file&gt;    
    Specify output file
    =for Euclid:
        file.type:    writable
        file.default: '-'
    =back
    =head1 OPTIONS
    =over
    =item  -i
    Specify interactive simulation
    =item  -l[[en][gth]] &lt;l&gt;
    Length of simulation. The default is l.default
    =for Euclid:
        l.type:    int &gt; 0
        l.default: 99
    =item --debug [&lt;log_level&gt;]
    Set the log level. Default is log_level.default but if you provide --debug,
    then it is log_level.opt_default.
    =for Euclid:
        log_level.type:        int
        log_level.default:     0
        log_level.opt_default: 1
    =item --version
    =item --usage
    =item --help
    =item --man
    Print the usual program information
    =back
    Remainder of documentation starts here...
    =head1 AUTHOR
    Damian Conway (DCONWAY@CPAN.org)
    =head1 BUGS
    There are undoubtedly serious bugs lurking somewhere in this code.
    Bug reports and other feedback are most welcome.
    =head1 COPYRIGHT
    Copyright (c) 2005, Damian Conway. All Rights Reserved.
    This module is free software. It may be used, redistributed
    and/or modified under the terms of the Perl Artistic License
    (see http://www.perl.com/perl/misc/Artistic.html)</code></pre><h2>DESCRIPTION</h2>
<p>Getopt::Euclid uses your program's own POD documentation to create a powerful command-line argument parser. This ensures that your program's documented interface and its actual interface always agree.</p>
<p>The created command-line argument parser includes many features such as argument type checking, required arguments, exclusive arguments, optional arguments with default values, automatic usage message, ...</p>
<p>To use the module, simply write the following at the top of your program:</p>

<pre>    use Getopt::Euclid;
</pre>
<p>This will cause Getopt::Euclid to be require'd and its import method will be called. It is important that the import method be allowed to run, so do not invoke Getopt::Euclid in the following manner:</p>

<pre>    # Will not work
    use Getopt::Euclid ();
</pre>
<p>When the module is loaded within a regular Perl program, it will:</p>
<dl> 
<dt>1.</dt> 
<dd>locate any POD in the same *.pl file or its associated *.pod file.</dd> 
<dt>2.</dt> 
<dd>extract information from that POD, most especially from the &quot;=head1 REQUIRED ARGUMENTS&quot; and &quot;=head1 OPTIONS&quot; sections,</dd> 
<dt>3.</dt> 
<dd>build a parser that parses the arguments and options the POD specifies,</dd> 
<dt>4.</dt> 
<dd>remove the command-line arguments from @ARGV and parse them, and</dd> 
<dt>5.</dt> 
<dd>put the results in the global %ARGV variable (or into specifically named optional variables, if you request that -- see &quot;Exporting option variables&quot;).</dd>
</dl>
<p>As a special case, if the module is loaded within some other module (i.e. from within a &quot;.pm&quot; file), it still locates and extracts POD information, but instead of parsing @ARGV immediately, it caches that information and installs an import() subroutine in the caller module. This new import() acts just like Getopt::Euclid's own import, except that it adds the POD from the caller module to the POD of the callee.</p>
<p>All of which just means you can put some or all of your CLI specification in a module, rather than in the application's source file. See &quot;Module interface&quot; for more details.</p> <h2>INTERFACE</h2> <h3>Program interface</h3>
<p>You write:</p>

<pre>    use Getopt::Euclid;
</pre>
<p>and your command-line is parsed automagically.</p> <h3>Module interface</h3>
<dl> 
<dt><b>import()</b></dt> 
<dd>You write:  <pre>    use Getopt::Euclid;
    </pre> <p>and your module will then act just like Getopt::Euclid (i.e. you can use your module <i>instead</i> of Getopt::Euclid&gt;, except that your module's POD will also be prepended to the POD of any module that loads yours. In other words, you can use Getopt::Euclid in a module to create a standard set of CLI arguments, which can then be added to any application simply by loading your module.</p> <p>To accomplish this trick Getopt::Euclid installs an import() subroutine in your module. If your module already has an import() subroutine defined, terrible things happen. So do not do that.</p> <p>You may also short-circuit the import method within your calling program to have the POD from several modules included for argument parsing.</p>  <pre>    use Module1::Getopt (); # No argument parsing
    use Module2::Getopt (); # No argument parsing
    use Getopt::Euclid;     # Arguments parsed
    </pre> </dd> 
<dt><b>process_args()</b></dt> 
<dd>Alternatively, to parse arguments from a source different from @ARGV, use the process_args() subroutine.  <pre>    use Getopt::Euclid qw(:defer);
    my @args = ( '-in', 'file.txt', '-out', 'results.txt' );
    Getopt::Euclid-&gt;process_args(\@args);
    </pre> <p>If you want to use the :minimal or :vars mode in this type of scenario, you can pass extra options to process_args():</p>  <pre>    use Getopt::Euclid qw(:defer);
    my @args = ( '-in', 'file.txt', '-out', 'results.txt' );
    Getopt::Euclid-&gt;process_args(\@args, {-minimal =&gt; 1, -vars =&gt; 'prefix_'});
    </pre> <p>This is particularly when you plan on processing POD manually.</p> </dd> 
<dt><b>process_pods()</b></dt> 
<dd>Similarly, to parse argument specifications from a source different than the current script (and its dependencies), use the process_pods() subroutine.  <pre>    use Getopt::Euclid ();
    my @pods = ( 'script.pl', 'Module.pm' );
    $Getopt::Euclid::MAN = Getopt::Euclid-&gt;process_pods(\@pods, {-strict =&gt; 1});
    my @args = ( '-in', 'file.txt', '-out', 'results.txt' );
    Getopt::Euclid-&gt;process_args(\@args);
    </pre> <p>By default, this method will look for .pod files associated with the given .pl and .pm files and use these .pod files preferentially when available. Set -strict to 1 to only use the given files.</p> </dd>
</dl> <h3>POD interface</h3>
<p>This is where all the action is. POD markup can be placed in a .pod file that has the same prefix as the corresponding Perl file. Alternatively, POD can be inserted anywhere in the Perl code, but is typically added either after an __END__ statement (like in the SYNOPSIS), or interspersed in the code:</p>

<pre>    use Getopt::Euclid;
    =head1 NAME
    yourprog - Your program here
    =head1 REQUIRED ARGUMENTS
    =over
    =item  -s[ize]=&lt;h&gt;x&lt;w&gt;    
    Specify size of simulation
    =for Euclid:
        h.type:    int &gt; 0
        h.default: 24
        w.type:    int &gt;= 10
        w.default: 80
    =back
    =head1 OPTIONS
    =over
    =item  -i
    Specify interactive simulation
    =back
    =cut
    # Getopt::Euclid has parsed commandline parameters and stored them in %ARGV
    if ($ARGV{-i}) {
        print &quot;Interactive mode...\n&quot;;
    }
    for my $x (0..$ARGV{-size}{h}-1) {
        for my $y (0..$ARGV{-size}{w}-1) {
            do_something_with($x, $y);
        }
    }
</pre>
<p>When Getopt::Euclid is loaded in a non-&quot;.pm&quot; file, it searches that file for the following POD documentation:</p>
<dl> 
<dt>=head1 NAME</dt> 
<dd>Getopt::Euclid ignores the name specified here. In fact, if you use the standard &quot;--help&quot;, &quot;--usage&quot;, &quot;--man&quot;, &quot;--podfile&quot;, or &quot;--version&quot; arguments (see &quot;Standard arguments&quot;), the module replaces the name specified in this POD section with the actual name by which the program was invoked (i.e. with $0).</dd> 
<dt>=head1 USAGE</dt> 
<dd>Getopt::Euclid ignores the usage line specified here. If you use the standard &quot;--help&quot;, &quot;--usage&quot;, &quot;--man&quot; or &quot;--podfile&quot; arguments, the module replaces the usage line specified in this POD section with a usage line that reflects the actual interface that the module has constructed.</dd> 
<dt>=head1 VERSION</dt> 
<dd>Getopt::Euclid extracts the current version number from this POD section. To do that it simply takes the first substring that matches <i>&lt;digit&gt;</i>.<i>&lt;digit&gt;</i> or <i>&lt;digit&gt;</i>_<i>&lt;digit&gt;</i>. It also accepts one or more additional trailing .<i>&lt;digit&gt;</i> or _<i>&lt;digit&gt;</i>, allowing for multi-level and &quot;alpha&quot; version numbers such as:  <pre>    =head1 VERSION
    
    This is version 1.2.3
    </pre> <p>or:</p>  <pre>    =head1 VERSION
    
    This is alpha release 1.2_34
    </pre> <p>You may also specify the version number in your code. However, in order for Getopt::Euclid to properly read it, it must be in a &quot;BEGIN&quot; block:</p>  <pre>    BEGIN { use version; our $VERSION = qv('1.2.3') }
    use Getopt::Euclid;
    </pre> <p>Euclid stores the version as $Getopt::Euclid::SCRIPT_VERSION.</p> </dd> 
<dt>=head1 REQUIRED ARGUMENTS</dt> 
<dd>Getopt::Euclid uses the specifications in this POD section to build a parser for command-line arguments. That parser requires that every one of the specified arguments is present in any command-line invocation. See &quot;Specifying arguments&quot; for details of the specification syntax. <p>The actual headings that Getopt::Euclid can recognize here are:</p>  <pre>    =head1 [STANDARD|STD|PROGRAM|SCRIPT|CLI|COMMAND[-| ]LINE] [REQUIRED|MANDATORY] [PARAM|PARAMETER|ARG|ARGUMENT][S]
    </pre> <p><b>Caveat:</b> Do not put additional subheadings (=headX) inside the REQUIRED ARGUMENTS section.</p> </dd> 
<dt>=head1 OPTIONS</dt> 
<dd>Getopt::Euclid uses the specifications in this POD section to build a parser for command-line arguments. That parser does not require that any of the specified arguments is actually present in a command-line invocation. Again, see &quot;Specifying arguments&quot; for details of the specification syntax. <p>Typically a program will specify both &quot;REQUIRED ARGUMENTS&quot; and &quot;OPTIONS&quot;, but there is no requirement that it supply both, or either.</p> <p>The actual headings that Getopt::Euclid recognizes here are:</p>  <pre>    =head1 [STANDARD|STD|PROGRAM|SCRIPT|CLI|COMMAND[-| ]LINE] OPTION[AL|S] [PARAM|PARAMETER|ARG|ARGUMENT][S]
    </pre> <p><b>Caveat:</b> Do not put additional subheadings (=headX) inside the REQUIRED ARGUMENTS section.</p> </dd> 
<dt>=head1 COPYRIGHT</dt> 
<dd>Getopt::Euclid prints this section whenever the standard &quot;--version&quot; option is specified on the command-line. <p>The actual heading that Getopt::Euclid recognizes here is any heading containing any of the words &quot;COPYRIGHT&quot;, &quot;LICENCE&quot;, or &quot;LICENSE&quot;.</p> </dd>
</dl> <h3>Specifying arguments</h3>
<p>Each required or optional argument is specified in the POD in the following format:</p>

<pre>    =item ARGUMENT_STRUCTURE
    ARGUMENT_DESCRIPTION
    =for Euclid:
        ARGUMENT_OPTIONS
        PLACEHOLDER_CONSTRAINTS
</pre>
<p><i>Argument structure</i></p>
<ul> <li>Each argument is specified as an &quot;=item&quot;.</li> <li>Any part(s) of the specification that appear in square brackets are treated as optional.</li> <li>Any parts that appear in angle brackets are placeholders for actual values that must be specified on the command-line.</li> <li>Any placeholder that is immediately followed by &quot;...&quot; may be repeated as many times as desired.</li> <li>Any whitespace in the structure specifies that any amount of whitespace (including none) is allowed at the same position on the command-line.</li> <li>A vertical bar indicates the start of an alternative variant of the argument.</li>
</ul>
<p>For example, the argument specification:</p>

<pre>    =item -i[n] [=] &lt;file&gt; | --from &lt;file&gt;
</pre>
<p>indicates that any of the following may appear on the command-line:</p>

<pre>    -idata.txt    -i data.txt    -i=data.txt    -i = data.txt
                                     
    -indata.txt   -in data.txt   -in=data.txt   -in = data.txt
    --from data.text
</pre>
<p>as well as any other combination of whitespacing.</p>
<p>Any of the above variations would cause all three of:</p>

<pre>    $ARGV{'-i'}
    $ARGV{'-in'}
    $ARGV{'--from'}
</pre>
<p>to be set to the string 'data.txt'.</p>
<p>You could allow the optional &quot;=&quot; to also be an optional colon by specifying:</p>

<pre>    =item -i[n] [=|:] &lt;file&gt;
</pre>
<p>Optional components may also be nested, so you could write:</p>

<pre>    =item -i[n[put]] [=] &lt;file&gt;
</pre>
<p>which would allow &quot;-i&quot;, &quot;-in&quot;, and &quot;-input&quot; as synonyms for this argument and would set all three of $ARGV{'-i'}, $ARGV{'-in'}, and $ARGV{'-input'} to the supplied file name.</p>
<p>The point of setting every possible variant within %ARGV is that this allows you to use a single key (say $ARGV{'-input'}, regardless of how the argument is actually specified on the command-line.</p> <h3>Repeatable arguments</h3>
<p>Normally Getopt::Euclid only accepts each specified argument once, the first time it appears in @ARGV. However, you can specify that an argument may appear more than once, using the &quot;repeatable&quot; option:</p>

<pre>    =item file=&lt;filename&gt;
    =for Euclid:
        repeatable
</pre>
<p>When an argument is marked repeatable the corresponding entry of %ARGV will not contain a single value, but rather an array reference. If the argument also has &quot;Multiple placeholders&quot;, then the corresponding entry in %ARGV will be an array reference with each array entry being a hash reference.</p> <h3>Boolean arguments</h3>
<p>If an argument has no placeholders it is treated as a boolean switch and its entry in %ARGV will be true if the argument appeared in @ARGV.</p>
<p>For a boolean argument, you can also specify variations that are <i>false</i>, if they appear. For example, a common idiom is:</p>

<pre>    =item --print
    Print results
    =item --noprint
    Do not print results
</pre>
<p>These two arguments are effectively the same argument, just with opposite boolean values. However, as specified above, only one of $ARGV{'--print'} and $ARGV{'--noprint'} will be set.</p>
<p>As an alternative you can specify a single argument that accepts either value and sets both appropriately:</p>

<pre>    =item --[no]print
    [Do not] print results
    =for Euclid:
        false: --noprint
</pre>
<p>With this specification, if &quot;--print&quot; appears in @ARGV, then $ARGV{'--print'} will be true and $ARGV{'--noprint'} will be false. On the other hand, if &quot;--noprint&quot; appears in @ARGV, then $ARGV{'--print'} will be false and $ARGV{'--noprint'} will be true.</p>
<p>The specified false values can follow any convention you wish:</p>

<pre>    =item [+|-]print
    =for Euclid:
        false: -print
</pre>
<p>or:</p>

<pre>    =item -report[_no[t]]
    =for Euclid:
        false: -report_no[t]
</pre>
<p>et cetera.</p> <h3>Multiple placeholders</h3>
<p>An argument can have two or more placeholders:</p>

<pre>    =item -size &lt;h&gt; &lt;w&gt;
</pre>
<p>The corresponding command line argument would then have to provide two values:</p>

<pre>    -size 24 80
</pre>
<p>Multiple placeholders can optionally be separated by literal characters (which must then appear on the command-line). For example:</p>

<pre>    =item -size &lt;h&gt;x&lt;w&gt;
</pre>
<p>would then require a command-line of the form:</p>

<pre>    -size 24x80
</pre>
<p>If an argument has two or more placeholders, the corresponding entry in %ARGV becomes a hash reference, with each of the placeholder names as one key. That is, the above command-line would set both &quot;$ARGV{'-size'}{'h'}&quot; and &quot;$ARGV{'-size'}{'w'}&quot;.</p> <h3>Optional placeholders</h3>
<p>Placeholders can be specified as optional as well:</p>

<pre>    =item -size &lt;h&gt; [&lt;w&gt;]
</pre>
<p>This specification then allows either:</p>

<pre>    -size 24
</pre>
<p>or:</p>

<pre>    -size 24 80
</pre>
<p>on the command-line. If the second placeholder value is not provided, the corresponding &quot;$ARGV{'-size'}{'w'}&quot; entry is set to &quot;undef&quot;. See also &quot;Placeholder defaults&quot;.</p> <h3>Unflagged placeholders</h3>
<p>If an argument consists of a single placeholder with no &quot;flag&quot; marking it:</p>

<pre>    =item &lt;filename&gt;
</pre>
<p>then the corresponding entry in %ARG will have a key the same as the placeholder (including the surrounding angle brackets):</p>

<pre>    if ($ARGV{'&lt;filename&gt;'} eq '-') {
        $fh = \*STDIN;
    }
</pre>
<p>The same is true for any more-complicated arguments that begin with a placeholder:</p>

<pre>    =item &lt;h&gt; [x &lt;w&gt;]
</pre>
<p>The only difference in the more-complex cases is that, if the argument has any additional placeholders, the entire entry in %ARGV becomes a hash:</p>

<pre>    my $total_size
        = $ARGV{'&lt;h&gt;'}{'h'} * $ARGV{'&lt;h&gt;'}{'w'}
</pre>
<p>Note that, as in earlier multi-placeholder examples, the individual second- level placeholder keys <i>do not</i> retain their angle-brackets.</p> <h3>Repeated placeholders</h3>
<p>Any placeholder that is immediately followed by &quot;...&quot;, like so:</p>

<pre>    =item -lib &lt;file&gt;...
    =for Euclid:
        file.type: readable
</pre>
<p>will match at least once, but as many times as possible before encountering the next argument on the command-line. This allows one to specify multiple values for an argument, for example:</p>

<pre>    -lib file1.txt file2.txt
</pre>
<p>An unconstrained repeated unflagged placeholder (see &quot;Placeholder constraints&quot; and &quot;Unflagged placeholders&quot;) will consume the rest of the command-line, and so should be specified last in the POD</p>

<pre>    =item -n &lt;name&gt;
    =item &lt;offset&gt;...
    =for Euclid:
        offset.type: 0+int
</pre>
<p>and on the command-line:</p>

<pre>    -n foobar 1 5 0 23
</pre>
<p>If a placeholder is repeated, the corresponding entry in %ARGV will then be an array reference, with each individual placeholder match in a separate element. For example:</p>

<pre>    for my $lib (@{ $ARGV{'-lib'} }) {
        add_lib($lib);
    }
    warn &quot;First offset is: $ARGV{'&lt;offsets&gt;'}[0]&quot;;
    my $first_offset = shift @{ $ARGV{'&lt;offsets&gt;'} };
</pre> <h3>Placeholder constraints</h3>
<p>You can specify that the value provided for a particular placeholder must satisfy a particular set of restrictions by using a &quot;=for Euclid&quot; block. For example:</p>

<pre>    =item -size &lt;h&gt;x&lt;w&gt;
    =for Euclid:
        h.type: integer
        w.type: integer
</pre>
<p>specifies that both the &quot;&lt;h&gt;&quot; and &quot;&lt;w&gt;&quot; must be given integers. You can also specify an operator expression after the type name:</p>

<pre>    =for Euclid:
        h.type: integer &gt; 0
        w.type: number &lt;= 100
</pre>
<p>specifies that &quot;&lt;h&gt;&quot; has to be given an integer that is greater than zero, and that &quot;&lt;w&gt;&quot; has to be given a number (not necessarily an integer) that is no more than 100.</p>
<p>These type constraints have two alternative syntaxes:</p>

<pre>    PLACEHOLDER.type: TYPE BINARY_OPERATOR EXPRESSION
</pre>
<p>as shown above, and the more general:</p>

<pre>    PLACEHOLDER.type: TYPE [, EXPRESSION_INVOLVING(PLACEHOLDER)]
</pre>
<p>Using the second syntax, you could write the previous constraints as:</p>

<pre>    =for Euclid:
        h.type: integer, h &gt; 0
        w.type: number,  w &lt;= 100
</pre>
<p>In other words, the first syntax is just sugar for the most common case of the second syntax. The expression can be as complex as you wish and can refer to the placeholder as many times as necessary:</p>

<pre>    =for Euclid:
        h.type: integer, h &gt; 0 &amp;&amp; h &lt; 100
        w.type: number,  Math::is_prime(w) || w % 2 == 0
</pre>
<p>Note that the expressions are evaluated in the &quot;package main&quot; namespace, so it is important to qualify any subroutines that are not in that namespace. Furthermore, any subroutines used must be defined (or loaded from a module) <i>before</i> the &quot;use Getopt::Euclid&quot; statement.</p>
<p>You can also use constraints that involve variables. You must use the :defer mode and the variables must be globally accessible:</p>

<pre>    use Getopt::Euclid qw(:defer);
    our $MIN_VAL = 100;
    Getopt::Euclid-&gt;process_args(\@ARGV);
    __END__
    =head1 OPTIONS
    =over
    =item --magnitude &lt;magnitude&gt;
    =for Euclid
       magnitude.type: number, magnitude &gt; $MIN_VAL
    =back
</pre> <h3>Standard placeholder types</h3>
<p>Getopt::Euclid recognizes the following standard placeholder types:</p>

<pre>    Name            Placeholder value...        Synonyms
    ============    ====================        ================
    integer         ...must be an integer       int    i
    +integer        ...must be a positive       +int   +i
                    integer
                    (same as: integer &gt; 0)
    0+integer       ...must be a positive       0+int  0+i
                    integer or zero
                    (same as: integer &gt;= 0)
    number          ...must be an number        num    n
    +number         ...must be a positive       +num   +n
                    number
                    (same as: number &gt; 0)
    0+number        ...must be a positive       0+num  0+n
                    number or zero
                    (same as: number &gt;= 0)
    string          ...may be any string        str    s
                    (default type)
    readable        ...must be the name         input  in
                    of a readable file
    writeable       ...must be the name         writable output out
                    of a writeable file
                    (or of a non-existent
                    file in a writeable
                    directory)
                    
    /&lt;regex&gt;/       ...must be a string
                    matching the specified
                    pattern
</pre>
<p>Since regular expressions are supported, you can easily match many more type of strings for placeholders by using the regular expressions available in Regexp::Common. If you do that, you may want to also use custom placeholder error messages (see &quot;Placeholder type errors&quot;) since the messages would otherwise not be very informative to users.</p>

<pre>    use Regexp::Common qw /zip/;
    use Getopt::Euclid;
    ...
    =item -p &lt;postcode&gt;
    Enter your postcode here
    =for Euclid:
        postcode.type:  /$RE{zip}{France}/
        postcode.type.error: &lt;postcode&gt; must be a valid ZIP code
</pre> <h3>Placeholder type errors</h3>
<p>If a command-line argument's placeholder value does not satisify the specified type, an error message is automatically generated. However, you can provide your own message instead, using the &quot;.type.error&quot; specifier:</p>

<pre>    =for Euclid:
        h.type:        integer, h &gt; 0 &amp;&amp; h &lt; 100
        h.type.error:  &lt;h&gt; must be between 0 and 100 (not h)
        w.type:        number,  Math::is_prime(w) || w % 2 == 0
        w.type.error:  Cannot use w for &lt;w&gt; (must be an even prime number)
</pre>
<p>Whenever an explicit error message is provided, any occurrence within the message of the placeholder's unbracketed name is replaced by the placeholder's value (just as in the type test itself).</p> <h3>Placeholder defaults</h3>
<p>You can also specify a default value for any placeholders that are not given values on the command-line (either because their argument is not provided at all, or because the placeholder is optional within the argument). For example:</p>

<pre>    =item -size &lt;h&gt;[x&lt;w&gt;]
    Set the size of the simulation
    =for Euclid:
        h.default: 24
        w.default: 80
</pre>
<p>This ensures that if no &quot;&lt;w&gt;&quot; value is supplied:</p>

<pre>    -size 20
</pre>
<p>then &quot;$ARGV{'-size'}{'w'}&quot; is set to 80. Likewise, of the &quot;-size&quot; argument is omitted entirely, both &quot;$ARGV{'-size'}{'h'}&quot; and &quot;$ARGV{'-size'}{'w'}&quot; are set to their respective default values</p>
<p>However, Getopt::Euclid also supports a second type of default, optional defaults, that apply only to flagged, optional placeholders.</p>
<p>For example:</p>

<pre>    =item --debug [&lt;log_level&gt;]
    Set the log level
    =for Euclid:
        log_level.type:        int
        log_level.default:     0
        log_level.opt_default: 1
</pre>
<p>This ensures that if the option &quot;--debug&quot; is not specified, then $ARGV{'--debug'} is set to 0, the regular default. But if no &quot;&lt;log_level&gt;&quot; value is supplied:</p>

<pre>    --debug
</pre>
<p>then $ARGV{'--debug'} is set to 1, the optional default.</p>
<p>The default value can be any valid Perl compile-time expression:</p>

<pre>    =item -pi=&lt;pi value&gt;
    =for Euclid:
        pi value.default: atan2(0,-1)
</pre>
<p>You can refer to an argument default or optional default value in its POD entry as shown below:</p>

<pre>    =item -size &lt;h&gt;[x&lt;w&gt;]
    Set the size of the simulation [default: h.default x w.default]
    =for Euclid:
        h.default: 24
        w.default: 80
    =item --debug &lt;level&gt;
   
    Set the debug level. The default is level.default if you supply --debug but
    omit a &lt;level&gt; value.
    =for Euclid:
        level.opt_default: 3
</pre>
<p>Just like for &quot;Placeholder constraints&quot;, you can also use variables to define default values. You must use the :defer mode and the variables must be globally accessible:</p>

<pre>    use Getopt::Euclid qw(:defer);
    Getopt::Euclid-&gt;process_args(\@ARGV);
    __END__
    =head1 OPTIONS
    =over
    =item --home &lt;home&gt;
    Your project home. When omitted, this defaults to the location stored in
    the HOME environment variable.
    =for Euclid
       home.default: $ENV{'HOME'}
    =back
</pre> <h3>Exclusive placeholders</h3>
<p>Some arguments can be mutually exclusive. In this case, it is possible to specify that a placeholder excludes a list of other placeholders, for example:</p>

<pre>    =item -height &lt;h&gt;
    Set the desired height
    =item -width &lt;w&gt;
    Set the desired width
    =item -volume &lt;v&gt;
    Set the desired volume
    =for Euclid:
        v.excludes: h, w
        v.excludes.error: Either set the volume or the height and weight
</pre>
<p>Specifying both placeholders at the same time on the command-line will generate an error. Note that the error message can be customized, as illustrated above.</p>
<p>When using exclusive arguments that have default values, the default value of the placeholder with the .excludes statement has precedence over any other placeholders.</p> <h3>Argument cuddling</h3>
<p>Getopt::Euclid allows any &quot;flag&quot; argument to be &quot;cuddled&quot;. A flag argument consists of a single non- alphanumeric character, followed by a single alpha-numeric character:</p>

<pre>    =item -v
    =item -x
    =item +1
    =item =z
</pre>
<p>Cuddling means that two or more such arguments can be concatenated after a single common non-alphanumeric. For example:</p>

<pre>    -vx
</pre>
<p>Note, however, that only flags with the same leading non-alphanumeric can be cuddled together. Getopt::Euclid would not allow:</p>

<pre>    -vxz
</pre>
<p>This is because cuddling is recognized by progressively removing the second character of the cuddle. In other words:</p>

<pre>    -vxz
</pre>
<p>becomes:</p>

<pre>    -v -xz
</pre>
<p>which becomes:</p>

<pre>    -v -x z
</pre>
<p>which will fail, unless a &quot;z&quot; argument has also been specified.</p>
<p>On the other hand, if the argument:</p>

<pre>    =item -e &lt;cmd&gt;
</pre>
<p>had been specified, the module <i>would</i> accept:</p>

<pre>    -vxe'print time'
</pre>
<p>as a cuddled version of:</p>

<pre>    -v -x -e'print time'
</pre> <h3>Exporting option variables</h3>
<p>By default, the module only stores arguments into the global %ARGV hash. You can request that options are exported as variables into the calling package using the special ':vars' specifier:</p>

<pre>    use Getopt::Euclid qw( :vars );
</pre>
<p>That is, if your program accepts the following arguments:</p>

<pre>    -v
    --mode &lt;modename&gt;
    &lt;infile&gt;
    &lt;outfile&gt;
    --auto-fudge &lt;factor&gt;      (repeatable)
    --also &lt;a&gt;...
    --size &lt;w&gt;x&lt;h&gt;
    --multiply &lt;num1&gt;x&lt;num2&gt;   (repeatable)
</pre>
<p>Then these variables will be exported</p>

<pre>    $ARGV_v
    $ARGV_mode
    $ARGV_infile
    $ARGV_outfile
    @ARGV_auto_fudge
    @ARGV_also
    %ARGV_size          # With entries $ARGV_size{w} and $ARGV_size{h}
    @ARGV_multiply      # With entries that are hashref similar to \%ARGV_size
</pre>
<p>For options that have multiple variants, only the longest variant is exported.</p>
<p>The type of variable exported (scalar, hash, or array) is determined by the type of the corresponding value in %ARGV. Command-line flags and arguments that take single values will produce scalars, arguments that take multiple values will produce hashes, and repeatable arguments will produce arrays.</p>
<p>If you do not like the default prefix of &quot;ARGV_&quot;, you can specify your own, such as &quot;opt_&quot;, like this:</p>

<pre>    use Getopt::Euclid qw( :vars&lt;opt_&gt; );
</pre>
<p>The major advantage of using exported variables is that any misspelling of argument variables in your code will be caught at compile-time by &quot;use strict&quot;.</p> <h3>Standard arguments</h3>
<p>Getopt::Euclid automatically provides four standard arguments to any program that uses the module. The behaviours of these arguments are &quot;hard- wired&quot; and cannot be changed, not even by defining your own arguments of the same name.</p>
<p>The standard arguments are:</p>
<dl> 
<dt>--usage <b>usage()</b></dt> 
<dd>The --usage argument causes the program to print a short usage summary and exit. The &quot;Getopt::Euclid-&quot;<b>usage()</b>&gt; subroutine provides access to the string of this message.</dd> 
<dt>--help <b>help()</b></dt> 
<dd>The --help argument causes the program to take a longer usage summary (with a full list of required and optional arguments) provided in POD format by help(), convert it to plaintext, display it and exit. The message is paged using IO::Pager::Page (or IO::Page) if possible.</dd> 
<dt>--man <b>man()</b></dt> 
<dd>The --man argument causes the program to take the POD documentation for the program, provided by man(), convert it to plaintext, display it and exit. The message is paged using IO::Pager::Page (or IO::Page) if possible.</dd> 
<dt>--podfile <b>podfile()</b></dt> 
<dd>The --podfile argument is provided for authors. It causes the program to take the POD manual from man(), write it in a .pod file with the same base name as the program, display the name of the output file and exit. These actions can also be executed by calling the podfile() subroutine.This argument is not really a standard argument, but it is useful if the program's POD is to be passed to a POD converter because, among other things, any default value specified is interpolated and replaced by its value in the .pod file, contrary to in the program's .pl file. <p>If you want to automate the creation of a POD file during the build process, you can edit you Makefile.PL or Build.PL file and add these lines:</p>  <pre>   my @args = ($^X, '-Ilib', '/path/to/script', '--podfile');
   system(@args) == 0 or die &quot;System call to '@args' failed:\n$?\n&quot;;
    </pre> <p>If you use Module::Install to bundle your script, you might be interested in using Module::Install::PodFromEuclid to include the --podfile step into the installation process.</p> </dd> 
<dt>--version <b>version()</b></dt> 
<dd>The --version argument causes the program to print the version number of the program (as specified in the &quot;=head1 VERSION&quot; section of the POD) and any copyright information (as specified in the &quot;=head1 COPYRIGHT&quot; POD section) and then exit. The &quot;Getopt::Euclid-&quot;<b>version()</b>&gt; subroutine provides access to the string of this message.</dd>
</dl> <h3>Minimalist keys</h3>
<p>By default, the keys of %ARGV will match the program's interface exactly. That is, if your program accepts the following arguments:</p>

<pre>    -v
    --mode &lt;modename&gt;
    &lt;infile&gt;
    &lt;outfile&gt;
    --auto-fudge
</pre>
<p>Then the keys that appear in %ARGV will be:</p>

<pre>    '-v'
    '--mode'
    '&lt;infile&gt;'
    '&lt;outfile&gt;'
    '--auto-fudge'
</pre>
<p>In some cases, however, it may be preferable to have Getopt::Euclid set up those hash keys without &quot;decorations&quot;. That is, to have the keys of %ARGV be simply:</p>

<pre>    'v'
    'mode'
    'infile'
    'outfile'
    'auto_fudge'
</pre>
<p>You can arrange this by loading the module with the special ':minimal_keys' specifier:</p>

<pre>    use Getopt::Euclid qw( :minimal_keys );
</pre>
<p>Note that, in rare cases, using this mode may cause you to lose data (for example, if the interface specifies both a &quot;--step&quot; and a &quot;&lt;step&gt;&quot; option). The module throws an exception if this happens.</p> <h3>Deferring argument parsing</h3>
<p>In some instances, you may want to avoid the parsing of arguments to take place as soon as your program is executed and Getopt::Euclid is loaded. For example, you may need to examine @ARGV before it is processed (and emptied) by Getopt::Euclid. Or you may intend to pass your own arguments manually only using process_args().</p>
<p>To defer the parsing of arguments, use the specifier ':defer':</p>

<pre>    use Getopt::Euclid qw( :defer );
    # Do something...
    Getopt::Euclid-&gt;process_args(\@ARGV);
</pre> <h2>DIAGNOSTICS</h2> <h3>Compile-time diagnostics</h3>
<p>The following diagnostics are mainly caused by problems in the POD specification of the command-line interface:</p>
<dl> 
<dt>Getopt::Euclid was unable to access POD</dt> 
<dd>Something is horribly wrong. Getopt::Euclid was unable to read your program to extract the POD from it. Check your program's permissions, though it is a mystery how <i>perl</i> was able to run the program in the first place, if it is not readable.</dd> 
<dt>.pm file cannot define an explicit <b>import()</b> when using Getopt::Euclid</dt> 
<dd>You tried to define an import() subroutine in a module that was also using Getopt::Euclid. Since the whole point of using Getopt::Euclid in a module is to have it build an import() for you, supplying your own import() as well defeats the purpose.</dd> 
<dt>Unknown specification: %s</dt> 
<dd>You specified something in a &quot;=for Euclid&quot; section that Getopt::Euclid did not understand. This is often caused by typos, or by reversing a <i>placeholder</i>.<i>type</i> or <i>placeholder</i>.<i>default</i> specification (that is, writing <i>type</i>.<i>placeholder</i> or <i>default</i>.<i>placeholder</i> instead).</dd> 
<dt>Unknown type (%s) in specification: %s</dt> 
 
<dt>Unknown .type constraint: %s</dt> 
<dd>Both these errors mean that you specified a type constraint that Getopt::Euclid did not recognize. This may have been a typo:  <pre>    =for Euclid
        count.type: inetger
    </pre> <p>or else the module simply does not know about the type you specified:</p>  <pre>    =for Euclid
        count.type: complex
    </pre> <p>See &quot;Standard placeholder types&quot; for a list of types that Getopt::Euclid <i>does</i> recognize.</p> </dd> 
<dt>Invalid .type constraint: %s</dt> 
<dd>You specified a type constraint that is not valid Perl. For example:  <pre>    =for Euclid
        max.type: integer not equals 0
    </pre> <p>instead of:</p>  <pre>    =for Euclid
        max.type: integer != 0
    </pre> </dd> 
<dt>Invalid .default value: %s</dt> 
<dd>You specified a default value that is not valid Perl. For example:  <pre>    =for Euclid
        curse.default: *$@!&amp;
    </pre> <p>instead of:</p>  <pre>    =for Euclid
        curse.default: '*$@!&amp;'
    </pre> </dd> 
<dt>Invalid .opt_default value: %s</dt> 
<dd>Same as previous diagnostic, but for optional defaults.</dd> 
<dt>Invalid reference to field %s.default in argument description: %s</dt> 
<dd>You referred to a default value in the description of an argument, but there is no such default. It may be a typo, or you may be referring to the default value for a different argument, e.g.:  <pre>    =item -a &lt;age&gt;
    An optional age. Default: years.default
    =for Euclid
        age.default: 21
    </pre> <p>instead of:</p>  <pre>    =item -a &lt;age&gt;
    An optional age. Default: age.default
    =for Euclid
        age.default: 21
    </pre> </dd> 
<dt>Invalid reference to field %s.opt_default in argument description: %s</dt> 
<dd>Same as previous diagnostic, but for optional defaults.</dd> 
<dt>Invalid .opt_default constraint: Placeholder &lt;%s&gt; must be optional</dt> 
<dd>You specified an optional default but the placeholder that it affects is not an optional placeholder. For example:  <pre>    =item  -l[[en][gth]] &lt;l&gt;
    =for Euclid:
        l.opt_default: 123
    </pre> <p>instead of:</p>  <pre>    =item  -l[[en][gth]] [&lt;l&gt;]
    =for Euclid:
        l.opt_default: 123
    </pre> </dd> 
<dt>Invalid .opt_default constraint: Parameter %s must have a flag</dt> 
<dd>You specified an optional default but the parameter that it affects is unflagged. For example:  <pre>    =item  &lt;length&gt;
    =for Euclid:
        l.opt_default: 123
    </pre> <p>instead of:</p>  <pre>    =item  -l [&lt;length&gt;]
    =for Euclid:
        l.opt_default: 123
    </pre> </dd> 
<dt>Invalid .excludes value for variable %s: &lt;%s&gt; does not exist</dt> 
<dd>You specified to exclude a variable that was not seen in the POD. Make sure that this is not a typo.</dd> 
<dt>Invalid constraint: %s (No &lt;%s&gt; placeholder in argument: %s)</dt> 
<dd>You attempted to define a &quot;.type&quot; constraint for a placeholder that did not exist. Typically this is the result of the misspelling of a placeholder name:  <pre>    =item -foo &lt;bar&gt;
    =for Euclid:
        baz.type: integer
    </pre> <p>or a &quot;=for Euclid:&quot; that has drifted away from its argument:</p>  <pre>    =item -foo &lt;bar&gt;
    =item -verbose
    =for Euclid:
        bar.type: integer
    </pre> </dd> 
<dt>Getopt::Euclid loaded a second time</dt> 
<dd>You tried to load the module twice in the same program. Getopt::Euclid does not work that way. Load it only once.</dd> 
<dt>Unknown mode ('%s')</dt> 
<dd>The only argument that a &quot;use Getopt::Euclid&quot; command accepts is ':minimal_keys' (see &quot;Minimalist keys&quot;). You specified something else instead (or possibly forgot to put a semicolon after &quot;use Getopt::Euclid&quot;).</dd> 
<dt>Internal error: minimalist mode caused arguments '%s' and '%s' to clash</dt> 
<dd>Minimalist mode removes certain characters from the keys hat are returned in %ARGV. This can mean that two command-line options (such as &quot;--step&quot; and &quot;&lt;step&gt;&quot;) map to the same key (i.e. 'step'). This in turn means that one of the two options has overwritten the other within the %ARGV hash. The program developer should either turn off ':minimal_keys' mode within the program, or else change the name of one of the options so that the two no longer clash.</dd>
</dl> <h3>Run-time diagnostics</h3>
<p>The following diagnostics are caused by problems in parsing the command-line</p>
<dl> 
<dt>Missing required argument(s): %s</dt> 
<dd>At least one argument specified in the &quot;REQUIRED ARGUMENTS&quot; POD section was not present on the command-line.</dd> 
<dt>Invalid %s argument. %s must be %s but the supplied value (%s) is not.</dt> 
<dd>Getopt::Euclid recognized the argument you were trying to specify on the command-line, but the value you gave to one of that argument's placeholders was of the wrong type.</dd> 
<dt>Unknown argument: %s</dt> 
<dd>Getopt::Euclid did not recognize an argument you were trying to specify on the command-line. This is often caused by command-line typos or an incomplete interface specification.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Getopt::Euclid requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<ul> <li>version</li> <li>Pod::Select</li> <li>Pod::PlainText</li> <li>File::Basename</li> <li>File::Spec::Functions</li> <li>List::Util</li> <li>Text::Balanced</li> <li>IO::Pager::Page (recommended)</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>Getopt::Euclid may not work properly with POD in Perl files that have been converted into an executable with PerlApp or similar software. A possible workaround may be to move the POD to a __DATA__ section or a separate .pod file.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests via GitHub issues &lt;https://github.com/bigpresh/Getopt-Euclid/issues&gt;</p>
<p>Pull requests to fix bugs / add features welcome!</p>
<p>GitHub repo &lt;https://github.com/bigpresh/Getopt-Euclid&gt;</p>
<p>&quot;git clone git@github.com:bigpresh/Getopt-Euclid.git&quot;</p>
<p>The RT queue &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Getopt-Euclid&gt; still exists but GitHub issues are preferred due to their integration with pull requests etc.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p>
<p>Florent Angly &quot;&lt;florent.angly@gmail.com&gt;&quot;</p>
<p>David Precious (BIGPRESH) &quot;&lt;davidp@preshweb.co.uk&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
