---

title: "perl5100delta(1)"
name: "perl5100delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5100delta/"
description: "perl5100delta – what is new for perl 5.10.0"
---

<p>perl5100delta – what is new for perl 5.10.0</p> <h2>DESCRIPTION</h2>
<p>This document describes the differences between the 5.8.8 release and the 5.10.0 release.</p>
<p>Many of the bug fixes in 5.10.0 were already seen in the 5.8.X maintenance releases; they are not duplicated here and are documented in the set of man pages named perl58[1-8]?delta.</p> <h2>Core Enhancements</h2> <h3>The &quot;feature&quot; pragma</h3>
<p>The &quot;feature&quot; pragma is used to enable new syntax that would break Perl's backwards-compatibility with older releases of the language. It's a lexical pragma, like &quot;strict&quot; or &quot;warnings&quot;.</p>
<p>Currently the following new features are available: &quot;switch&quot; (adds a switch statement), &quot;say&quot; (adds a &quot;say&quot; built-in function), and &quot;state&quot; (adds a &quot;state&quot; keyword for declaring &quot;static&quot; variables). Those features are described in their own sections of this document.</p>
<p>The &quot;feature&quot; pragma is also implicitly loaded when you require a minimal perl version (with the &quot;use VERSION&quot; construct) greater than, or equal to, 5.9.5. See feature for details.</p> <h3>New <b>-E</b> command-line switch</h3>
<p><b>-E</b> is equivalent to <b>-e</b>, but it implicitly enables all optional features (like &quot;use feature &quot;:5.10&quot;&quot;).</p> <h3>Defined-or operator</h3>
<p>A new operator &quot;//&quot; (defined-or) has been implemented. The following expression:</p>

<pre>    $a // $b
</pre>
<p>is merely equivalent to</p>

<pre>   defined $a ? $a : $b
</pre>
<p>and the statement</p>

<pre>   $c //= $d;
</pre>
<p>can now be used instead of</p>

<pre>   $c = $d unless defined $c;
</pre>
<p>The &quot;//&quot; operator has the same precedence and associativity as &quot;||&quot;. Special care has been taken to ensure that this operator Do What You Mean while not breaking old code, but some edge cases involving the empty regular expression may now parse differently. See perlop for details.</p> <h3>Switch and Smart Match operator</h3>
<p>Perl 5 now has a switch statement. It's available when use feature 'switch' is in effect. This feature introduces three new keywords, &quot;given&quot;, &quot;when&quot;, and &quot;default&quot;:</p>

<pre>    given ($foo) {
        when (/^abc/) { $abc = 1; }
        when (/^def/) { $def = 1; }
        when (/^xyz/) { $xyz = 1; }
        default { $nothing = 1; }
    }
</pre>
<p>A more complete description of how Perl matches the switch variable against the &quot;when&quot; conditions is given in &quot;Switch statements&quot; in perlsyn.</p>
<p>This kind of match is called <i>smart match</i>, and it's also possible to use it outside of switch statements, via the new &quot;~~&quot; operator. See &quot;Smart matching in detail&quot; in perlsyn.</p>
<p>This feature was contributed by Robin Houston.</p> <h3>Regular expressions</h3>
<dl> 
<dt>Recursive Patterns</dt> 
<dd>It is now possible to write recursive patterns without using the &quot;(??{})&quot; construct. This new way is more efficient, and in many cases easier to read. <p>Each capturing parenthesis can now be treated as an independent pattern that can be entered by using the &quot;(?PARNO)&quot; syntax (&quot;PARNO&quot; standing for &quot;parenthesis number&quot;). For example, the following pattern will match nested balanced angle brackets:</p>  <pre>    /
     ^                      # start of line
     (                      # start capture buffer 1
        &lt;                   #   match an opening angle bracket
        (?:                 #   match one of:
            (?&gt;             #     don't backtrack over the inside of this group
                [^&lt;&gt;]+      #       one or more non angle brackets
            )               #     end non backtracking group
        |                   #     ... or ...
            (?1)            #     recurse to bracket 1 and try it again
        )*                  #   0 or more times.
        &gt;                   #   match a closing angle bracket
     )                      # end capture buffer one
     $                      # end of line
    /x
    </pre> <p>PCRE users should note that Perl's recursive regex feature allows backtracking into a recursed pattern, whereas in PCRE the recursion is atomic or &quot;possessive&quot; in nature. As in the example above, you can add (?&gt;) to control this selectively. (Yves Orton)</p> </dd> 
<dt>Named Capture Buffers</dt> 
<dd>It is now possible to name capturing parenthesis in a pattern and refer to the captured contents by name. The naming syntax is &quot;(?&lt;NAME&gt;....)&quot;. It's possible to backreference to a named buffer with the &quot;\k&lt;NAME&gt;&quot; syntax. In code, the new magical hashes &quot;%+&quot; and &quot;%-&quot; can be used to access the contents of the capture buffers. <p>Thus, to replace all doubled chars with a single copy, one could write</p>  <pre>    s/(?&lt;letter&gt;.)\k&lt;letter&gt;/$+{letter}/g
    </pre> <p>Only buffers with defined contents will be &quot;visible&quot; in the &quot;%+&quot; hash, so it's possible to do something like</p>  <pre>    foreach my $name (keys %+) {
        print &quot;content of buffer '$name' is $+{$name}\n&quot;;
    }
    </pre> <p>The &quot;%-&quot; hash is a bit more complete, since it will contain array refs holding values from all capture buffers similarly named, if there should be many of them.</p> <p>&quot;%+&quot; and &quot;%-&quot; are implemented as tied hashes through the new module &quot;Tie::Hash::NamedCapture&quot;.</p> <p>Users exposed to the .NET regex engine will find that the perl implementation differs in that the numerical ordering of the buffers is sequential, and not &quot;unnamed first, then named&quot;. Thus in the pattern</p>  <pre>   /(A)(?&lt;B&gt;B)(C)(?&lt;D&gt;D)/
    </pre> <p>$1 will be 'A', $2 will be 'B', $3 will be 'C' and $4 will be 'D' and not $1 is 'A', $2 is 'C' and $3 is 'B' and $4 is 'D' that a .NET programmer would expect. This is considered a feature. :-) (Yves Orton)</p> </dd> 
<dt>Possessive Quantifiers</dt> 
<dd>Perl now supports the &quot;possessive quantifier&quot; syntax of the &quot;atomic match&quot; pattern. Basically a possessive quantifier matches as much as it can and never gives any back. Thus it can be used to control backtracking. The syntax is similar to non-greedy matching, except instead of using a '?' as the modifier the '+' is used. Thus &quot;?+&quot;, &quot;*+&quot;, &quot;++&quot;, &quot;{min,max}+&quot; are now legal quantifiers. (Yves Orton)</dd> 
<dt>Backtracking control verbs</dt> 
<dd>The regex engine now supports a number of special-purpose backtrack control verbs: (*THEN), (*PRUNE), (*MARK), (*SKIP), (*COMMIT), (*FAIL) and (*ACCEPT). See perlre for their descriptions. (Yves Orton)</dd> 
<dt>Relative backreferences</dt> 
<dd>A new syntax &quot;\g{N}&quot; or &quot;\gN&quot; where &quot;N&quot; is a decimal integer allows a safer form of back-reference notation as well as allowing relative backreferences. This should make it easier to generate and embed patterns that contain backreferences. See &quot;Capture buffers&quot; in perlre. (Yves Orton)</dd> 
<dt>&quot;\K&quot; escape</dt> 
<dd>The functionality of Jeff Pinyan's module Regexp::Keep has been added to the core. In regular expressions you can now use the special escape &quot;\K&quot; as a way to do something like floating length positive lookbehind. It is also useful in substitutions like:  <pre>  s/(foo)bar/$1/g
    </pre> <p>that can now be converted to</p>  <pre>  s/foo\Kbar//g
    </pre> <p>which is much more efficient. (Yves Orton)</p> </dd> 
