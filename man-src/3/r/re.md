---
title: "re(3)"
name: "re"
section: "3"
letter: "r"
url: "/docs/linux/man/3-re/"
description: "re – Perl pragma to alter regular expression behaviour"
---

<p>re – Perl pragma to alter regular expression behaviour</p> <h2>SYNOPSIS</h2>
<pre><code>    use re 'taint';
    ($x) = ($^X =~ /^(.*)$/s);     # $x is tainted here
    $pat = '(?{ $foo = 1 })';
    use re 'eval';
    /foo${pat}bar/;                # won't fail (when not under -T
                                   # switch)
    {
        no re 'taint';             # the default
        ($x) = ($^X =~ /^(.*)$/s); # $x is not tainted here
        no re 'eval';              # the default
        /foo${pat}bar/;            # disallowed (with or without -T
                                   # switch)
    }
    use re 'strict';               # Raise warnings for more conditions
    use re '/ix';
    "FOO" =~ / foo /; # /ix implied
    no re '/x';
    "FOO" =~ /foo/; # just /i implied
    use re 'debug';                # output debugging info during
    /^(.*)$/s;                     # compile and run time
    use re 'debugcolor';           # same as 'debug', but with colored
                                   # output
    ...
    use re qw(Debug All);          # Same as "use re 'debug'", but you
                                   # can use "Debug" with things other
                                   # than 'All'
    use re qw(Debug More);         # 'All' plus output more details
    no re qw(Debug ALL);           # Turn on (almost) all re debugging
                                   # in this scope
    use re qw(is_regexp regexp_pattern); # import utility functions
    my ($pat,$mods)=regexp_pattern(qr/foo/i);
    if (is_regexp($obj)) {
        print "Got regexp: ",
            scalar regexp_pattern($obj); # just as perl would stringify
    }                                    # it but no hassle with blessed
                                         # re's.
