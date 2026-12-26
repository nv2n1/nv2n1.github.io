---

title: "perldeprecation(1)"
name: "perldeprecation"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perldeprecation/"
description: "perldeprecation – list Perl deprecations"
---

<p>perldeprecation – list Perl deprecations</p> <h2>DESCRIPTION</h2>
<p>The purpose of this document is to document what has been deprecated in Perl, and by which version the deprecated feature will disappear, or, for already removed features, when it was removed.</p>
<p>This document will try to discuss what alternatives for the deprecated features are available.</p>
<p>The deprecated features will be grouped by the version of Perl in which they will be removed.</p> <h3>Unscheduled Deprecations</h3>
<p><i>Unicode Delimiter Will be Paired</i></p>
<p>Some Unicode delimiters used to be allowed as single characters, but in the future will be part of a balanced pair. This deprecation category is used to mark the ones that will change from being unpaired to paired.</p>
<p>Category: &quot;deprecated::delimiter_will_be_paired&quot;</p>
<p><i>Dot In Inc</i></p>
<p>The current working directory &quot;.&quot; used to be automatically included in @INC, but in Perl 5.26 this was removed for security reasons. Ever since then we have produced a warning when a user uses &quot;do EXPR&quot; and &quot;EXPR&quot; does not include a path, and the file was not found in any directory in @INC but <i>was</i> located in &quot;.&quot;. The file will not be loaded but a deprecated warning will be generated.</p>
<p>Category: &quot;deprecated::dot_in_inc&quot;</p>
<p><i>Unicode Property Name</i></p>
<p>Various types of Unicode property name will generate deprecated warnings when used in a regex pattern. For instance surrogate characters will result in deprecation warnings.</p>
<p>Category: &quot;deprecated::unicode_property_name&quot;</p> <h3>Perl 5.44</h3>
<p><i>Calling a missing </i><i>import()</i><i> or </i><i>unimport()</i><i> method with an argument</i></p>
<p>Historically calling import() or unimport() on any class which did not define such a method would be silently ignored. Effectively Perl behaved as though there was an empty method defined in the &quot;UNIVERSAL&quot; package (even when there was no such method actually defined). As of Perl version 5.39.2 calling such a method <i>with</i> an argument will trigger a warning, and in Perl version 5.44 this warning will be upgraded to an error. (Calling such a method with no arguments at all will always be safe.)</p>
<p>Category: &quot;deprecated::missing_import_called_with_args&quot;</p>
<p><i>Changing </i><i>&quot;use VERSION&quot;</i><i> while another </i><i>&quot;use VERSION&quot;</i><i> is in scope</i></p>
<p>A &quot;use VERSION&quot; declaration has many implicit effects on the surrounding scope, such as strict and feature flags, or importing builtin functions. Once you have a &quot;use VERSION&quot; statement in scope, another &quot;use VERSION&quot; statement with a different version is now deprecated since Perl 5.39.8, due to the increasing complexity of swapping from one prevailing version to another.</p>
<p>Category: &quot;deprecated::subsequent_use_version&quot;</p> <h3>Perl 5.42</h3>
<p><i>Goto Block Construct</i></p>
<p>&quot;goto LABEL;&quot; will produce a deprecated warning when jumping into the body of a loop or other block construct from outside. For instance</p>

<pre>    while (should_loop($x)) {
        LABEL:
            do_stuff();
    }
    goto LABEL;
</pre>
<p>will produce a warning that this behavior is deprecated. In general you should just avoid doing this; the people that maintain your code will be grateful for your restraint.</p>
<p>Category: &quot;deprecated::goto_construct&quot;</p> <h3>Perl 5.40</h3>
<p><i>Downgrading a </i><i>&quot;use VERSION&quot;</i><i> to below v5.11</i></p>
<p>Once Perl has seen a &quot;use VERSION&quot; declaration that requests a version &quot;v5.11&quot; or above, a subsequent second declaration that requests an earlier version will print a deprecation warning. For example,</p>

