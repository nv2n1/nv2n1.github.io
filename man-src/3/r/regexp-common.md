---
title: "Regexp::Common(3)"
name: "regexp-common"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common/"
description: "Regexp::Common – Provide commonly requested regular expressions"
---

<p>Regexp::Common – Provide commonly requested regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code> # STANDARD USAGE 
 use Regexp::Common;
 while (&lt;&gt;) {
     /$RE{num}{real}/               and print q{a number};
     /$RE{quoted}/                  and print q{a ['"`] quoted string};
    m[$RE{delimited}{-delim=&gt;'/'}]  and print q{a /.../ sequence};
     /$RE{balanced}{-parens=&gt;'()'}/ and print q{balanced parentheses};
     /$RE{profanity}/               and print q{a #*@%-ing word};
 }
 # SUBROUTINE-BASED INTERFACE
 use Regexp::Common 'RE_ALL';
 while (&lt;&gt;) {
     $_ =~ RE_num_real()              and print q{a number};
     $_ =~ RE_quoted()                and print q{a ['"`] quoted string};
     $_ =~ RE_delimited(-delim=&gt;'/')  and print q{a /.../ sequence};
     $_ =~ RE_balanced(-parens=&gt;'()'} and print q{balanced parentheses};
     $_ =~ RE_profanity()             and print q{a #*@%-ing word};
 }
 # IN-LINE MATCHING...
 if ( $RE{num}{int}-&gt;matches($text) ) {...}
 # ...AND SUBSTITUTION
 my $cropped = $RE{ws}{crop}-&gt;subs($uncropped);
 # ROLL-YOUR-OWN PATTERNS
 use Regexp::Common 'pattern';
 pattern name   =&gt; ['name', 'mine'],
         create =&gt; '(?i:J[.]?\s+A[.]?\s+Perl-Hacker)',
         ;
 my $name_matcher = $RE{name}{mine};
 pattern name    =&gt; [ 'lineof', '-char=_' ],
         create  =&gt; sub {
                        my $flags = shift;
                        my $char = quotemeta $flags-&gt;{-char};
                        return '(?:^$char+$)';
                    },
         match   =&gt; sub {
                        my ($self, $str) = @_;
                        return $str !~ /[^$self-&gt;{flags}{-char}]/;
                    },
         subs   =&gt; sub {
                        my ($self, $str, $replacement) = @_;
                        $_[1] =~ s/^$self-&gt;{flags}{-char}+$//g;
                   },
         ;
 my $asterisks = $RE{lineof}{-char=&gt;'*'};
 # DECIDING WHICH PATTERNS TO LOAD.
 use Regexp::Common qw /comment number/;  # Comment and number patterns.
 use Regexp::Common qw /no_defaults/;     # Don't load any patterns.
 use Regexp::Common qw /!delimited/;      # All, but delimited patterns.</code></pre><h2>DESCRIPTION</h2>
<p>By default, this module exports a single hash (%RE) that stores or generates commonly needed regular expressions (see &quot;List of available patterns&quot;).</p>
<p>There is an alternative, subroutine-based syntax described in &quot;Subroutine-based interface&quot;.</p> <h3>General syntax for requesting patterns</h3>
<p>To access a particular pattern, %RE is treated as a hierarchical hash of hashes (of hashes...), with each successive key being an identifier. For example, to access the pattern that matches real numbers, you specify:</p>

<pre>        $RE{num}{real}
</pre>
<p>and to access the pattern that matches integers:</p>

<pre>        $RE{num}{int}
</pre>
<p>Deeper layers of the hash are used to specify <i>flags</i>: arguments that modify the resulting pattern in some way. The keys used to access these layers are prefixed with a minus sign and may have a value; if a value is given, it's done by using a multidimensional key. For example, to access the pattern that matches base-2 real numbers with embedded commas separating groups of three digits (e.g. 10,101,110.110101101):</p>

<pre>        $RE{num}{real}{-base =&gt; 2}{-sep =&gt; ','}{-group =&gt; 3}
</pre>
<p>Through the magic of Perl, these flag layers may be specified in any order (and even interspersed through the identifier keys!) so you could get the same pattern with:</p>

<pre>        $RE{num}{real}{-sep =&gt; ','}{-group =&gt; 3}{-base =&gt; 2}
</pre>
<p>or:</p>

<pre>        $RE{num}{-base =&gt; 2}{real}{-group =&gt; 3}{-sep =&gt; ','}
</pre>
<p>or even:</p>

<pre>        $RE{-base =&gt; 2}{-group =&gt; 3}{-sep =&gt; ','}{num}{real}
</pre>
<p>etc.</p>
<p>Note, however, that the relative order of amongst the identifier keys <i>is</i> significant. That is:</p>

<pre>        $RE{list}{set}
</pre>
<p>would not be the same as:</p>

<pre>        $RE{set}{list}
</pre> <h3>Flag syntax</h3>
<p>In versions prior to 2.113, flags could also be written as &quot;{&quot;-flag=value&quot;}&quot;. This no longer works, although &quot;{&quot;-flag$;value&quot;}&quot; still does. However, &quot;{-flag =&gt; 'value'}&quot; is the preferred syntax.</p> <h3>Universal flags</h3>
<p>Normally, flags are specific to a single pattern. However, there is two flags that all patterns may specify.</p>
<dl> 
<dt>&quot;-keep&quot;</dt> 
<dd>By default, the patterns provided by %RE contain no capturing parentheses. However, if the &quot;-keep&quot; flag is specified (it requires no value) then any significant substrings that the pattern matches are captured. For example:  <pre>        if ($str =~ $RE{num}{real}{-keep}) {
                $number   = $1;
                $whole    = $3;
                $decimals = $5;
        }
    </pre> <p>Special care is needed if a &quot;kept&quot; pattern is interpolated into a larger regular expression, as the presence of other capturing parentheses is likely to change the &quot;number variables&quot; into which significant substrings are saved.</p> <p>See also &quot;Adding new regular expressions&quot;, which describes how to create new patterns with &quot;optional&quot; capturing brackets that respond to &quot;-keep&quot;.</p> </dd> 
<dt>&quot;-i&quot;</dt> 
<dd>Some patterns or subpatterns only match lowercase or uppercase letters. If one wants the do case insensitive matching, one option is to use the &quot;/i&quot; regexp modifier, or the special sequence &quot;(?i)&quot;. But if the functional interface is used, one does not have this option. The &quot;-i&quot; switch solves this problem; by using it, the pattern will do case insensitive matching.</dd>
</dl> <h3>OO interface and inline matching/substitution</h3>
<p>The patterns returned from %RE are objects, so rather than writing:</p>

<pre>        if ($str =~ /$RE{some}{pattern}/ ) {...}
</pre>
<p>you can write:</p>

<pre>        if ( $RE{some}{pattern}-&gt;matches($str) ) {...}
</pre>
<p>For matching this would seem to have no great advantage apart from readability (but see below).</p>
<p>For substitutions, it has other significant benefits. Frequently you want to perform a substitution on a string without changing the original. Most people use this:</p>

<pre>        $changed = $original;
        $changed =~ s/$RE{some}{pattern}/$replacement/;
</pre>
<p>The more adept use:</p>

<pre>        ($changed = $original) =~ s/$RE{some}{pattern}/$replacement/;
</pre>
<p>Regexp::Common allows you do write this:</p>

<pre>        $changed = $RE{some}{pattern}-&gt;subs($original=&gt;$replacement);
</pre>
<p>Apart from reducing precedence-angst, this approach has the added advantages that the substitution behaviour can be optimized from the regular expression, and the replacement string can be provided by default (see &quot;Adding new regular expressions&quot;).</p>
<p>For example, in the implementation of this substitution:</p>

<pre>        $cropped = $RE{ws}{crop}-&gt;subs($uncropped);
</pre>
<p>the default empty string is provided automatically, and the substitution is optimized to use:</p>

<pre>        $uncropped =~ s/^\s+//;
        $uncropped =~ s/\s+$//;
</pre>
<p>rather than:</p>

<pre>        $uncropped =~ s/^\s+|\s+$//g;
</pre> <h3>Subroutine-based interface</h3>
<p>The hash-based interface was chosen because it allows regexes to be effortlessly interpolated, and because it also allows them to be &quot;curried&quot;. For example:</p>

<pre>        my $num = $RE{num}{int};
        my $commad     = $num-&gt;{-sep=&gt;','}{-group=&gt;3};
        my $duodecimal = $num-&gt;{-base=&gt;12};
</pre>
<p>However, the use of tied hashes does make the access to Regexp::Common patterns slower than it might otherwise be. In contexts where impatience overrules laziness, Regexp::Common provides an additional subroutine-based interface.</p>
<p>For each (sub-)entry in the %RE hash (&quot;$RE{key1}{key2}{etc}&quot;), there is a corresponding exportable subroutine: RE_key1_key2_etc(). The name of each subroutine is the underscore-separated concatenation of the <i>non-flag</i> keys that locate the same pattern in %RE. Flags are passed to the subroutine in its argument list. Thus:</p>

<pre>        use Regexp::Common qw( RE_ws_crop RE_num_real RE_profanity );
        $str =~ RE_ws_crop() and die &quot;Surrounded by whitespace&quot;;
        $str =~ RE_num_real(-base=&gt;8, -sep=&gt;&quot; &quot;) or next;
        $offensive = RE_profanity(-keep);
        $str =~ s/$offensive/$bad{$1}++; &quot;&lt;expletive deleted&gt;&quot;/ge;
</pre>
<p>Note that, unlike the hash-based interface (which returns objects), these subroutines return ordinary &quot;qr&quot;'d regular expressions. Hence they do not curry, nor do they provide the OO match and substitution inlining described in the previous section.</p>
<p>It is also possible to export subroutines for all available patterns like so:</p>

<pre>        use Regexp::Common 'RE_ALL';
</pre>
<p>Or you can export all subroutines with a common prefix of keys like so:</p>

<pre>        use Regexp::Common 'RE_num_ALL';
</pre>
<p>which will export &quot;RE_num_int&quot; and &quot;RE_num_real&quot; (and if you have create more patterns who have first key <i>num</i>, those will be exported as well). In general, <i>RE_key1_..._keyn_ALL</i> will export all subroutines whose pattern names have first keys <i>key1</i> ... <i>keyn</i>.</p> <h3>Adding new regular expressions</h3>
<p>You can add your own regular expressions to the %RE hash at run-time, using the exportable &quot;pattern&quot; subroutine. It expects a hash-like list of key/value pairs that specify the behaviour of the pattern. The various possible argument pairs are:</p>
<dl> 
<dt>&quot;name =&gt; [ @list ]&quot;</dt> 
<dd>A required argument that specifies the name of the pattern, and any flags it may take, via a reference to a list of strings. For example:  <pre>         pattern name =&gt; [qw( line of -char )],
                 # other args here
                 ;
    </pre> <p>This specifies an entry &quot;$RE{line}{of}&quot;, which may take a &quot;-char&quot; flag.</p> <p>Flags may also be specified with a default value, which is then used whenever the flag is specified without an explicit value (but not when the flag is omitted). For example:</p>  <pre>         pattern name =&gt; [qw( line of -char=_ )],
                 # default char is '_'
                 # other args here
                 ;
    </pre> </dd> 
<dt>&quot;create =&gt; $sub_ref_or_string&quot;</dt> 
<dd>A required argument that specifies either a string that is to be returned as the pattern:  <pre>        pattern name    =&gt; [qw( line of underscores )],
                create  =&gt; q/(?:^_+$)/
                ;
    </pre> <p>or a reference to a subroutine that will be called to create the pattern:</p>  <pre>        pattern name    =&gt; [qw( line of -char=_ )],
                create  =&gt; sub {
                                my ($self, $flags) = @_;
                                my $char = quotemeta $flags-&gt;{-char};
                                return '(?:^$char+$)';
                            },
                ;
    </pre> <p>If the subroutine version is used, the subroutine will be called with three arguments: a reference to the pattern object itself, a reference to a hash containing the flags and their values, and a reference to an array containing the non-flag keys.</p> <p>Whatever the subroutine returns is stringified as the pattern.</p> <p>No matter how the pattern is created, it is immediately postprocessed to include or exclude capturing parentheses (according to the value of the &quot;-keep&quot; flag). To specify such &quot;optional&quot; capturing parentheses within the regular expression associated with &quot;create&quot;, use the notation &quot;(?k:...)&quot;. Any parentheses of this type will be converted to &quot;(...)&quot; when the &quot;-keep&quot; flag is specified, or &quot;(?:...)&quot; when it is not. It is a Regexp::Common convention that the outermost capturing parentheses always capture the entire pattern, but this is not enforced.</p> </dd> 
<dt>&quot;match =&gt; $sub_ref&quot;</dt> 
<dd>An optional argument that specifies a subroutine that is to be called when the &quot;$RE{...}-&gt;matches(...)&quot; method of this pattern is invoked. <p>The subroutine should expect two arguments: a reference to the pattern object itself, and the string to be matched against.</p> <p>It should return the same types of values as a &quot;m/.../&quot; does.</p>  <pre>     pattern name    =&gt; [qw( line of -char )],
             create  =&gt; sub {...},
             match   =&gt; sub {
                             my ($self, $str) = @_;
                             $str !~ /[^$self-&gt;{flags}{-char}]/;
                        },
             ;
    </pre> </dd> 
<dt>&quot;subs =&gt; $sub_ref&quot;</dt> 
<dd>An optional argument that specifies a subroutine that is to be called when the &quot;$RE{...}-&gt;subs(...)&quot; method of this pattern is invoked. <p>The subroutine should expect three arguments: a reference to the pattern object itself, the string to be changed, and the value to be substituted into it. The third argument may be &quot;undef&quot;, indicating the default substitution is required.</p> <p>The subroutine should return the same types of values as an &quot;s/.../.../&quot; does.</p> <p>For example:</p>  <pre>     pattern name    =&gt; [ 'lineof', '-char=_' ],
             create  =&gt; sub {...},
             subs    =&gt; sub {
                          my ($self, $str, $ignore_replacement) = @_;
                          $_[1] =~ s/^$self-&gt;{flags}{-char}+$//g;
                        },
             ;
    </pre> <p>Note that such a subroutine will almost always need to modify $_[1] directly.</p> </dd> 
<dt>&quot;version =&gt; $minimum_perl_version&quot;</dt> 
<dd>If this argument is given, it specifies the minimum version of perl required to use the new pattern. Attempts to use the pattern with earlier versions of perl will generate a fatal diagnostic.</dd>
</dl> <h3>Loading specific sets of patterns.</h3>
<p>By default, all the sets of patterns listed below are made available. However, it is possible to indicate which sets of patterns should be made available - the wanted sets should be given as arguments to &quot;use&quot;. Alternatively, it is also possible to indicate which sets of patterns should not be made available - those sets will be given as argument to the &quot;use&quot; statement, but are preceded with an exclaimation mark. The argument <i>no_defaults</i> indicates none of the default patterns should be made available. This is useful for instance if all you want is the pattern() subroutine.</p>
<p>Examples:</p>

<pre> use Regexp::Common qw /comment number/;  # Comment and number patterns.
 use Regexp::Common qw /no_defaults/;     # Don't load any patterns.
 use Regexp::Common qw /!delimited/;      # All, but delimited patterns.
</pre>
<p>It's also possible to load your own set of patterns. If you have a module &quot;Regexp::Common::my_patterns&quot; that makes patterns available, you can have it made available with</p>

<pre> use Regexp::Common qw /my_patterns/;
</pre>
<p>Note that the default patterns will still be made available - only if you use <i>no_defaults</i>, or mention one of the default sets explicitly, the non mentioned defaults aren't made available.</p> <h3>List of available patterns</h3>
<p>The patterns listed below are currently available. Each set of patterns has its own manual page describing the details. For each pattern set named <i>name</i>, the manual page <i>Regexp::Common::name</i> describes the details.</p>
<p>Currently available are:</p>
<dl> 
<dt>Regexp::Common::balanced</dt> 
<dd>Provides regexes for strings with balanced parenthesized delimiters.</dd> 
<dt>Regexp::Common::comment</dt> 
<dd>Provides regexes for comments of various languages (43 languages currently).</dd> 
<dt>Regexp::Common::delimited</dt> 
<dd>Provides regexes for delimited strings.</dd> 
<dt>Regexp::Common::lingua</dt> 
<dd>Provides regexes for palindromes.</dd> 
<dt>Regexp::Common::list</dt> 
<dd>Provides regexes for lists.</dd> 
<dt>Regexp::Common::net</dt> 
<dd>Provides regexes for IPv4, IPv6, and MAC addresses.</dd> 
<dt>Regexp::Common::number</dt> 
<dd>Provides regexes for numbers (integers and reals).</dd> 
<dt>Regexp::Common::profanity</dt> 
<dd>Provides regexes for profanity.</dd> 
<dt>Regexp::Common::whitespace</dt> 
<dd>Provides regexes for leading and trailing whitespace.</dd> 
<dt>Regexp::Common::zip</dt> 
<dd>Provides regexes for zip codes.</dd>
</dl> <h3>Forthcoming patterns and features</h3>
<p>Future releases of the module will also provide patterns for the following:</p>

<pre>        * email addresses 
        * HTML/XML tags
        * more numerical matchers,
        * mail headers (including multiline ones),
        * more URLS
        * telephone numbers of various countries
        * currency (universal 3 letter format, Latin-1, currency names)
        * dates
        * binary formats (e.g. UUencoded, MIMEd)
</pre>
<p>If you have other patterns or pattern generators that you think would be generally useful, please send them to the maintainer -- preferably as source code using the &quot;pattern&quot; subroutine. Submissions that include a set of tests will be especially welcome.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't export unknown subroutine %s&quot;</dt> 
<dd>The subroutine-based interface didn't recognize the requested subroutine. Often caused by a spelling mistake or an incompletely specified name.</dd> 
<dt>&quot;Can't create unknown regex: $RE{...}&quot;</dt> 
<dd>Regexp::Common doesn't have a generator for the requested pattern. Often indicates a misspelt or missing parameter.</dd> 
<dt> &quot;Perl %f does not support the pattern $RE{...}. You need Perl %f or later&quot;</dt> 
<dd>The requested pattern requires advanced regex features (e.g. recursion) that not available in your version of Perl. Time to upgrade.</dd> 
<dt>&quot;pattern() requires argument: name =&gt; [ @list ]&quot;</dt> 
<dd>Every user-defined pattern specification must have a name.</dd> 
<dt>&quot;pattern() requires argument: create =&gt; $sub_ref_or_string&quot;</dt> 
<dd>Every user-defined pattern specification must provide a pattern creation mechanism: either a pattern string or a reference to a subroutine that returns the pattern string.</dd> 
<dt>&quot;Base must be between 1 and 36&quot;</dt> 
<dd>The &quot;$RE{num}{real}{-base=&gt;'<i>N</i>'}&quot; pattern uses the characters [0-9A-Z] to represent the digits of various bases. Hence it only produces regular expressions for bases up to hexatricensimal.</dd> 
<dt>&quot;Must specify delimiter in $RE{delimited}&quot;</dt> 
<dd>The pattern has no default delimiter. You need to write: &quot;$RE{delimited}{-delim=&gt;<i>X</i>'}&quot; for some character <i>X</i></dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Deepest thanks to the many people who have encouraged and contributed to this project, especially: Elijah, Jarkko, Tom, Nat, Ed, and Vivek.</p>
<p>Further thanks go to: Alexandr Ciornii, Blair Zajac, Bob Stockdale, Charles Thomas, Chris Vertonghen, the CPAN Testers, David Hand, Fany, Geoffrey Leach, Hermann-Marcus Behrens, Jerome Quelin, Jim Cromie, Lars Wilke, Linda Julien, Mike Arms, Mike Castle, Mikko, Murat Uenalan, Rafaël Garcia-Suarez, Ron Savage, Sam Vilain, Slaven Rezic, Smylers, Tim Maher, and all the others I've forgotten.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p>
<p>There are some POD issues when installing this module using a pre-5.6.0 perl; some manual pages may not install, or may not install correctly using a perl that is that old. You might consider upgrading your perl.</p> <h2>NOT A BUG</h2>
<dl> 
<dt>•</dt> 
<dd>The various patterns are not anchored. That is, a pattern like &quot;$RE {num} {int}&quot; will match against &quot;abc4def&quot;, because a substring of the subject matches. This is by design, and not a bug. If you want the pattern to be anchored, use something like:  <pre> my $integer = $RE {num} {int};
 $subj =~ /^$integer$/ and print &quot;Matches!\n&quot;;
    </pre> </dd>
</dl> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