<dt>Vertical and horizontal whitespace, and linebreak</dt> 
<dd>Regular expressions now recognize the &quot;\v&quot; and &quot;\h&quot; escapes that match vertical and horizontal whitespace, respectively. &quot;\V&quot; and &quot;\H&quot; logically match their complements. <p>&quot;\R&quot; matches a generic linebreak, that is, vertical whitespace, plus the multi-character sequence &quot;\x0D\x0A&quot;.</p> </dd> 
<dt>Optional pre-match and post-match captures with the /p flag</dt> 
<dd>There is a new flag &quot;/p&quot; for regular expressions. Using this makes the engine preserve a copy of the part of the matched string before the matching substring to the new special variable &quot;${^PREMATCH}&quot;, the part after the matching substring to &quot;${^POSTMATCH}&quot;, and the matched substring itself to &quot;${^MATCH}&quot;. <p>Perl is still able to store these substrings to the special variables &quot;$`&quot;, &quot;$'&quot;, $&amp;, but using these variables anywhere in the program adds a penalty to all regular expression matches, whereas if you use the &quot;/p&quot; flag and the new special variables instead, you pay only for the regular expressions where the flag is used.</p> <p>For more detail on the new variables, see perlvar; for the use of the regular expression flag, see perlop and perlre.</p> </dd>
</dl> <h3>say()</h3>
<p><b>say()</b> is a new built-in, only available when &quot;use feature 'say'&quot; is in effect, that is similar to <b>print()</b>, but that implicitly appends a newline to the printed string. See &quot;say&quot; in perlfunc. (Robin Houston)</p> <h3>Lexical $_</h3>
<p>The default variable $_ can now be lexicalized, by declaring it like any other lexical variable, with a simple</p>

<pre>    my $_;
</pre>
<p>The operations that default on $_ will use the lexically-scoped version of $_ when it exists, instead of the global $_.</p>
<p>In a &quot;map&quot; or a &quot;grep&quot; block, if $_ was previously my'ed, then the $_ inside the block is lexical as well (and scoped to the block).</p>
<p>In a scope where $_ has been lexicalized, you can still have access to the global version of $_ by using $::_, or, more simply, by overriding the lexical declaration with &quot;our $_&quot;. (Rafael Garcia-Suarez)</p> <h3>The &quot;_&quot; prototype</h3>
<p>A new prototype character has been added. &quot;_&quot; is equivalent to &quot;$&quot; but defaults to $_ if the corresponding argument isn't supplied (both &quot;$&quot; and &quot;_&quot; denote a scalar). Due to the optional nature of the argument, you can only use it at the end of a prototype, or before a semicolon.</p>
<p>This has a small incompatible consequence: the <b>prototype()</b> function has been adjusted to return &quot;_&quot; for some built-ins in appropriate cases (for example, prototype('CORE::rmdir')). (Rafael Garcia-Suarez)</p> <h3>UNITCHECK blocks</h3>
<p>&quot;UNITCHECK&quot;, a new special code block has been introduced, in addition to &quot;BEGIN&quot;, &quot;CHECK&quot;, &quot;INIT&quot; and &quot;END&quot;.</p>
<p>&quot;CHECK&quot; and &quot;INIT&quot; blocks, while useful for some specialized purposes, are always executed at the transition between the compilation and the execution of the main program, and thus are useless whenever code is loaded at runtime. On the other hand, &quot;UNITCHECK&quot; blocks are executed just after the unit which defined them has been compiled. See perlmod for more information. (Alex Gough)</p> <h3>New Pragma, &quot;mro&quot;</h3>
<p>A new pragma, &quot;mro&quot; (for Method Resolution Order) has been added. It permits to switch, on a per-class basis, the algorithm that perl uses to find inherited methods in case of a multiple inheritance hierarchy. The default MRO hasn't changed (DFS, for Depth First Search). Another MRO is available: the C3 algorithm. See mro for more information. (Brandon Black)</p>
<p>Note that, due to changes in the implementation of class hierarchy search, code that used to undef the *ISA glob will most probably break. Anyway, undef'ing *ISA had the side-effect of removing the magic on the @ISA array and should not have been done in the first place. Also, the cache *::ISA::CACHE:: no longer exists; to force reset the @ISA cache, you now need to use the &quot;mro&quot; API, or more simply to assign to @ISA (e.g. with &quot;@ISA = @ISA&quot;).</p> <h3><b>readdir()</b> may return a &quot;short filename&quot; on Windows</h3>
<p>The <b>readdir()</b> function may return a &quot;short filename&quot; when the long filename contains characters outside the ANSI codepage. Similarly <b>Cwd::cwd()</b> may return a short directory name, and <b>glob()</b> may return short names as well. On the NTFS file system these short names can always be represented in the ANSI codepage. This will not be true for all other file system drivers; e.g. the FAT filesystem stores short filenames in the OEM codepage, so some files on FAT volumes remain inaccessible through the ANSI APIs.</p>
<p>Similarly, $^X, @INC, and $ENV{PATH} are preprocessed at startup to make sure all paths are valid in the ANSI codepage (if possible).</p>
<p>The <b>Win32::GetLongPathName()</b> function now returns the UTF-8 encoded correct long file name instead of using replacement characters to force the name into the ANSI codepage. The new <b>Win32::GetANSIPathName()</b> function can be used to turn a long pathname into a short one only if the long one cannot be represented in the ANSI codepage.</p>
<p>Many other functions in the &quot;Win32&quot; module have been improved to accept UTF-8 encoded arguments. Please see Win32 for details.</p> <h3><b>readpipe()</b> is now overridable</h3>
<p>The built-in function <b>readpipe()</b> is now overridable. Overriding it permits also to override its operator counterpart, &quot;qx//&quot; (a.k.a. ``). Moreover, it now defaults to $_ if no argument is provided. (Rafael Garcia-Suarez)</p> <h3>Default argument for <b>readline()</b></h3>
<p><b>readline()</b> now defaults to *ARGV if no argument is provided. (Rafael Garcia-Suarez)</p> <h3><b>state()</b> variables</h3>
<p>A new class of variables has been introduced. State variables are similar to &quot;my&quot; variables, but are declared with the &quot;state&quot; keyword in place of &quot;my&quot;. They're visible only in their lexical scope, but their value is persistent: unlike &quot;my&quot; variables, they're not undefined at scope entry, but retain their previous value. (Rafael Garcia-Suarez, Nicholas Clark)</p>
<p>To use state variables, one needs to enable them by using</p>

<pre>    use feature 'state';
</pre>
<p>or by using the &quot;-E&quot; command-line switch in one-liners. See &quot;Persistent Private Variables&quot; in perlsub.</p> <h3>Stacked filetest operators</h3>
<p>As a new form of syntactic sugar, it's now possible to stack up filetest operators. You can now write &quot;-f -w -x $file&quot; in a row to mean &quot;-x $file &amp;&amp; -w _ &amp;&amp; -f _&quot;. See &quot;-X&quot; in perlfunc.</p> <h3><b>UNIVERSAL::DOES()</b></h3>
<p>The &quot;UNIVERSAL&quot; class has a new method, DOES(). It has been added to solve semantic problems with the isa() method. isa() checks for inheritance, while DOES() has been designed to be overridden when module authors use other types of relations between classes (in addition to inheritance). (chromatic)</p>
<p>See &quot;$obj-&gt;DOES( ROLE )&quot; in UNIVERSAL.</p> <h3>Formats</h3>
<p>Formats were improved in several ways. A new field, &quot;^*&quot;, can be used for variable-width, one-line-at-a-time text. Null characters are now handled correctly in picture lines. Using &quot;@#&quot; and &quot;~~&quot; together will now produce a compile-time error, as those format fields are incompatible. perlform has been improved, and miscellaneous bugs fixed.</p> <h3>Byte-order modifiers for <b>pack()</b> and <b>unpack()</b></h3>
<p>There are two new byte-order modifiers, &quot;&gt;&quot; (big-endian) and &quot;&lt;&quot; (little-endian), that can be appended to most <b>pack()</b> and <b>unpack()</b> template characters and groups to force a certain byte-order for that type or group. See &quot;pack&quot; in perlfunc and perlpacktut for details.</p> <h3>&quot;no VERSION&quot;</h3>
<p>You can now use &quot;no&quot; followed by a version number to specify that you want to use a version of perl older than the specified one.</p> <h3>&quot;chdir&quot;, &quot;chmod&quot; and &quot;chown&quot; on filehandles</h3>
<p>&quot;chdir&quot;, &quot;chmod&quot; and &quot;chown&quot; can now work on filehandles as well as filenames, if the system supports respectively &quot;fchdir&quot;, &quot;fchmod&quot; and &quot;fchown&quot;, thanks to a patch provided by Gisle Aas.</p> <h3>OS groups</h3>
<p>$( and $) now return groups in the order where the OS returns them, thanks to Gisle Aas. This wasn't previously the case.</p> <h3>Recursive sort subs</h3>
<p>You can now use recursive subroutines with <b>sort()</b>, thanks to Robin Houston.</p> <h3>Exceptions in constant folding</h3>
<p>The constant folding routine is now wrapped in an exception handler, and if folding throws an exception (such as attempting to evaluate 0/0), perl now retains the current optree, rather than aborting the whole program. Without this change, programs would not compile if they had expressions that happened to generate exceptions, even though those expressions were in code that could never be reached at runtime. (Nicholas Clark, Dave Mitchell)</p> <h3>Source filters in @INC</h3>
<p>It's possible to enhance the mechanism of subroutine hooks in @INC by adding a source filter on top of the filehandle opened and returned by the hook. This feature was planned a long time ago, but wasn't quite working until now. See &quot;require&quot; in perlfunc for details. (Nicholas Clark)</p> <h3>New internal variables</h3>
<dl> 
<dt>&quot;${^RE_DEBUG_FLAGS}&quot;</dt> 
<dd>This variable controls what debug flags are in effect for the regular expression engine when running under &quot;use re &quot;debug&quot;&quot;. See re for details.</dd> 
<dt>&quot;${^CHILD_ERROR_NATIVE}&quot;</dt> 
<dd>This variable gives the native status returned by the last pipe close, backtick command, successful call to <b>wait()</b> or <b>waitpid()</b>, or from the <b>system()</b> operator. See perlvar for details. (Contributed by Gisle Aas.)</dd> 
<dt>&quot;${^RE_TRIE_MAXBUF}&quot;</dt> 
<dd>See &quot;Trie optimisation of literal string alternations&quot;.</dd> 
<dt>&quot;${^WIN32_SLOPPY_STAT}&quot;</dt> 
<dd>See &quot;Sloppy stat on Windows&quot;.</dd>
</dl> <h3>Miscellaneous</h3>
<p>unpack() now defaults to unpacking the $_ variable.</p>
<p>mkdir() without arguments now defaults to $_.</p>
<p>The internal dump output has been improved, so that non-printable characters such as newline and backspace are output in &quot;\x&quot; notation, rather than octal.</p>
<p>The <b>-C</b> option can no longer be used on the &quot;#!&quot; line. It wasn't working there anyway, since the standard streams are already set up at this point in the execution of the perl interpreter. You can use <b>binmode()</b> instead to get the desired behaviour.</p> <h3>UCD 5.0.0</h3>
<p>The copy of the Unicode Character Database included in Perl 5 has been updated to version 5.0.0.</p> <h3>MAD</h3>
<p>MAD, which stands for <i>Miscellaneous Attribute Decoration</i>, is a still-in-development work leading to a Perl 5 to Perl 6 converter. To enable it, it's necessary to pass the argument &quot;-Dmad&quot; to Configure. The obtained perl isn't binary compatible with a regular perl 5.10, and has space and speed penalties; moreover not all regression tests still pass with it. (Larry Wall, Nicholas Clark)</p> <h3><b>kill()</b> on Windows</h3>
<p>On Windows platforms, &quot;kill(-9, $pid)&quot; now kills a process tree. (On Unix, this delivers the signal to all processes in the same process group.)</p> <h2>Incompatible Changes</h2> <h3>Packing and UTF-8 strings</h3>
<p>The semantics of <b>pack()</b> and <b>unpack()</b> regarding UTF-8-encoded data has been changed. Processing is now by default character per character instead of byte per byte on the underlying encoding. Notably, code that used things like &quot;pack(&quot;a*&quot;, $string)&quot; to see through the encoding of string will now simply get back the original $string. Packed strings can also get upgraded during processing when you store upgraded characters. You can get the old behaviour by using &quot;use bytes&quot;.</p>
<p>To be consistent with <b>pack()</b>, the &quot;C0&quot; in <b>unpack()</b> templates indicates that the data is to be processed in character mode, i.e. character by character; on the contrary, &quot;U0&quot; in <b>unpack()</b> indicates UTF-8 mode, where the packed string is processed in its UTF-8-encoded Unicode form on a byte by byte basis. This is reversed with regard to perl 5.8.X, but now consistent between <b>pack()</b> and <b>unpack()</b>.</p>
<p>Moreover, &quot;C0&quot; and &quot;U0&quot; can also be used in <b>pack()</b> templates to specify respectively character and byte modes.</p>
<p>&quot;C0&quot; and &quot;U0&quot; in the middle of a pack or unpack format now switch to the specified encoding mode, honoring parens grouping. Previously, parens were ignored.</p>
<p>Also, there is a new <b>pack()</b> character format, &quot;W&quot;, which is intended to replace the old &quot;C&quot;. &quot;C&quot; is kept for unsigned chars coded as bytes in the strings internal representation. &quot;W&quot; represents unsigned (logical) character values, which can be greater than 255. It is therefore more robust when dealing with potentially UTF-8-encoded data (as &quot;C&quot; will wrap values outside the range 0..255, and not respect the string encoding).</p>
<p>In practice, that means that pack formats are now encoding-neutral, except &quot;C&quot;.</p>
<p>For consistency, &quot;A&quot; in <b>unpack()</b> format now trims all Unicode whitespace from the end of the string. Before perl 5.9.2, it used to strip only the classical ASCII space characters.</p> <h3>Byte/character count feature in <b>unpack()</b></h3>
<p>A new <b>unpack()</b> template character, &quot;.&quot;, returns the number of bytes or characters (depending on the selected encoding mode, see above) read so far.</p> <h3>The $* and $# variables have been removed</h3>
<p>$*, which was deprecated in favor of the &quot;/s&quot; and &quot;/m&quot; regexp modifiers, has been removed.</p>
<p>The deprecated $# variable (output format for numbers) has been removed.</p>
<p>Two new severe warnings, &quot;$#/$* is no longer supported&quot;, have been added.</p> <h3><b>substr()</b> lvalues are no longer fixed-length</h3>
<p>The lvalues returned by the three argument form of <b>substr()</b> used to be a &quot;fixed length window&quot; on the original string. In some cases this could cause surprising action at distance or other undefined behaviour. Now the length of the window adjusts itself to the length of the string assigned to it.</p> <h3>Parsing of &quot;-f _&quot;</h3>
<p>The identifier &quot;_&quot; is now forced to be a bareword after a filetest operator. This solves a number of misparsing issues when a global &quot;_&quot; subroutine is defined.</p> <h3>&quot;:unique&quot;</h3>
<p>The &quot;:unique&quot; attribute has been made a no-op, since its current implementation was fundamentally flawed and not threadsafe.</p> <h3>Effect of pragmas in eval</h3>
<p>The compile-time value of the &quot;%^H&quot; hint variable can now propagate into eval(&quot;&quot;)uated code. This makes it more useful to implement lexical pragmas.</p>
<p>As a side-effect of this, the overloaded-ness of constants now propagates into eval(&quot;&quot;).</p> <h3>chdir FOO</h3>
<p>A bareword argument to <b>chdir()</b> is now recognized as a file handle. Earlier releases interpreted the bareword as a directory name. (Gisle Aas)</p> <h3>Handling of .pmc files</h3>
<p>An old feature of perl was that before &quot;require&quot; or &quot;use&quot; look for a file with a <i>.pm</i> extension, they will first look for a similar filename with a <i>.pmc</i> extension. If this file is found, it will be loaded in place of any potentially existing file ending in a <i>.pm</i> extension.</p>
<p>Previously, <i>.pmc</i> files were loaded only if more recent than the matching <i>.pm</i> file. Starting with 5.9.4, they'll be always loaded if they exist.</p> <h3>$^V is now a &quot;version&quot; object instead of a v-string</h3>
<p>$^V can still be used with the %vd format in printf, but any character-level operations will now access the string representation of the &quot;version&quot; object and not the ordinals of a v-string. Expressions like &quot;substr($^V, 0, 2)&quot; or &quot;split //, $^V&quot; no longer work and must be rewritten.</p> <h3>@- and @+ in patterns</h3>
<p>The special arrays &quot;@-&quot; and &quot;@+&quot; are no longer interpolated in regular expressions. (Sadahiro Tomoyuki)</p> <h3>$AUTOLOAD can now be tainted</h3>
<p>If you call a subroutine by a tainted name, and if it defers to an AUTOLOAD function, then $AUTOLOAD will be (correctly) tainted. (Rick Delaney)</p> <h3>Tainting and printf</h3>
<p>When perl is run under taint mode, printf() and sprintf() will now reject any tainted format argument. (Rafael Garcia-Suarez)</p> <h3>undef and signal handlers</h3>
<p>Undefining or deleting a signal handler via &quot;undef $SIG{FOO}&quot; is now equivalent to setting it to 'DEFAULT'. (Rafael Garcia-Suarez)</p> <h3>strictures and dereferencing in <b>defined()</b></h3>
<p>&quot;use strict 'refs'&quot; was ignoring taking a hard reference in an argument to <b>defined()</b>, as in :</p>

<pre>    use strict 'refs';
    my $x = 'foo';
    if (defined $$x) {...}
</pre>
<p>This now correctly produces the run-time error &quot;Can't use string as a SCALAR ref while &quot;strict refs&quot; in use&quot;.</p>
<p>&quot;defined @$foo&quot; and &quot;defined %$bar&quot; are now also subject to strict 'refs' (that is, $foo and $bar shall be proper references there.) (defined(@foo) and defined(%bar) are discouraged constructs anyway.) (Nicholas Clark)</p> <h3>&quot;(?p{})&quot; has been removed</h3>
<p>The regular expression construct &quot;(?p{})&quot;, which was deprecated in perl 5.8, has been removed. Use &quot;(??{})&quot; instead. (Rafael Garcia-Suarez)</p> <h3>Pseudo-hashes have been removed</h3>
<p>Support for pseudo-hashes has been removed from Perl 5.9. (The &quot;fields&quot; pragma remains here, but uses an alternate implementation.)</p> <h3>Removal of the bytecode compiler and of perlcc</h3>
<p>&quot;perlcc&quot;, the byteloader and the supporting modules (B::C, B::CC, B::Bytecode, etc.) are no longer distributed with the perl sources. Those experimental tools have never worked reliably, and, due to the lack of volunteers to keep them in line with the perl interpreter developments, it was decided to remove them instead of shipping a broken version of those. The last version of those modules can be found with perl 5.9.4.</p>
<p>However the B compiler framework stays supported in the perl core, as with the more useful modules it has permitted (among others, B::Deparse and B::Concise).</p> <h3>Removal of the JPL</h3>
<p>The JPL (Java-Perl Lingo) has been removed from the perl sources tarball.</p> <h3>Recursive inheritance detected earlier</h3>
<p>Perl will now immediately throw an exception if you modify any package's @ISA in such a way that it would cause recursive inheritance.</p>
<p>Previously, the exception would not occur until Perl attempted to make use of the recursive inheritance while resolving a method or doing a &quot;$foo-&gt;isa($bar)&quot; lookup.</p> <h3>warnings::enabled and warnings::warnif changed to favor users of modules</h3>
<p>The behaviour in 5.10.x favors the person using the module; The behaviour in 5.8.x favors the module writer;</p>
<p>Assume the following code:</p>

<pre>  main calls Foo::Bar::baz()
  Foo::Bar inherits from Foo::Base
  Foo::Bar::baz() calls Foo::Base::_bazbaz()
  Foo::Base::_bazbaz() calls: warnings::warnif('substr', 'some warning 
message');
</pre>
<p>On 5.8.x, the code warns when Foo::Bar contains &quot;use warnings;&quot; It does not matter if Foo::Base or main have warnings enabled to disable the warning one has to modify Foo::Bar.</p>
<p>On 5.10.0 and newer, the code warns when main contains &quot;use warnings;&quot; It does not matter if Foo::Base or Foo::Bar have warnings enabled to disable the warning one has to modify main.</p> <h3>Removal of &quot;package;&quot; (&quot;package&quot; without arguments)</h3>
<p>The &quot;package;&quot; syntax that would let code switch out of any package (and thus require the use of either lexical or fully-qualified names) has been removed. Its semantics were never that clear and its implementation even less so. (It was previously deprecated in perl 5.8.0.)</p> <h2>Modules and Pragmata</h2> <h3>Upgrading individual core modules</h3>
<p>Even more core modules are now also available separately through the CPAN. If you wish to update one of these modules, you don't need to wait for a new perl release. From within the cpan shell, running the 'r' command will report on modules with upgrades available. See &quot;perldoc CPAN&quot; for more information.</p> <h3>Pragmata Changes</h3>
<dl> 
<dt>&quot;feature&quot;</dt> 
<dd>The new pragma &quot;feature&quot; is used to enable new features that might break old code. See &quot;The &quot;feature&quot; pragma&quot; above.</dd> 
<dt>&quot;mro&quot;</dt> 
<dd>This new pragma enables to change the algorithm used to resolve inherited methods. See &quot;New Pragma, &quot;mro&quot;&quot; above.</dd> 
<dt>Scoping of the &quot;sort&quot; pragma</dt> 
<dd>The &quot;sort&quot; pragma is now lexically scoped. Its effect used to be global.</dd> 
<dt>Scoping of &quot;bignum&quot;, &quot;bigint&quot;, &quot;bigrat&quot;</dt> 
<dd>The three numeric pragmas &quot;bignum&quot;, &quot;bigint&quot; and &quot;bigrat&quot; are now lexically scoped. (Tels)</dd> 
<dt>&quot;base&quot;</dt> 
<dd>The &quot;base&quot; pragma now warns if a class tries to inherit from itself. (Curtis &quot;Ovid&quot; Poe)</dd> 
<dt>&quot;strict&quot; and &quot;warnings&quot;</dt> 
<dd>&quot;strict&quot; and &quot;warnings&quot; will now complain loudly if they are loaded via incorrect casing (as in &quot;use Strict;&quot;). (Johan Vromans)</dd> 
<dt>&quot;version&quot;</dt> 
<dd>The &quot;version&quot; module provides support for version objects.</dd> 
<dt>&quot;warnings&quot;</dt> 
<dd>The &quot;warnings&quot; pragma doesn't load &quot;Carp&quot; anymore. That means that code that used &quot;Carp&quot; routines without having loaded it at compile time might need to be adjusted; typically, the following (faulty) code won't work anymore, and will require parentheses to be added after the function name:  <pre>    use warnings;
    require Carp;
    Carp::confess 'argh';
    </pre> </dd> 
<dt>&quot;less&quot;</dt> 
<dd>&quot;less&quot; now does something useful (or at least it tries to). In fact, it has been turned into a lexical pragma. So, in your modules, you can now test whether your users have requested to use less CPU, or less memory, less magic, or maybe even less fat. See less for more. (Joshua ben Jore)</dd>
</dl> <h3>New modules</h3>
<ul> <li>&quot;encoding::warnings&quot;, by Audrey Tang, is a module to emit warnings whenever an ASCII character string containing high-bit bytes is implicitly converted into UTF-8. It's a lexical pragma since Perl 5.9.4; on older perls, its effect is global.</li> <li>&quot;Module::CoreList&quot;, by Richard Clamp, is a small handy module that tells you what versions of core modules ship with any versions of Perl 5. It comes with a command-line frontend, &quot;corelist&quot;.</li> <li>&quot;Math::BigInt::FastCalc&quot; is an XS-enabled, and thus faster, version of &quot;Math::BigInt::Calc&quot;.</li> <li>&quot;Compress::Zlib&quot; is an interface to the zlib compression library. It comes with a bundled version of zlib, so having a working zlib is not a prerequisite to install it. It's used by &quot;Archive::Tar&quot; (see below).</li> <li>&quot;IO::Zlib&quot; is an &quot;IO::&quot;-style interface to &quot;Compress::Zlib&quot;.</li> <li>&quot;Archive::Tar&quot; is a module to manipulate &quot;tar&quot; archives.</li> <li>&quot;Digest::SHA&quot; is a module used to calculate many types of SHA digests, has been included for SHA support in the CPAN module.</li> <li>&quot;ExtUtils::CBuilder&quot; and &quot;ExtUtils::ParseXS&quot; have been added.</li> <li>&quot;Hash::Util::FieldHash&quot;, by Anno Siegel, has been added. This module provides support for <i>field hashes</i>: hashes that maintain an association of a reference with a value, in a thread-safe garbage-collected way. Such hashes are useful to implement inside-out objects.</li> <li>&quot;Module::Build&quot;, by Ken Williams, has been added. It's an alternative to &quot;ExtUtils::MakeMaker&quot; to build and install perl modules.</li> <li>&quot;Module::Load&quot;, by Jos Boumans, has been added. It provides a single interface to load Perl modules and <i>.pl</i> files.</li> <li>&quot;Module::Loaded&quot;, by Jos Boumans, has been added. It's used to mark modules as loaded or unloaded.</li> <li>&quot;Package::Constants&quot;, by Jos Boumans, has been added. It's a simple helper to list all constants declared in a given package.</li> <li>&quot;Win32API::File&quot;, by Tye McQueen, has been added (for Windows builds). This module provides low-level access to Win32 system API calls for files/dirs.</li> <li>&quot;Locale::Maketext::Simple&quot;, needed by CPANPLUS, is a simple wrapper around &quot;Locale::Maketext::Lexicon&quot;. Note that &quot;Locale::Maketext::Lexicon&quot; isn't included in the perl core; the behaviour of &quot;Locale::Maketext::Simple&quot; gracefully degrades when the later isn't present.</li> <li>&quot;Params::Check&quot; implements a generic input parsing/checking mechanism. It is used by CPANPLUS.</li> <li>&quot;Term::UI&quot; simplifies the task to ask questions at a terminal prompt.</li> <li>&quot;Object::Accessor&quot; provides an interface to create per-object accessors.</li> <li>&quot;Module::Pluggable&quot; is a simple framework to create modules that accept pluggable sub-modules.</li> <li>&quot;Module::Load::Conditional&quot; provides simple ways to query and possibly load installed modules.</li> <li>&quot;Time::Piece&quot; provides an object oriented interface to time functions, overriding the built-ins <b>localtime()</b> and <b>gmtime()</b>.</li> <li>&quot;IPC::Cmd&quot; helps to find and run external commands, possibly interactively.</li> <li>&quot;File::Fetch&quot; provide a simple generic file fetching mechanism.</li> <li>&quot;Log::Message&quot; and &quot;Log::Message::Simple&quot; are used by the log facility of &quot;CPANPLUS&quot;.</li> <li>&quot;Archive::Extract&quot; is a generic archive extraction mechanism for <i>.tar</i> (plain, gzipped or bzipped) or <i>.zip</i> files.</li> <li>&quot;CPANPLUS&quot; provides an API and a command-line tool to access the CPAN mirrors.</li> <li>&quot;Pod::Escapes&quot; provides utilities that are useful in decoding Pod E&lt;...&gt; sequences.</li> <li>&quot;Pod::Simple&quot; is now the backend for several of the Pod-related modules included with Perl.</li>
</ul> <h3>Selected Changes to Core Modules</h3>
<dl> 
<dt>&quot;Attribute::Handlers&quot;</dt> 
<dd>&quot;Attribute::Handlers&quot; can now report the caller's file and line number. (David Feldman) <p>All interpreted attributes are now passed as array references. (Damian Conway)</p> </dd> 
<dt>&quot;B::Lint&quot;</dt> 
<dd>&quot;B::Lint&quot; is now based on &quot;Module::Pluggable&quot;, and so can be extended with plugins. (Joshua ben Jore)</dd> 
<dt>&quot;B&quot;</dt> 
<dd>It's now possible to access the lexical pragma hints (&quot;%^H&quot;) by using the method <b>B::COP::hints_hash()</b>. It returns a &quot;B::RHE&quot; object, which in turn can be used to get a hash reference via the method <b>B::RHE::HASH()</b>. (Joshua ben Jore)</dd> 
<dt>&quot;Thread&quot;</dt> 
<dd>As the old 5005thread threading model has been removed, in favor of the ithreads scheme, the &quot;Thread&quot; module is now a compatibility wrapper, to be used in old code only. It has been removed from the default list of dynamic extensions.</dd>
</dl> <h2>Utility Changes</h2>
<dl> 
<dt>perl -d</dt> 
<dd>The Perl debugger can now save all debugger commands for sourcing later; notably, it can now emulate stepping backwards, by restarting and rerunning all bar the last command from a saved command history. <p>It can also display the parent inheritance tree of a given class, with the &quot;i&quot; command.</p> </dd> 
<dt>ptar</dt> 
<dd>&quot;ptar&quot; is a pure perl implementation of &quot;tar&quot; that comes with &quot;Archive::Tar&quot;.</dd> 
<dt>ptardiff</dt> 
<dd>&quot;ptardiff&quot; is a small utility used to generate a diff between the contents of a tar archive and a directory tree. Like &quot;ptar&quot;, it comes with &quot;Archive::Tar&quot;.</dd> 
<dt>shasum</dt> 
<dd>&quot;shasum&quot; is a command-line utility, used to print or to check SHA digests. It comes with the new &quot;Digest::SHA&quot; module.</dd> 
<dt>corelist</dt> 
<dd>The &quot;corelist&quot; utility is now installed with perl (see &quot;New modules&quot; above).</dd> 
<dt>h2ph and h2xs</dt> 
<dd>&quot;h2ph&quot; and &quot;h2xs&quot; have been made more robust with regard to &quot;modern&quot; C code. <p>&quot;h2xs&quot; implements a new option &quot;--use-xsloader&quot; to force use of &quot;XSLoader&quot; even in backwards compatible modules.</p> <p>The handling of authors' names that had apostrophes has been fixed.</p> <p>Any enums with negative values are now skipped.</p> </dd> 
<dt>perlivp</dt> 
<dd>&quot;perlivp&quot; no longer checks for <i>*.ph</i> files by default. Use the new &quot;-a&quot; option to run <i>all</i> tests.</dd> 
<dt>find2perl</dt> 
<dd>&quot;find2perl&quot; now assumes &quot;-print&quot; as a default action. Previously, it needed to be specified explicitly. <p>Several bugs have been fixed in &quot;find2perl&quot;, regarding &quot;-exec&quot; and &quot;-eval&quot;. Also the options &quot;-path&quot;, &quot;-ipath&quot; and &quot;-iname&quot; have been added.</p> </dd> 
<dt>config_data</dt> 
<dd>&quot;config_data&quot; is a new utility that comes with &quot;Module::Build&quot;. It provides a command-line interface to the configuration of Perl modules that use Module::Build's framework of configurability (that is, *::ConfigData modules that contain local configuration information for their parent modules.)</dd> 
<dt>cpanp</dt> 
<dd>&quot;cpanp&quot;, the CPANPLUS shell, has been added. (&quot;cpanp-run-perl&quot;, a helper for CPANPLUS operation, has been added too, but isn't intended for direct use).</dd> 
<dt>cpan2dist</dt> 
<dd>&quot;cpan2dist&quot; is a new utility that comes with CPANPLUS. It's a tool to create distributions (or packages) from CPAN modules.</dd> 
<dt>pod2html</dt> 
<dd>The output of &quot;pod2html&quot; has been enhanced to be more customizable via CSS. Some formatting problems were also corrected. (Jari Aalto)</dd>
</dl> <h2>New Documentation</h2>
<p>The perlpragma manpage documents how to write one's own lexical pragmas in pure Perl (something that is possible starting with 5.9.4).</p>
<p>The new perlglossary manpage is a glossary of terms used in the Perl documentation, technical and otherwise, kindly provided by O'Reilly Media, Inc.</p>
<p>The perlreguts manpage, courtesy of Yves Orton, describes internals of the Perl regular expression engine.</p>
<p>The perlreapi manpage describes the interface to the perl interpreter used to write pluggable regular expression engines (by Ævar Arnfjörð Bjarmason).</p>
<p>The perlunitut manpage is a tutorial for programming with Unicode and string encodings in Perl, courtesy of Juerd Waalboer.</p>
<p>A new manual page, perlunifaq (the Perl Unicode FAQ), has been added (Juerd Waalboer).</p>
<p>The perlcommunity manpage gives a description of the Perl community on the Internet and in real life. (Edgar &quot;Trizor&quot; Bering)</p>
<p>The CORE manual page documents the &quot;CORE::&quot; namespace. (Tels)</p>
<p>The long-existing feature of &quot;/(?{...})/&quot; regexps setting $_ and <b>pos()</b> is now documented.</p> <h2>Performance Enhancements</h2> <h3>In-place sorting</h3>
<p>Sorting arrays in place (&quot;@a = sort @a&quot;) is now optimized to avoid making a temporary copy of the array.</p>
<p>Likewise, &quot;reverse sort ...&quot; is now optimized to sort in reverse, avoiding the generation of a temporary intermediate list.</p> <h3>Lexical array access</h3>
<p>Access to elements of lexical arrays via a numeric constant between 0 and 255 is now faster. (This used to be only the case for global arrays.)</p> <h3>XS-assisted SWASHGET</h3>
<p>Some pure-perl code that perl was using to retrieve Unicode properties and transliteration mappings has been reimplemented in XS.</p> <h3>Constant subroutines</h3>
<p>The interpreter internals now support a far more memory efficient form of inlineable constants. Storing a reference to a constant value in a symbol table is equivalent to a full typeglob referencing a constant subroutine, but using about 400 bytes less memory. This proxy constant subroutine is automatically upgraded to a real typeglob with subroutine if necessary. The approach taken is analogous to the existing space optimisation for subroutine stub declarations, which are stored as plain scalars in place of the full typeglob.</p>
<p>Several of the core modules have been converted to use this feature for their system dependent constants - as a result &quot;use POSIX;&quot; now takes about 200K less memory.</p> <h3>&quot;PERL_DONT_CREATE_GVSV&quot;</h3>
<p>The new compilation flag &quot;PERL_DONT_CREATE_GVSV&quot;, introduced as an option in perl 5.8.8, is turned on by default in perl 5.9.3. It prevents perl from creating an empty scalar with every new typeglob. See perl589delta for details.</p> <h3>Weak references are cheaper</h3>
<p>Weak reference creation is now <i>O(1)</i> rather than <i>O(n)</i>, courtesy of Nicholas Clark. Weak reference deletion remains <i>O(n)</i>, but if deletion only happens at program exit, it may be skipped completely.</p> <h3><b>sort()</b> enhancements</h3>
<p>Salvador Fandiño provided improvements to reduce the memory usage of &quot;sort&quot; and to speed up some cases.</p> <h3>Memory optimisations</h3>
<p>Several internal data structures (typeglobs, GVs, CVs, formats) have been restructured to use less memory. (Nicholas Clark)</p> <h3>UTF-8 cache optimisation</h3>
<p>The UTF-8 caching code is now more efficient, and used more often. (Nicholas Clark)</p> <h3>Sloppy stat on Windows</h3>
<p>On Windows, perl's <b>stat()</b> function normally opens the file to determine the link count and update attributes that may have been changed through hard links. Setting ${^WIN32_SLOPPY_STAT} to a true value speeds up <b>stat()</b> by not performing this operation. (Jan Dubois)</p> <h3>Regular expressions optimisations</h3>
<dl> 
<dt>Engine de-recursivised</dt> 
<dd>The regular expression engine is no longer recursive, meaning that patterns that used to overflow the stack will either die with useful explanations, or run to completion, which, since they were able to blow the stack before, will likely take a very long time to happen. If you were experiencing the occasional stack overflow (or segfault) and upgrade to discover that now perl apparently hangs instead, look for a degenerate regex. (Dave Mitchell)</dd> 
<dt>Single char char-classes treated as literals</dt> 
<dd>Classes of a single character are now treated the same as if the character had been used as a literal, meaning that code that uses char-classes as an escaping mechanism will see a speedup. (Yves Orton)</dd> 
<dt>Trie optimisation of literal string alternations</dt> 
<dd>Alternations, where possible, are optimised into more efficient matching structures. String literal alternations are merged into a trie and are matched simultaneously. This means that instead of O(N) time for matching N alternations at a given point, the new code performs in O(1) time. A new special variable, ${^RE_TRIE_MAXBUF}, has been added to fine-tune this optimization. (Yves Orton) <p><b>Note:</b> Much code exists that works around perl's historic poor performance on alternations. Often the tricks used to do so will disable the new optimisations. Hopefully the utility modules used for this purpose will be educated about these new optimisations.</p> </dd> 
<dt>Aho-Corasick start-point optimisation</dt> 
<dd>When a pattern starts with a trie-able alternation and there aren't better optimisations available, the regex engine will use Aho-Corasick matching to find the start point. (Yves Orton)</dd>
</dl> <h2>Installation and Configuration Improvements</h2> <h3>Configuration improvements</h3>
<dl> 
<dt>&quot;-Dusesitecustomize&quot;</dt> 
<dd>Run-time customization of @INC can be enabled by passing the &quot;-Dusesitecustomize&quot; flag to Configure. When enabled, this will make perl run <i>$sitelibexp</i><i>/sitecustomize.pl</i> before anything else. This script can then be set up to add additional entries to @INC.</dd> 
<dt>Relocatable installations</dt> 
<dd>There is now Configure support for creating a relocatable perl tree. If you Configure with &quot;-Duserelocatableinc&quot;, then the paths in @INC (and everything else in %Config) can be optionally located via the path of the perl executable. <p>That means that, if the string &quot;.../&quot; is found at the start of any path, it's substituted with the directory of $^X. So, the relocation can be configured on a per-directory basis, although the default with &quot;-Duserelocatableinc&quot; is that everything is relocated. The initial install is done to the original configured prefix.</p> </dd> 
<dt><b>strlcat()</b> and <b>strlcpy()</b></dt> 
<dd>The configuration process now detects whether <b>strlcat()</b> and <b>strlcpy()</b> are available. When they are not available, perl's own version is used (from Russ Allbery's public domain implementation). Various places in the perl interpreter now use them. (Steve Peters)</dd> 
<dt>&quot;d_pseudofork&quot; and &quot;d_printf_format_null&quot;</dt> 
<dd>A new configuration variable, available as $Config{d_pseudofork} in the Config module, has been added, to distinguish real <b>fork()</b> support from fake pseudofork used on Windows platforms. <p>A new configuration variable, &quot;d_printf_format_null&quot;, has been added, to see if printf-like formats are allowed to be NULL.</p> </dd> 
<dt>Configure help</dt> 
<dd>&quot;Configure -h&quot; has been extended with the most commonly used options.</dd>
</dl> <h3>Compilation improvements</h3>
<dl> 
<dt>Parallel build</dt> 
<dd>Parallel makes should work properly now, although there may still be problems if &quot;make test&quot; is instructed to run in parallel.</dd> 
<dt>Borland's compilers support</dt> 
<dd>Building with Borland's compilers on Win32 should work more smoothly. In particular Steve Hay has worked to side step many warnings emitted by their compilers and at least one C compiler internal error.</dd> 
<dt>Static build on Windows</dt> 
<dd>Perl extensions on Windows now can be statically built into the Perl DLL. <p>Also, it's now possible to build a &quot;perl-static.exe&quot; that doesn't depend on the Perl DLL on Win32. See the Win32 makefiles for details. (Vadim Konovalov)</p> </dd> 
<dt>ppport.h files</dt> 
<dd>All <i>ppport.h</i> files in the XS modules bundled with perl are now autogenerated at build time. (Marcus Holland-Moritz)</dd> 
<dt>C++ compatibility</dt> 
<dd>Efforts have been made to make perl and the core XS modules compilable with various C++ compilers (although the situation is not perfect with some of the compilers on some of the platforms tested.)</dd> 
<dt>Support for Microsoft 64-bit compiler</dt> 
<dd>Support for building perl with Microsoft's 64-bit compiler has been improved. (ActiveState)</dd> 
<dt>Visual C++</dt> 
<dd>Perl can now be compiled with Microsoft Visual C++ 2005 (and 2008 Beta 2).</dd> 
<dt>Win32 builds</dt> 
<dd>All win32 builds (MS-Win, WinCE) have been merged and cleaned up.</dd>
</dl> <h3>Installation improvements</h3>
<dl> 
<dt>Module auxiliary files</dt> 
<dd>README files and changelogs for CPAN modules bundled with perl are no longer installed.</dd>
</dl> <h3>New Or Improved Platforms</h3>
<p>Perl has been reported to work on Symbian OS. See perlsymbian for more information.</p>
<p>Many improvements have been made towards making Perl work correctly on z/OS.</p>
<p>Perl has been reported to work on DragonFlyBSD and MidnightBSD.</p>
<p>Perl has also been reported to work on NexentaOS ( http://www.gnusolaris.org/ ).</p>
<p>The VMS port has been improved. See perlvms.</p>
<p>Support for Cray XT4 Catamount/Qk has been added. See <i>hints/catamount.sh</i> in the source code distribution for more information.</p>
<p>Vendor patches have been merged for RedHat and Gentoo.</p>
<p><b>DynaLoader::dl_unload_file()</b> now works on Windows.</p> <h2>Selected Bug Fixes</h2>
<dl> 
<dt>strictures in regexp-eval blocks</dt> 
<dd>&quot;strict&quot; wasn't in effect in regexp-eval blocks (&quot;/(?{...})/&quot;).</dd> 
<dt>Calling <b>CORE::require()</b></dt> 
<dd><b>CORE::require()</b> and <b>CORE::do()</b> were always parsed as <b>require()</b> and <b>do()</b> when they were overridden. This is now fixed.</dd> 
<dt>Subscripts of slices</dt> 
<dd>You can now use a non-arrowed form for chained subscripts after a list slice, like in:  <pre>    ({foo =&gt; &quot;bar&quot;})[0]{foo}
    </pre> <p>This used to be a syntax error; a &quot;-&gt;&quot; was required.</p> </dd> 
<dt>&quot;no warnings 'category'&quot; works correctly with -w</dt> 
<dd>Previously when running with warnings enabled globally via &quot;-w&quot;, selective disabling of specific warning categories would actually turn off all warnings. This is now fixed; now &quot;no warnings 'io';&quot; will only turn off warnings in the &quot;io&quot; class. Previously it would erroneously turn off all warnings.</dd> 
<dt>threads improvements</dt> 
<dd>Several memory leaks in ithreads were closed. Also, ithreads were made less memory-intensive. <p>&quot;threads&quot; is now a dual-life module, also available on CPAN. It has been expanded in many ways. A <b>kill()</b> method is available for thread signalling. One can get thread status, or the list of running or joinable threads.</p> <p>A new &quot;threads-&gt;exit()&quot; method is used to exit from the application (this is the default for the main thread) or from the current thread only (this is the default for all other threads). On the other hand, the <b>exit()</b> built-in now always causes the whole application to terminate. (Jerry D. Hedden)</p> </dd> 
<dt><b>chr()</b> and negative values</dt> 
<dd><b>chr()</b> on a negative value now gives &quot;\x{FFFD}&quot;, the Unicode replacement character, unless when the &quot;bytes&quot; pragma is in effect, where the low eight bits of the value are used.</dd> 
<dt>PERL5SHELL and tainting</dt> 
<dd>On Windows, the PERL5SHELL environment variable is now checked for taintedness. (Rafael Garcia-Suarez)</dd> 
<dt>Using *FILE{IO}</dt> 
<dd>stat() and &quot;-X&quot; filetests now treat *FILE{IO} filehandles like *FILE filehandles. (Steve Peters)</dd> 
<dt>Overloading and reblessing</dt> 
<dd>Overloading now works when references are reblessed into another class. Internally, this has been implemented by moving the flag for &quot;overloading&quot; from the reference to the referent, which logically is where it should always have been. (Nicholas Clark)</dd> 
<dt>Overloading and UTF-8</dt> 
<dd>A few bugs related to UTF-8 handling with objects that have stringification overloaded have been fixed. (Nicholas Clark)</dd> 
<dt>eval memory leaks fixed</dt> 
<dd>Traditionally, &quot;eval 'syntax error'&quot; has leaked badly. Many (but not all) of these leaks have now been eliminated or reduced. (Dave Mitchell)</dd> 
<dt>Random device on Windows</dt> 
<dd>In previous versions, perl would read the file <i>/dev/urandom</i> if it existed when seeding its random number generator. That file is unlikely to exist on Windows, and if it did would probably not contain appropriate data, so perl no longer tries to read it on Windows. (Alex Davies)</dd> 
<dt>PERLIO_DEBUG</dt> 
<dd>The &quot;PERLIO_DEBUG&quot; environment variable no longer has any effect for setuid scripts and for scripts run with <b>-T</b>. <p>Moreover, with a thread-enabled perl, using &quot;PERLIO_DEBUG&quot; could lead to an internal buffer overflow. This has been fixed.</p> </dd> 
<dt>PerlIO::scalar and read-only scalars</dt> 
<dd>PerlIO::scalar will now prevent writing to read-only scalars. Moreover, <b>seek()</b> is now supported with PerlIO::scalar-based filehandles, the underlying string being zero-filled as needed. (Rafael, Jarkko Hietaniemi)</dd> 
<dt><b>study()</b> and UTF-8</dt> 
<dd><b>study()</b> never worked for UTF-8 strings, but could lead to false results. It's now a no-op on UTF-8 data. (Yves Orton)</dd> 
<dt>Critical signals</dt> 
<dd>The signals SIGILL, SIGBUS and SIGSEGV are now always delivered in an &quot;unsafe&quot; manner (contrary to other signals, that are deferred until the perl interpreter reaches a reasonably stable state; see &quot;Deferred Signals (Safe Signals)&quot; in perlipc). (Rafael)</dd> 
<dt>@INC-hook fix</dt> 
<dd>When a module or a file is loaded through an @INC-hook, and when this hook has set a filename entry in %INC, __FILE__ is now set for this module accordingly to the contents of that %INC entry. (Rafael)</dd> 
<dt>&quot;-t&quot; switch fix</dt> 
<dd>The &quot;-w&quot; and &quot;-t&quot; switches can now be used together without messing up which categories of warnings are activated. (Rafael)</dd> 
<dt>Duping UTF-8 filehandles</dt> 
<dd>Duping a filehandle which has the &quot;:utf8&quot; PerlIO layer set will now properly carry that layer on the duped filehandle. (Rafael)</dd> 
<dt>Localisation of hash elements</dt> 
<dd>Localizing a hash element whose key was given as a variable didn't work correctly if the variable was changed while the <b>local()</b> was in effect (as in &quot;local $h{$x}; ++$x&quot;). (Bo Lindbergh)</dd>
</dl> <h2>New or Changed Diagnostics</h2>
<dl> 
<dt>Use of uninitialized value</dt> 
<dd>Perl will now try to tell you the name of the variable (if any) that was undefined.</dd> 
<dt>Deprecated use of <b>my()</b> in false conditional</dt> 
<dd>A new deprecation warning, <i>Deprecated use of </i><b><i>my()</i></b><i> in false conditional</i>, has been added, to warn against the use of the dubious and deprecated construct  <pre>    my $x if 0;
    </pre> <p>See perldiag. Use &quot;state&quot; variables instead.</p> </dd> 
<dt>!=~ should be !~</dt> 
<dd>A new warning, &quot;!=~ should be !~&quot;, is emitted to prevent this misspelling of the non-matching operator.</dd> 
<dt>Newline in left-justified string</dt> 
<dd>The warning <i>Newline in left-justified string</i> has been removed.</dd> 
<dt>Too late for &quot;-T&quot; option</dt> 
<dd>The error <i>Too late for &quot;-T&quot; option</i> has been reformulated to be more descriptive.</dd> 
<dt>&quot;%s&quot; variable %s masks earlier declaration</dt> 
<dd>This warning is now emitted in more consistent cases; in short, when one of the declarations involved is a &quot;my&quot; variable:  <pre>    my $x;   my $x;     # warns
    my $x;  our $x;     # warns
    our $x;  my $x;     # warns
    </pre> <p>On the other hand, the following:</p>  <pre>    our $x; our $x;
    </pre> <p>now gives a &quot;&quot;our&quot; variable %s redeclared&quot; warning.</p> </dd> 
<dt><b>readdir()</b>/<b>closedir()</b>/etc. attempted on invalid dirhandle</dt> 
<dd>These new warnings are now emitted when a dirhandle is used but is either closed or not really a dirhandle.</dd> 
<dt>Opening dirhandle/filehandle %s also as a file/directory</dt> 
<dd>Two deprecation warnings have been added: (Rafael)  <pre>    Opening dirhandle %s also as a file
    Opening filehandle %s also as a directory
    </pre> </dd> 
<dt>Use of -P is deprecated</dt> 
<dd>Perl's command-line switch &quot;-P&quot; is now deprecated.</dd> 
<dt>v-string in use/require is non-portable</dt> 
<dd>Perl will warn you against potential backwards compatibility problems with the &quot;use VERSION&quot; syntax.</dd> 
<dt>perl -V</dt> 
<dd>&quot;perl -V&quot; has several improvements, making it more useable from shell scripts to get the value of configuration variables. See perlrun for details.</dd>
</dl> <h2>Changed Internals</h2>
<p>In general, the source code of perl has been refactored, tidied up, and optimized in many places. Also, memory management and allocation has been improved in several points.</p>
<p>When compiling the perl core with gcc, as many gcc warning flags are turned on as is possible on the platform. (This quest for cleanliness doesn't extend to XS code because we cannot guarantee the tidiness of code we didn't write.) Similar strictness flags have been added or tightened for various other C compilers.</p> <h3>Reordering of SVt_* constants</h3>
<p>The relative ordering of constants that define the various types of &quot;SV&quot; have changed; in particular, &quot;SVt_PVGV&quot; has been moved before &quot;SVt_PVLV&quot;, &quot;SVt_PVAV&quot;, &quot;SVt_PVHV&quot; and &quot;SVt_PVCV&quot;. This is unlikely to make any difference unless you have code that explicitly makes assumptions about that ordering. (The inheritance hierarchy of &quot;B::*&quot; objects has been changed to reflect this.)</p> <h3>Elimination of SVt_PVBM</h3>
<p>Related to this, the internal type &quot;SVt_PVBM&quot; has been removed. This dedicated type of &quot;SV&quot; was used by the &quot;index&quot; operator and parts of the regexp engine to facilitate fast Boyer-Moore matches. Its use internally has been replaced by &quot;SV&quot;s of type &quot;SVt_PVGV&quot;.</p> <h3>New type SVt_BIND</h3>
<p>A new type &quot;SVt_BIND&quot; has been added, in readiness for the project to implement Perl 6 on 5. There deliberately is no implementation yet, and they cannot yet be created or destroyed.</p> <h3>Removal of CPP symbols</h3>
<p>The C preprocessor symbols &quot;PERL_PM_APIVERSION&quot; and &quot;PERL_XS_APIVERSION&quot;, which were supposed to give the version number of the oldest perl binary-compatible (resp. source-compatible) with the present one, were not used, and sometimes had misleading values. They have been removed.</p> <h3>Less space is used by ops</h3>
<p>The &quot;BASEOP&quot; structure now uses less space. The &quot;op_seq&quot; field has been removed and replaced by a single bit bit-field &quot;op_opt&quot;. &quot;op_type&quot; is now 9 bits long. (Consequently, the &quot;B::OP&quot; class doesn't provide an &quot;seq&quot; method anymore.)</p> <h3>New parser</h3>
<p>perl's parser is now generated by bison (it used to be generated by byacc.) As a result, it seems to be a bit more robust.</p>
<p>Also, Dave Mitchell improved the lexer debugging output under &quot;-DT&quot;.</p> <h3>Use of &quot;const&quot;</h3>
<p>Andy Lester supplied many improvements to determine which function parameters and local variables could actually be declared &quot;const&quot; to the C compiler. Steve Peters provided new *_set macros and reworked the core to use these rather than assigning to macros in LVALUE context.</p> <h3>Mathoms</h3>
<p>A new file, <i>mathoms.c</i>, has been added. It contains functions that are no longer used in the perl core, but that remain available for binary or source compatibility reasons. However, those functions will not be compiled in if you add &quot;-DNO_MATHOMS&quot; in the compiler flags.</p> <h3>&quot;AvFLAGS&quot; has been removed</h3>
<p>The &quot;AvFLAGS&quot; macro has been removed.</p> <h3>&quot;av_*&quot; changes</h3>
<p>The &quot;av_*()&quot; functions, used to manipulate arrays, no longer accept null &quot;AV*&quot; parameters.</p> <h3>$^H and %^H</h3>
<p>The implementation of the special variables $^H and %^H has changed, to allow implementing lexical pragmas in pure Perl.</p> <h3>B:: modules inheritance changed</h3>
<p>The inheritance hierarchy of &quot;B::&quot; modules has changed; &quot;B::NV&quot; now inherits from &quot;B::SV&quot; (it used to inherit from &quot;B::IV&quot;).</p> <h3>Anonymous hash and array constructors</h3>
<p>The anonymous hash and array constructors now take 1 op in the optree instead of 3, now that pp_anonhash and pp_anonlist return a reference to a hash/array when the op is flagged with OPf_SPECIAL. (Nicholas Clark)</p> <h2>Known Problems</h2>
<p>There's still a remaining problem in the implementation of the lexical $_: it doesn't work inside &quot;/(?{...})/&quot; blocks. (See the TODO test in <i>t/op/mydef.t</i>.)</p>
<p>Stacked filetest operators won't work when the &quot;filetest&quot; pragma is in effect, because they rely on the <b>stat()</b> buffer &quot;_&quot; being populated, and filetest bypasses <b>stat()</b>.</p> <h3>UTF-8 problems</h3>
<p>The handling of Unicode still is unclean in several places, where it's dependent on whether a string is internally flagged as UTF-8. This will be made more consistent in perl 5.12, but that won't be possible without a certain amount of backwards incompatibility.</p> <h2>Platform Specific Problems</h2>
<p>When compiled with g++ and thread support on Linux, it's reported that the $! stops working correctly. This is related to the fact that the glibc provides two <b><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></b>(3) implementation, and perl selects the wrong one.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/rt3/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file and the perl590delta to perl595delta man pages for exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