<pre>    use v5.14;
    say &quot;We can use v5.14's features here&quot;;
    use v5.10;        # This prints a warning
</pre>
<p>This was deprecated in Perl 5.36 and is now fatal.</p>
<p>This is because of an intended related change to the interaction between &quot;use VERSION&quot; and &quot;use strict&quot;. If you specify a version &gt;= 5.11, strict is enabled implicitly. If you request a version &lt; 5.11, strict will become disabled <i>even if you had previously written</i> &quot;use strict&quot;. This was not the previous behaviour of &quot;use VERSION&quot;, which at present will track explicitly-enabled strictness flags independently.</p>
<p>Category: &quot;deprecated::version_downgrade&quot;</p> <h3>Perl 5.38</h3>
<p><i>Pod::Html utility functions</i></p>
<p>The definition and documentation of three utility functions previously importable from Pod::Html were moved to new package Pod::Html::Util in Perl 5.36. While they remained importable from Pod::Html in Perl 5.36, as of Perl 5.38 they are only importable, on request, from Pod::Html::Util.</p> <h3>Perl 5.34</h3>
<p>There were no deprecations or fatalizations in Perl 5.34.</p> <h3>Perl 5.32</h3>
<p><i>Constants from lexical variables potentially modified elsewhere</i></p>
<p>You wrote something like</p>

<pre>    my $var;
    $sub = sub () { $var };
</pre>
<p>but $var is referenced elsewhere and could be modified after the &quot;sub&quot; expression is evaluated. Either it is explicitly modified elsewhere (&quot;$var = 3&quot;) or it is passed to a subroutine or to an operator like &quot;printf&quot; or &quot;map&quot;, which may or may not modify the variable.</p>
<p>Traditionally, Perl has captured the value of the variable at that point and turned the subroutine into a constant eligible for inlining. In those cases where the variable can be modified elsewhere, this breaks the behavior of closures, in which the subroutine captures the variable itself, rather than its value, so future changes to the variable are reflected in the subroutine's return value.</p>
<p>If you intended for the subroutine to be eligible for inlining, then make sure the variable is not referenced elsewhere, possibly by copying it:</p>

<pre>    my $var2 = $var;
    $sub = sub () { $var2 };
</pre>
<p>If you do want this subroutine to be a closure that reflects future changes to the variable that it closes over, add an explicit &quot;return&quot;:</p>

<pre>    my $var;
    $sub = sub () { return $var };
</pre>
<p>This usage was deprecated and as of Perl 5.32 is no longer allowed.</p>
<p><i>Use of strings with code points over 0xFF as arguments to </i><i>&quot;vec&quot;</i></p>
<p>&quot;vec&quot; views its string argument as a sequence of bits. A string containing a code point over 0xFF is nonsensical. This usage is deprecated in Perl 5.28, and was removed in Perl 5.32.</p>
<p><i>Use of code points over 0xFF in string bitwise operators</i></p>
<p>The string bitwise operators, &quot;&amp;&quot;, &quot;|&quot;, &quot;^&quot;, and &quot;~&quot;, treat their operands as strings of bytes. As such, values above 0xFF are nonsensical. Some instances of these have been deprecated since Perl 5.24, and were made fatal in 5.28, but it turns out that in cases where the wide characters did not affect the end result, no deprecation notice was raised, and so remain legal. Now, all occurrences either are fatal or raise a deprecation warning, so that the remaining legal occurrences became fatal in 5.32.</p>
<p>An example of this is</p>