(We use $^X in these examples because it's tainted by default.)</code></pre><h2>DESCRIPTION</h2> <h3>'taint' mode</h3>
<p>When &quot;use re 'taint'&quot; is in effect, and a tainted string is the target of a regexp, the regexp memories (or values returned by the m// operator in list context) are tainted. This feature is useful when regexp operations on tainted data aren't meant to extract safe substrings, but to perform other transformations.</p> <h3>'eval' mode</h3>
<p>When &quot;use re 'eval'&quot; is in effect, a regexp is allowed to contain &quot;(?{ ... })&quot; zero-width assertions and &quot;(??{ ... })&quot; postponed subexpressions that are derived from variable interpolation, rather than appearing literally within the regexp. That is normally disallowed, since it is a potential security risk. Note that this pragma is ignored when the regular expression is obtained from tainted data, i.e. evaluation is always disallowed with tainted regular expressions. See &quot;(?{ code })&quot; in perlre and &quot;(??{ code })&quot; in perlre.</p>
<p>For the purpose of this pragma, interpolation of precompiled regular expressions (i.e., the result of &quot;qr//&quot;) is <i>not</i> considered variable interpolation. Thus:</p>

<pre>    /foo${pat}bar/
</pre>
<p><i>is</i> allowed if $pat is a precompiled regular expression, even if $pat contains &quot;(?{ ... })&quot; assertions or &quot;(??{ ... })&quot; subexpressions.</p> <h3>'strict' mode</h3>
<p>Note that this is an experimental feature which may be changed or removed in a future Perl release.</p>
<p>When &quot;use re 'strict'&quot; is in effect, stricter checks are applied than otherwise when compiling regular expressions patterns. These may cause more warnings to be raised than otherwise, and more things to be fatal instead of just warnings. The purpose of this is to find and report at compile time some things, which may be legal, but have a reasonable possibility of not being the programmer's actual intent. This automatically turns on the &quot;regexp&quot; warnings category (if not already on) within its scope.</p>
<p>As an example of something that is caught under 'strict', but not otherwise, is the pattern</p>

<pre> qr/\xABC/
</pre>
<p>The &quot;\x&quot; construct without curly braces should be followed by exactly two hex digits; this one is followed by three. This currently evaluates as equivalent to</p>

<pre> qr/\x{AB}C/
</pre>
<p>that is, the character whose code point value is 0xAB, followed by the letter &quot;C&quot;. But since &quot;C&quot; is a hex digit, there is a reasonable chance that the intent was</p>

<pre> qr/\x{ABC}/
</pre>
<p>that is the single character at 0xABC. Under 'strict' it is an error to not follow &quot;\x&quot; with exactly two hex digits. When not under 'strict' a warning is generated if there is only one hex digit, and no warning is raised if there are more than two.</p>
<p>It is expected that what exactly 'strict' does will evolve over time as we gain experience with it. This means that programs that compile under it in today's Perl may not compile, or may have more or fewer warnings, in future Perls. There is no backwards compatibility promises with regards to it. Also there are already proposals for an alternate syntax for enabling it. For these reasons, using it will raise a &quot;experimental::re_strict&quot; class warning, unless that category is turned off.</p>
<p>Note that if a pattern compiled within 'strict' is recompiled, say by interpolating into another pattern, outside of 'strict', it is not checked again for strictness. This is because if it works under strict it must work under non-strict.</p> <h3>'/flags' mode</h3>
<p>When &quot;use re '/<i>flags</i>'&quot; is specified, the given <i>flags</i> are automatically added to every regular expression till the end of the lexical scope. <i>flags</i> can be any combination of 'a', 'aa', 'd', 'i', 'l', 'm', 'n', 'p', 's', 'u', 'x', and/or 'xx'.</p>
<p>&quot;no re '/<i>flags</i>'&quot; will turn off the effect of &quot;use re '/<i>flags</i>'&quot; for the given flags.</p>
<p>For example, if you want all your regular expressions to have /msxx on by default, simply put</p>

<pre>    use re '/msxx';
</pre>
<p>at the top of your code.</p>
<p>The character set &quot;/adul&quot; flags cancel each other out. So, in this example,</p>

<pre>    use re &quot;/u&quot;;
    &quot;ss&quot; =~ /\xdf/;
    use re &quot;/d&quot;;
    &quot;ss&quot; =~ /\xdf/;
</pre>
<p>the second &quot;use re&quot; does an implicit &quot;no re '/u'&quot;.</p>
<p>Similarly,</p>

<pre>    use re &quot;/xx&quot;;   # Doubled-x
    ...
    use re &quot;/x&quot;;    # Single x from here on
    ...
</pre>
<p>Turning on one of the character set flags with &quot;use re&quot; takes precedence over the &quot;locale&quot; pragma and the 'unicode_strings' &quot;feature&quot;, for regular expressions. Turning off one of these flags when it is active reverts to the behaviour specified by whatever other pragmata are in scope. For example:</p>

<pre>    use feature &quot;unicode_strings&quot;;
    no re &quot;/u&quot;; # does nothing
    use re &quot;/l&quot;;
    no re &quot;/l&quot;; # reverts to unicode_strings behaviour
</pre>
<p>Default flags are applied to wherever a pattern is compiled with the exception of the &quot;/x&quot; flag, which is not applied to patterns compiled from string arguments to &quot;split&quot;. Thus `use re &quot;/x&quot;;` does not affect the behaviour of &quot;split &quot; &quot;&quot; but <b>does</b> affect the behavior of &quot;split / /&quot;.</p> <h3>'debug' mode</h3>
<p>When &quot;use re 'debug'&quot; is in effect, perl emits debugging messages when compiling and using regular expressions. The output is the same as that obtained by running a &quot;-DDEBUGGING&quot;-enabled perl interpreter with the <b>-Dr</b> switch. It may be quite voluminous depending on the complexity of the match. Using &quot;debugcolor&quot; instead of &quot;debug&quot; enables a form of output that can be used to get a colorful display on terminals that understand termcap color sequences. Set $ENV{PERL_RE_TC} to a comma-separated list of &quot;termcap&quot; properties to use for highlighting strings on/off, pre-point part on/off. See &quot;Debugging Regular Expressions&quot; in perldebug for additional info.</p>
<p><b>NOTE</b> that the exact format of the &quot;debug&quot; mode is <b>NOT</b> considered to be an officially supported API of Perl. It is intended for debugging only and may change as the core development team deems appropriate without notice or deprecation in any release of Perl, major or minor. Any documentation of the output is purely advisory.</p>
<p>As of 5.9.5 the directive &quot;use re 'debug'&quot; and its equivalents are lexically scoped, as the other directives are. However they have both compile-time and run-time effects.</p>
<p>See &quot;Pragmatic Modules&quot; in perlmodlib.</p> <h3>'Debug' mode</h3>
<p>Similarly &quot;use re 'Debug'&quot; produces debugging output, the difference being that it allows the fine tuning of what debugging output will be emitted. Options are divided into three groups, those related to compilation, those related to execution and those related to special purposes.</p>
<p><b>NOTE</b> that the options provided under the &quot;Debug&quot; mode and the exact format of the output they create is <b>NOT</b> considered to be an officially supported API of Perl. It is intended for debugging only and may change as the core development team deems appropriate without notice or deprecation in any release of Perl, major or minor. Any documentation of the format or options available is advisory only and is subject to change without notice.</p>
<p>The options are as follows:</p>
<dl> 
<dt>Compile related options</dt> 

</dl> <dl> 
<dt>COMPILE</dt> 
<dd>Turns on all non-extra compile related debug options.</dd> 
<dt>PARSE</dt> 
<dd>Turns on debug output related to the process of parsing the pattern.</dd> 
<dt>OPTIMISE</dt> 
<dd>Enables output related to the optimisation phase of compilation.</dd> 
<dt>TRIEC</dt> 
<dd>Detailed info about trie compilation.</dd> 
<dt>DUMP</dt> 
<dd>Dump the final program out after it is compiled and optimised.</dd> 
<dt>FLAGS</dt> 
<dd>Dump the flags associated with the program</dd> 
<dt>TEST</dt> 
<dd>Print output intended for testing the internals of the compile process</dd>
</dl> 
<dl> 
<dt>Execute related options</dt> 

</dl> <dl> 
<dt>EXECUTE</dt> 
<dd>Turns on all non-extra execute related debug options.</dd> 
<dt>MATCH</dt> 
<dd>Turns on debugging of the main matching loop.</dd> 
<dt>TRIEE</dt> 
<dd>Extra debugging of how tries execute.</dd> 
<dt>INTUIT</dt> 
<dd>Enable debugging of start-point optimisations.</dd>
</dl> 
<dl> 
<dt>Extra debugging options</dt> 

</dl> <dl> 
<dt>EXTRA</dt> 
<dd>Turns on all &quot;extra&quot; debugging options.</dd> 
<dt>BUFFERS</dt> 
<dd>Enable debugging the capture group storage during match. Warning, this can potentially produce extremely large output.</dd> 
<dt>TRIEM</dt> 
<dd>Enable enhanced TRIE debugging. Enhances both TRIEE and TRIEC.</dd> 
<dt>STATE</dt> 
<dd>Enable debugging of states in the engine.</dd> 
<dt>STACK</dt> 
<dd>Enable debugging of the recursion stack in the engine. Enabling or disabling this option automatically does the same for debugging states as well. This output from this can be quite large.</dd> 
<dt>GPOS</dt> 
<dd>Enable debugging of the \G modifier.</dd> 
<dt>OPTIMISEM</dt> 
<dd>Enable enhanced optimisation debugging and start-point optimisations. Probably not useful except when debugging the regexp engine itself.</dd> 
<dt>DUMP_PRE_OPTIMIZE</dt> 
<dd>Enable the dumping of the compiled pattern before the optimization phase.</dd> 
<dt>WILDCARD</dt> 
<dd>When Perl encounters a wildcard subpattern, (see &quot;Wildcards in Property Values&quot; in perlunicode), it suspends compilation of the main pattern, compiles the subpattern, and then matches that against all legal possibilities to determine the actual code points the subpattern matches. After that it adds these to the main pattern, and continues its compilation. <p>You may very well want to see how your subpattern gets compiled, but it is likely of less use to you to see how Perl matches that against all the legal possibilities, as that is under control of Perl, not you. Therefore, the debugging information of the compilation portion is as specified by the other options, but the debugging output of the matching portion is normally suppressed.</p> <p>You can use the WILDCARD option to enable the debugging output of this subpattern matching. Careful! This can lead to voluminous outputs, and it may not make much sense to you what and why Perl is doing what it is. But it may be helpful to you to see why things aren't going the way you expect.</p> <p>Note that this option alone doesn't cause any debugging information to be output. What it does is stop the normal suppression of execution-related debugging information during the matching portion of the compilation of wildcards. You also have to specify which execution debugging information you want, such as by also including the EXECUTE option.</p> </dd>
</dl> 
<dl> 
<dt>Other useful flags</dt> 
<dd>These are useful shortcuts to save on the typing.</dd>
</dl> <dl> 
<dt>ALL</dt> 
<dd>Enable all options at once except BUFFERS, WILDCARD, and DUMP_PRE_OPTIMIZE. (To get every single option without exception, use both ALL and EXTRA, or starting in 5.30 on a &quot;-DDEBUGGING&quot;-enabled perl interpreter, use the <b>-Drv</b> command-line switches.)</dd> 
<dt>All</dt> 
<dd>Enable DUMP and all non-extra execute options. Equivalent to:  <pre>  use re 'debug';
    </pre> </dd> 
<dt>MORE</dt> 
 
<dt>More</dt> 
<dd>Enable the options enabled by &quot;All&quot;, plus STATE, TRIEC, and TRIEM.</dd>
</dl> 
<p>As of 5.9.5 the directive &quot;use re 'debug'&quot; and its equivalents are lexically scoped, as are the other directives. However they have both compile-time and run-time effects.</p> <h3>Exportable Functions</h3>
<p>As of perl 5.9.5, the &quot;re&quot; module contains a number of utility functions that may be optionally exported into the caller's namespace. They are listed below.</p>
<dl> 
<dt>is_regexp($ref)</dt> 
<dd>Returns true if the argument is a compiled regular expression as returned by &quot;qr//&quot;, false if it is not. <p>This function will not be confused by overloading or blessing. In internals terms, this extracts the regexp pointer out of the PERL_MAGIC_qr structure so it cannot be fooled.</p> </dd> 
<dt>regexp_pattern($ref)</dt> 
<dd>If the argument is a compiled regular expression as returned by &quot;qr//&quot;, then this function returns the pattern. <p>In list context it returns a two element list, the first element containing the pattern and the second containing the modifiers used when the pattern was compiled.</p>  <pre>  my ($pat, $mods) = regexp_pattern($ref);
    </pre> <p>In scalar context it returns the same as perl would when stringifying a raw &quot;qr//&quot; with the same pattern inside. If the argument is not a compiled reference then this routine returns false but defined in scalar context, and the empty list in list context. Thus the following</p>  <pre>    if (regexp_pattern($ref) eq '(?^i:foo)')
    </pre> <p>will be warning free regardless of what $ref actually is.</p> <p>Like &quot;is_regexp&quot; this function will not be confused by overloading or blessing of the object.</p> </dd> 
<dt>regname($name,$all)</dt> 
<dd>Returns the contents of a named buffer of the last successful match. If $all is true, then returns an array ref containing one entry per buffer, otherwise returns the first defined buffer.</dd> 
<dt>regnames($all)</dt> 
<dd>Returns a list of all of the named buffers defined in the last successful match. If $all is true, then it returns all names defined, if not it returns only names which were involved in the match.</dd> 
<dt><b>regnames_count()</b></dt> 
<dd>Returns the number of distinct names defined in the pattern used for the last successful match. <p><b>Note:</b> this result is always the actual number of distinct named buffers defined, it may not actually match that which is returned by regnames() and related routines when those routines have not been called with the $all parameter set.</p> </dd> 
<dt>regmust($ref)</dt> 
<dd>If the argument is a compiled regular expression as returned by &quot;qr//&quot;, then this function returns what the optimiser considers to be the longest anchored fixed string and longest floating fixed string in the pattern. <p>A <i>fixed string</i> is defined as being a substring that must appear for the pattern to match. An <i>anchored fixed string</i> is a fixed string that must appear at a particular offset from the beginning of the match. A <i>floating</i> <i>fixed string</i> is defined as a fixed string that can appear at any point in a range of positions relative to the start of the match. For example,</p>  <pre>    my $qr = qr/here .* there/x;
    my ($anchored, $floating) = regmust($qr);
    print &quot;anchored:'$anchored'\nfloating:'$floating'\n&quot;;
    </pre> <p>results in</p>  <pre>    anchored:'here'
    floating:'there'
    </pre> <p>Because the &quot;here&quot; is before the &quot;.*&quot; in the pattern, its position can be determined exactly. That's not true, however, for the &quot;there&quot;; it could appear at any point after where the anchored string appeared. Perl uses both for its optimisations, preferring the longer, or, if they are equal, the floating.</p> <p><b>NOTE:</b> This may not necessarily be the definitive longest anchored and floating string. This will be what the optimiser of the Perl that you are using thinks is the longest. If you believe that the result is wrong please report it via the perlbug utility.</p> </dd> 
<dt>optimization($ref)</dt> 
<dd>If the argument is a compiled regular expression as returned by &quot;qr//&quot;, then this function returns a hashref of the optimization information discovered at compile time, so we can write tests around it. If any other argument is given, returns &quot;undef&quot;. <p>The hash contents are expected to change from time to time as we develop new ways to optimize - no assumption of stability should be made, not even between minor versions of perl.</p> <p>For the current version, the hash will have the following contents:</p> </dd>
</dl> <dl> 
<dt>minlen</dt> 
<dd>An integer, the least number of characters in any string that can match.</dd> 
<dt>minlenret</dt> 
<dd>An integer, the least number of characters that can be in $&amp; after a match. (Consider eg &quot; /ns(?=\d)/ &quot;.)</dd> 
<dt>gofs</dt> 
<dd>An integer, the number of characters before pos() to start match at.</dd> 
<dt>noscan</dt> 
<dd>A boolean, &quot;TRUE&quot; to indicate that any anchored/floating substrings found should not be used. (CHECKME: apparently this is set for an anchored pattern with no floating substring, but never used.)</dd> 
<dt>isall</dt> 
<dd>A boolean, &quot;TRUE&quot; to indicate that the optimizer information is all that the regular expression contains, and thus one does not need to enter the regexp runtime engine at all.</dd> 
<dt>anchor SBOL</dt> 
<dd>A boolean, &quot;TRUE&quot; if the pattern is anchored to start of string.</dd> 
<dt>anchor MBOL</dt> 
<dd>A boolean, &quot;TRUE&quot; if the pattern is anchored to any start of line within the string.</dd> 
<dt>anchor GPOS</dt> 
<dd>A boolean, &quot;TRUE&quot; if the pattern is anchored to the end of the previous match.</dd> 
<dt>skip</dt> 
<dd>A boolean, &quot;TRUE&quot; if the start class can match only the first of a run.</dd> 
<dt>implicit</dt> 
<dd>A boolean, &quot;TRUE&quot; if a &quot;/.*/&quot; has been turned implicitly into a &quot;/^.*/&quot;.</dd> 
<dt>anchored/floating</dt> 
<dd>A byte string representing an anchored or floating substring respectively that any match must contain, or undef if no such substring was found, or if the substring would require utf8 to represent.</dd> 
<dt>anchored utf8/floating utf8</dt> 
<dd>A utf8 string representing an anchored or floating substring respectively that any match must contain, or undef if no such substring was found, or if the substring contains only 7-bit ASCII characters.</dd> 
<dt>anchored min offset/floating min offset</dt> 
<dd>An integer, the first offset in characters from a match location at which we should look for the corresponding substring.</dd> 
<dt>anchored max offset/floating max offset</dt> 
<dd>An integer, the last offset in characters from a match location at which we should look for the corresponding substring. <p>Ignored for anchored, so may be 0 or same as min.</p> </dd> 
<dt>anchored end shift/floating end shift</dt> 
<dd>FIXME: not sure what this is, something to do with lookbehind. regcomp.c says: <br/> When the final pattern is compiled and the data is moved from the <br/> scan_data_t structure into the regexp structure the information <br/> about lookbehind is factored in, with the information that would <br/> have been lost precalculated in the end_shift field for the <br/> associated string.</dd> 
<dt>checking</dt> 
<dd>A constant string, one of &quot;anchored&quot;, &quot;floating&quot; or &quot;none&quot; to indicate which substring (if any) should be checked for first.</dd> 
<dt>stclass</dt> 
<dd>A string representation of a character class (&quot;start class&quot;) that must be the first character of any match. <p>TODO: explain the representations.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p>&quot;Pragmatic Modules&quot; in perlmodlib.</p>