<pre> &quot;&quot; &amp; &quot;\x{100}&quot;
</pre>
<p>The wide character is not used in the &quot;&amp;&quot; operation because the left operand is shorter. This now throws an exception.</p>
<p><b><i>hostname()</i></b><i> doesn't accept any arguments</i></p>
<p>The function hostname() in the Sys::Hostname module has always been documented to be called with no arguments. Historically it has not enforced this, and has actually accepted and ignored any arguments. As a result, some users have got the mistaken impression that an argument does something useful. To avoid these bugs, the function is being made strict. Passing arguments was deprecated in Perl 5.28 and became fatal in Perl 5.32.</p>
<p><i>Unescaped left braces in regular expressions</i></p>
<p>The simple rule to remember, if you want to match a literal &quot;{&quot; character (U+007B &quot;LEFT CURLY BRACKET&quot;) in a regular expression pattern, is to escape each literal instance of it in some way. Generally easiest is to precede it with a backslash, like &quot;\{&quot; or enclose it in square brackets (&quot;[{]&quot;). If the pattern delimiters are also braces, any matching right brace (&quot;}&quot;) should also be escaped to avoid confusing the parser, for example,</p>

<pre> qr{abc\{def\}ghi}
</pre>
<p>Forcing literal &quot;{&quot; characters to be escaped will enable the Perl language to be extended in various ways in future releases. To avoid needlessly breaking existing code, the restriction is not enforced in contexts where there are unlikely to ever be extensions that could conflict with the use of &quot;{&quot; as a literal. A non-deprecation warning that the left brace is being taken literally is raised in contexts where there could be confusion about it.</p>
<p>Literal uses of &quot;{&quot; were deprecated in Perl 5.20, and some uses of it started to give deprecation warnings since. These cases were made fatal in Perl 5.26. Due to an oversight, not all cases of a use of a literal &quot;{&quot; got a deprecation warning. Some cases started warning in Perl 5.26, and were made fatal in Perl 5.30. Other cases started in Perl 5.28, and were made fatal in 5.32.</p>
<p><i>In XS code, use of various macros dealing with UTF-8</i></p>
<p>The macros below now require an extra parameter compared to versions prior to Perl 5.32. The final parameter in each one is a pointer into the string supplied by the first parameter beyond which the input will not be read. This prevents potential reading beyond the end of the buffer. &quot;isALPHANUMERIC_utf8&quot;, &quot;isASCII_utf8&quot;, &quot;isBLANK_utf8&quot;, &quot;isCNTRL_utf8&quot;, &quot;isDIGIT_utf8&quot;, &quot;isIDFIRST_utf8&quot;, &quot;isPSXSPC_utf8&quot;, &quot;isSPACE_utf8&quot;, &quot;isVERTWS_utf8&quot;, &quot;isWORDCHAR_utf8&quot;, &quot;isXDIGIT_utf8&quot;, &quot;isALPHANUMERIC_LC_utf8&quot;, &quot;isALPHA_LC_utf8&quot;, &quot;isASCII_LC_utf8&quot;, &quot;isBLANK_LC_utf8&quot;, &quot;isCNTRL_LC_utf8&quot;, &quot;isDIGIT_LC_utf8&quot;, &quot;isGRAPH_LC_utf8&quot;, &quot;isIDCONT_LC_utf8&quot;, &quot;isIDFIRST_LC_utf8&quot;, &quot;isLOWER_LC_utf8&quot;, &quot;isPRINT_LC_utf8&quot;, &quot;isPSXSPC_LC_utf8&quot;, &quot;isPUNCT_LC_utf8&quot;, &quot;isSPACE_LC_utf8&quot;, &quot;isUPPER_LC_utf8&quot;, &quot;isWORDCHAR_LC_utf8&quot;, &quot;isXDIGIT_LC_utf8&quot;, &quot;toFOLD_utf8&quot;, &quot;toLOWER_utf8&quot;, &quot;toTITLE_utf8&quot;, and &quot;toUPPER_utf8&quot;.</p>
<p>Since Perl 5.26, this functionality with the extra parameter has been available by using a corresponding macro to each one of these, and whose name is formed by appending &quot;_safe&quot; to the base name. There is no change to the functionality of those. For example, &quot;isDIGIT_utf8_safe&quot; corresponds to &quot;isDIGIT_utf8&quot;, and both now behave identically. All are documented in &quot;Character case changing&quot; in perlapi and &quot;Character classification&quot; in perlapi.</p>
<p>This change was originally scheduled for 5.30, but was delayed until 5.32.</p>
<p><i>File::Glob::glob()</i><i> was removed</i></p>
<p>&quot;File::Glob&quot; had a function called &quot;glob&quot;, which just called &quot;bsd_glob&quot;.</p>
<p>File::Glob::glob() was deprecated in Perl 5.8. A deprecation message was issued from Perl 5.26 onwards, the function became fatal in Perl 5.30, and was removed entirely in Perl 5.32.</p>
<p>Code using File::Glob::glob() should call File::Glob::bsd_glob() instead.</p> <h3>Perl 5.30</h3>
<p><i>$*</i><i> is no longer supported</i></p>
<p>Before Perl 5.10, setting $* to a true value globally enabled multi-line matching within a string. This relic from the past lost its special meaning in 5.10. Use of this variable became a fatal error in Perl 5.30, freeing the variable up for a future special meaning.</p>
<p>To enable multiline matching one should use the &quot;/m&quot; regexp modifier (possibly in combination with &quot;/s&quot;). This can be set on a per match basis, or can be enabled per lexical scope (including a whole file) with &quot;use re '/m'&quot;.</p>
<p><i>$#</i><i> is no longer supported</i></p>
<p>This variable used to have a special meaning -- it could be used to control how numbers were formatted when printed. This seldom used functionality was removed in Perl 5.10. In order to free up the variable for a future special meaning, its use became a fatal error in Perl 5.30.</p>
<p>To specify how numbers are formatted when printed, one is advised to use &quot;printf&quot; or &quot;sprintf&quot; instead.</p>
<p><i>Assigning non-zero to </i><i>$[</i><i> is fatal</i></p>
<p>This variable (and the corresponding &quot;array_base&quot; feature and arybase module) allowed changing the base for array and string indexing operations.</p>
<p>Setting this to a non-zero value has been deprecated since Perl 5.12 and throws a fatal error as of Perl 5.30.</p>
<p><i>Unqualified </i><i>dump()</i></p>
<p>Use of dump() instead of CORE::dump() was deprecated in Perl 5.8, and an unqualified dump() is no longer available as of Perl 5.30.</p>
<p>See &quot;dump&quot; in perlfunc.</p>
<p><i>Using </i><b><i>my()</i></b><i> in false conditional</i></p>
<p>There has been a long-standing bug in Perl that causes a lexical variable not to be cleared at scope exit when its declaration includes a false conditional. Some people have exploited this bug to achieve a kind of static variable. To allow us to fix this bug, people should not be relying on this behavior.</p>
<p>Instead, it's recommended one uses &quot;state&quot; variables to achieve the same effect:</p>

<pre>    use 5.10.0;
    sub count {state $counter; return ++ $counter}
    say count ();    # Prints 1
    say count ();    # Prints 2
</pre>
<p>&quot;state&quot; variables were introduced in Perl 5.10.</p>
<p>Alternatively, you can achieve a similar static effect by declaring the variable in a separate block outside the function, e.g.,</p>

<pre>    sub f { my $x if 0; return $x++ }
</pre>
<p>becomes</p>

<pre>    { my $x; sub f { return $x++ } }
</pre>
<p>The use of my() in a false conditional has been deprecated in Perl 5.10, and became a fatal error in Perl 5.30.</p>
<p><i>Reading/writing bytes from/to :utf8 handles</i></p>
<p>The <b>sysread()</b>, <b>recv()</b>, <b>syswrite()</b> and <b>send()</b> operators are deprecated on handles that have the &quot;:utf8&quot; layer, either explicitly, or implicitly, eg., with the :encoding(UTF-16LE) layer.</p>
<p>Both <b>sysread()</b> and <b>recv()</b> currently use only the &quot;:utf8&quot; flag for the stream, ignoring the actual layers. Since <b>sysread()</b> and <b>recv()</b> do no UTF-8 validation they can end up creating invalidly encoded scalars.</p>
<p>Similarly, <b>syswrite()</b> and <b>send()</b> use only the &quot;:utf8&quot; flag, otherwise ignoring any layers. If the flag is set, both write the value UTF-8 encoded, even if the layer is some different encoding, such as the UTF-16LE example above.</p>
<p>Ideally, all of these operators would completely ignore the &quot;:utf8&quot; state, working only with bytes, but this would result in silently breaking existing code. To avoid this a future version of perl will throw an exception when any of <b>sysread()</b>, <b>recv()</b>, <b>syswrite()</b> or <b>send()</b> are called on handles with the &quot;:utf8&quot; layer.</p>
<p>As of Perl 5.30, it is no longer possible to use <b>sysread()</b>, <b>recv()</b>, <b>syswrite()</b> or <b>send()</b> to read or send bytes from/to &quot;:utf8&quot; handles.</p>
<p><i>Use of unassigned code point or non-standalone grapheme for a delimiter</i></p>
<p>A grapheme is what appears to a native speaker of a language to be a character. In Unicode (and hence Perl) a grapheme may actually be several adjacent characters that together form a complete grapheme. For example, there can be a base character, like &quot;R&quot; and an accent, like a circumflex &quot;^&quot;, that appear to be a single character when displayed, with the circumflex hovering over the &quot;R&quot;.</p>
<p>As of Perl 5.30, use of delimiters which are non-standalone graphemes is fatal, in order to move the language to be able to accept multi-character graphemes as delimiters.</p>
<p>Also, as of Perl 5.30, delimiters which are unassigned code points but that may someday become assigned are prohibited. Otherwise, code that works today would fail to compile if the currently unassigned delimiter ends up being something that isn't a stand-alone grapheme. Because Unicode is never going to assign non-character code points, nor code points that are above the legal Unicode maximum, those can be delimiters.</p> <h3>Perl 5.28</h3>
<p><i>Attributes </i><i>&quot;:locked&quot;</i><i> and </i><i>&quot;:unique&quot;</i></p>
<p>The attributes &quot;:locked&quot; (on code references) and &quot;:unique&quot; (on array, hash and scalar references) have had no effect since Perl 5.005 and Perl 5.8.8 respectively. Their use has been deprecated since.</p>
<p>As of Perl 5.28, these attributes are syntax errors. Since the attributes do not do anything, removing them from your code fixes the syntax error; and removing them will not influence the behaviour of your code.</p>
<p><i>Bare here-document terminators</i></p>
<p>Perl has allowed you to use a bare here-document terminator &quot;&lt;&lt;&quot; to have the here-document end at the first empty line. This practise was deprecated in Perl 5.000; as of Perl 5.28, using a bare here-document terminator throws a fatal error.</p>
<p>You are encouraged to use the explicitly quoted form if you wish to use an empty line as the terminator of the here-document:</p>

<pre>  print &lt;&lt;&quot;&quot;;
    Print this line.
  # Previous blank line ends the here-document.
</pre>
<p><i>Setting $/ to a reference to a non-positive integer</i></p>
<p>You assigned a reference to a scalar to $/ where the referenced item is not a positive integer. In older perls this <b>appeared</b> to work the same as setting it to &quot;undef&quot; but was in fact internally different, less efficient and with very bad luck could have resulted in your file being split by a stringified form of the reference.</p>
<p>In Perl 5.20.0 this was changed so that it would be <b>exactly</b> the same as setting $/ to &quot;undef&quot;, with the exception that this warning would be thrown.</p>
<p>As of Perl 5.28, setting $/ to a reference to a non-positive integer throws a fatal error.</p>
<p>You are recommended to change your code to set $/ to &quot;undef&quot; explicitly if you wish to slurp the file.</p>
<p><i>Limit on the value of Unicode code points</i></p>
<p>Unicode only allows code points up to 0x10FFFF, but Perl allows much larger ones. Up till Perl 5.28, it was allowed to use code points exceeding the maximum value of an integer (&quot;IV_MAX&quot;). However, that did break the perl interpreter in some constructs, including causing it to hang in a few cases. The known problem areas were in &quot;tr///&quot;, regular expression pattern matching using quantifiers, as quote delimiters in &quot;q<i>X</i>...<i>X</i>&quot; (where <i>X</i> is the chr() of a large code point), and as the upper limits in loops.</p>
<p>The use of out-of-range code points was deprecated in Perl 5.24; as of Perl 5.28 using a code point exceeding &quot;IV_MAX&quot; throws a fatal error.</p>
<p>If your code is to run on various platforms, keep in mind that the upper limit depends on the platform. It is much larger on 64-bit word sizes than 32-bit ones. For 32-bit integers, &quot;IV_MAX&quot; equals 0x7FFFFFFF; for 64-bit integers, &quot;IV_MAX&quot; equals 0x7FFFFFFFFFFFFFFF.</p>
<p><i>Use of comma-less variable list in formats</i></p>
<p>It was allowed to use a list of variables in a format, without separating them with commas. This usage has been deprecated for a long time, and as of Perl 5.28, this throws a fatal error.</p>
<p><i>Use of </i><i>&quot;\N{}&quot;</i></p>
<p>Use of &quot;\N{}&quot; with nothing between the braces was deprecated in Perl 5.24, and throws a fatal error as of Perl 5.28.</p>
<p>Since such a construct is equivalent to using an empty string, you are recommended to remove such &quot;\N{}&quot; constructs.</p>
<p><i>Using the same symbol to open a filehandle and a dirhandle</i></p>
<p>It used to be legal to use open() to associate both a filehandle and a dirhandle to the same symbol (glob or scalar). This idiom is likely to be confusing, and it was deprecated in Perl 5.10.</p>
<p>Using the same symbol to open() a filehandle and a dirhandle throws a fatal error as of Perl 5.28.</p>
<p>You should be using two different symbols instead.</p>
<p><i>${^ENCODING} is no longer supported</i></p>
<p>The special variable &quot;${^ENCODING}&quot; was used to implement the &quot;encoding&quot; pragma. Setting this variable to anything other than &quot;undef&quot; was deprecated in Perl 5.22. Full deprecation of the variable happened in Perl 5.25.3.</p>
<p>Setting this variable to anything other than an undefined value throws a fatal error as of Perl 5.28.</p>
<p><i>&quot;B::OP::terse&quot;</i><i></i></p>
<p>This method, which just calls &quot;B::Concise::b_terse&quot;, has been deprecated, and disappeared in Perl 5.28. Please use B::Concise instead.</p>
<p><i>Use of inherited AUTOLOAD for non-method </i><i>%s::</i><i>%s() is no longer allowed</i></p>
<p>As an (ahem) accidental feature, &quot;AUTOLOAD&quot; subroutines were looked up as methods (using the @ISA hierarchy) even when the subroutines to be autoloaded were called as plain functions (e.g. Foo::bar()), not as methods (e.g. &quot;Foo-&gt;bar()&quot; or &quot;$obj-&gt;bar()&quot;).</p>
<p>This bug was deprecated in Perl 5.004 and has been rectified in Perl 5.28 by using method lookup only for methods' &quot;AUTOLOAD&quot;s.</p>
<p>The simple rule is: Inheritance will not work when autoloading non-methods. The simple fix for old code is: In any module that used to depend on inheriting &quot;AUTOLOAD&quot; for non-methods from a base class named &quot;BaseClass&quot;, execute &quot;*AUTOLOAD = \&amp;BaseClass::AUTOLOAD&quot; during startup.</p>
<p>In code that currently says &quot;use AutoLoader; @ISA = qw(AutoLoader);&quot; you should remove AutoLoader from @ISA and change &quot;use AutoLoader;&quot; to &quot;use AutoLoader 'AUTOLOAD';&quot;.</p>
<p><i>In XS code, use of </i><i>to_utf8_case()</i></p>
<p>This function has been removed as of Perl 5.28; instead convert to call the appropriate one of: &quot;toFOLD_utf8_safe&quot;. &quot;toLOWER_utf8_safe&quot;, &quot;toTITLE_utf8_safe&quot;, or &quot;toUPPER_utf8_safe&quot;.</p> <h3>Perl 5.26</h3>
<p><i>&quot;--libpods&quot;</i><i> in </i><i>&quot;Pod::Html&quot;</i><i></i></p>
<p>Since Perl 5.18, the option &quot;--libpods&quot; has been deprecated, and using this option did not do anything other than producing a warning.</p>
<p>The &quot;--libpods&quot; option is no longer recognized as of Perl 5.26.</p>
<p><i>The utilities </i><i>&quot;c2ph&quot;</i><i> and </i><i>&quot;pstruct&quot;</i></p>
<p>These old, perl3-era utilities have been deprecated in favour of &quot;h2xs&quot; for a long time. As of Perl 5.26, they have been removed.</p>
<p><i>Trapping </i><i>$SIG{__DIE__}</i><i> other than during program exit</i></p>
<p>The $SIG{__DIE__} hook is called even inside an eval(). It was never intended to happen this way, but an implementation glitch made this possible. This used to be deprecated, as it allowed strange action at a distance like rewriting a pending exception in $@. Plans to rectify this have been scrapped, as users found that rewriting a pending exception is actually a useful feature, and not a bug.</p>
<p>Perl never issued a deprecation warning for this; the deprecation was by documentation policy only. But this deprecation has been lifted as of Perl 5.26.</p>
<p><i>Malformed UTF-8 string in &quot;%s&quot;</i></p>
<p>This message indicates a bug either in the Perl core or in XS code. Such code was trying to find out if a character, allegedly stored internally encoded as UTF-8, was of a given type, such as being punctuation or a digit. But the character was not encoded in legal UTF-8. The %s is replaced by a string that can be used by knowledgeable people to determine what the type being checked against was.</p>
<p>Passing malformed strings was deprecated in Perl 5.18, and became fatal in Perl 5.26.</p> <h3>Perl 5.24</h3>
<p><i>Use of </i><i>*glob{FILEHANDLE}</i></p>
<p>The use of *glob{FILEHANDLE} was deprecated in Perl 5.8. The intention was to use *glob{IO} instead, for which *glob{FILEHANDLE} is an alias.</p>
<p>However, this feature was undeprecated in Perl 5.24.</p>
<p><i>Calling POSIX::%s() is deprecated</i></p>
<p>The following functions in the &quot;POSIX&quot; module are no longer available: &quot;isalnum&quot;, &quot;isalpha&quot;, &quot;iscntrl&quot;, &quot;isdigit&quot;, &quot;isgraph&quot;, &quot;islower&quot;, &quot;isprint&quot;, &quot;ispunct&quot;, &quot;isspace&quot;, &quot;isupper&quot;, and &quot;isxdigit&quot;. The functions are buggy and don't work on UTF-8 encoded strings. See their entries in POSIX for more information.</p>
<p>The functions were deprecated in Perl 5.20, and removed in Perl 5.24.</p> <h3>Perl 5.16</h3>
<p><i>Use of </i><i>%s</i><i> on a handle without * is deprecated</i></p>
<p>It used to be possible to use &quot;tie&quot;, &quot;tied&quot; or &quot;untie&quot; on a scalar while the scalar holds a typeglob. This caused its filehandle to be tied. It left no way to tie the scalar itself when it held a typeglob, and no way to untie a scalar that had had a typeglob assigned to it.</p>
<p>This was deprecated in Perl 5.14, and the bug was fixed in Perl 5.16.</p>
<p>So now &quot;tie $scalar&quot; will always tie the scalar, not the handle it holds. To tie the handle, use &quot;tie *$scalar&quot; (with an explicit asterisk). The same applies to &quot;tied *$scalar&quot; and &quot;untie *$scalar&quot;.</p> <h2>SEE ALSO</h2>
<p>warnings, diagnostics.</p>
