---

title: "perlhacktips(1)"
name: "perlhacktips"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlhacktips/"
description: "perlhacktips – Tips for Perl core C code hacking"
---

<p>perlhacktips – Tips for Perl core C code hacking</p> <h2>DESCRIPTION</h2>
<p>This document will help you learn the best way to go about hacking on the Perl core C code. It covers common problems, debugging, profiling, and more.</p>
<p>If you haven't read perlhack and perlhacktut yet, you might want to do that first.</p> <h2>COMMON PROBLEMS</h2>
<p>Perl source now permits some specific C99 features which we know are supported by all platforms, but mostly plays by ANSI C89 rules. You don't care about some particular platform having broken Perl? I hear there is still a strong demand for J2EE programmers.</p> <h3>Perl environment problems</h3>
<ul> <li>Not compiling with threading <p>Compiling with threading (-Duseithreads) completely rewrites the function prototypes of Perl. You better try your changes with that. Related to this is the difference between &quot;Perl_-less&quot; and &quot;Perl_-ly&quot; APIs, for example:</p>  <pre>  Perl_sv_setiv(aTHX_ ...);
  sv_setiv(...);
    </pre> <p>The first one explicitly passes in the context, which is needed for e.g. threaded builds. The second one does that implicitly; do not get them mixed. If you are not passing in a aTHX_, you will need to do a dTHX as the first thing in the function.</p> <p>See &quot;How multiple interpreters and concurrency are supported&quot; in perlguts for further discussion about context.</p> </li> <li>Not compiling with -DDEBUGGING <p>The DEBUGGING define exposes more code to the compiler, therefore more ways for things to go wrong. You should try it.</p> </li> <li>Introducing (non-read-only) globals <p>Do not introduce any modifiable globals, truly global or file static. They are bad form and complicate multithreading and other forms of concurrency. The right way is to introduce them as new interpreter variables, see <i>intrpvar.h</i> (at the very end for binary compatibility).</p> <p>Introducing read-only (const) globals is okay, as long as you verify with e.g. &quot;nm libperl.a|egrep -v ' [TURtr] '&quot; (if your &quot;nm&quot; has BSD-style output) that the data you added really is read-only. (If it is, it shouldn't show up in the output of that command.)</p> <p>If you want to have static strings, make them constant:</p>  <pre>  static const char etc[] = &quot;...&quot;;
    </pre> <p>If you want to have arrays of constant strings, note carefully the right combination of &quot;const&quot;s:</p>  <pre>    static const char * const yippee[] =
        {&quot;hi&quot;, &quot;ho&quot;, &quot;silver&quot;};
    </pre> </li> <li>Not exporting your new function <p>Some platforms (Win32, AIX, VMS, OS/2, to name a few) require any function that is part of the public API (the shared Perl library) to be explicitly marked as exported. See the discussion about <i>embed.pl</i> in perlguts.</p> </li> <li>Exporting your new function <p>The new shiny result of either genuine new functionality or your arduous refactoring is now ready and correctly exported. So what could possibly go wrong?</p> <p>Maybe simply that your function did not need to be exported in the first place. Perl has a long and not so glorious history of exporting functions that it should not have.</p> <p>If the function is used only inside one source code file, make it static. See the discussion about <i>embed.pl</i> in perlguts.</p> <p>If the function is used across several files, but intended only for Perl's internal use (and this should be the common case), do not export it to the public API. See the discussion about <i>embed.pl</i> in perlguts.</p> </li>
</ul> <h3>C99</h3>
<p>Starting from 5.35.5 we now permit some C99 features in the core C source. However, code in dual life extensions still needs to be C89 only, because it needs to compile against earlier version of Perl running on older platforms. Also note that our headers need to also be valid as C++, because XS extensions written in C++ need to include them, hence <i>member structure initialisers</i> can't be used in headers.</p>
<p>C99 support is still far from complete on all platforms we currently support. As a baseline we can only assume C89 semantics with the specific C99 features described below, which we've verified work everywhere. It's fine to probe for additional C99 features and use them where available, providing there is also a fallback for compilers that don't support the feature. For example, we use C11 thread local storage when available, but fall back to POSIX thread specific APIs otherwise.</p>
<p>Code can use (and rely on) the following C99 features being present</p>
<ul> <li>mixed declarations and code</li> <li>64 bit integer types <p>For consistency with the existing source code, use the typedefs &quot;I64&quot; and &quot;U64&quot;, instead of using &quot;long long&quot; and &quot;unsigned long long&quot; directly.</p> </li> <li>variadic macros  <pre>    void greet(char *file, unsigned int line, char *format, ...);
    #define logged_greet(...) greet(__FILE__, __LINE__, __VA_ARGS__);
    </pre> <p>Note that &quot;__VA_OPT__&quot; is standardized as of C23 and C++20. Before that it was a gcc extension.</p> </li> <li>declarations in for loops  <pre>    for (const char *p = message; *p; ++p) {
        putchar(*p);
    }
    </pre> </li> <li>member structure initialisers <p>But not in headers, as support was only added to C++ relatively recently.</p> <p>Hence this is fine in C and XS code, but not headers:</p>  <pre>    struct message {
        char *action;
        char *target;
    };
    struct message mcguffin = {
        .target = &quot;member structure initialisers&quot;,
        .action = &quot;Built&quot;
     };
    </pre> <p>You cannot use the similar syntax for compound literals, since we also build perl using C++ compilers:</p>  <pre>    /* this is fine */
    struct message m = {
        .target = &quot;some target&quot;,
        .action = &quot;some action&quot;
    };
    /* this is not valid in C++ */
    m = (struct message){
        .target = &quot;some target&quot;,
        .action = &quot;some action&quot;
    };
    </pre> <p>While structure designators are usable, the related array designators are not, since they aren't supported by C++ at all.</p> </li> <li>flexible array members <p>This is standards conformant:</p>  <pre>    struct greeting {
        unsigned int len;
        char message[];
    };
    </pre> <p>However, the source code already uses the &quot;unwarranted chumminess with the compiler&quot; hack in many places:</p>  <pre>    struct greeting {
        unsigned int len;
        char message[1];
    };
    </pre> <p>Strictly it <b>is</b> undefined behaviour accessing beyond &quot;message[0]&quot;, but this has been a commonly used hack since K&amp;R times, and using it hasn't been a practical issue anywhere (in the perl source or any other common C code). Hence it's unclear what we would gain from actively changing to the C99 approach.</p> </li> <li>&quot;//&quot; comments <p>All compilers we tested support their use. Not all humans we tested support their use.</p> </li> <li>booleans <p>You can use &quot;bool&quot;, &quot;true&quot;, and &quot;false&quot; as provided by &quot;&lt;stdbool.h&gt;&quot; (or natively in C++).</p> </li>
</ul>
<p>Code explicitly should not use any other C99 features. For example</p>
<ul> <li>variable length arrays <p>Not supported by <b>any</b> MSVC, and this is not going to change.</p> <p>Even &quot;variable&quot; length arrays where the variable is a constant expression are syntax errors under MSVC.</p> </li> <li>C99 types in &quot;&lt;stdint.h&gt;&quot; <p>Use &quot;PERL_INT_FAST8_T&quot; etc as defined in <i>handy.h</i></p> </li> <li>C99 format strings in &quot;&lt;inttypes.h&gt;&quot; <p>&quot;snprintf&quot; in the VMS libc only added support for &quot;PRIdN&quot; etc very recently, meaning that there are live supported installations without this, or formats such as %zu.</p> <p>(perl's &quot;sv_catpvf&quot; etc use parser code in <i>sv.c</i>, which supports the &quot;z&quot; modifier, along with perl-specific formats such as &quot;SVf&quot;.)</p> </li>
</ul>
<p>If you want to use a C99 feature not listed above then you need to do one of</p>
<ul> <li>Probe for it in <i>Configure</i>, set a variable in <i>config.sh</i>, and add fallback logic in the headers for platforms which don't have it.</li> <li>Write test code and verify that it works on platforms we need to support, before relying on it unconditionally.</li>
</ul>
<p>Likely you want to repeat the same plan as we used to get the current C99 feature set. See the message at &lt;https://markmail.org/thread/odr4fjrn72u2fkpz&gt; for the C99 probes we used before. Note that the two most &quot;fussy&quot; compilers appear to be MSVC and the vendor compiler on VMS. To date all the *nix compilers have been far more flexible in what they support.</p>
<p>On *nix platforms, <i>Configure</i> attempts to set compiler flags appropriately. All vendor compilers that we tested defaulted to C99 (or C11) support. However, older versions of gcc default to C89, or permit <i>most</i> C99 (with warnings), but forbid <i>declarations in for loops</i> unless &quot;-std=gnu99&quot; is added. The alternative &quot;-std=c99&quot; <b>might</b> seem better, but using it on some platforms can prevent &quot;&lt;unistd.h&gt;&quot; declaring some prototypes being declared, which breaks the build. gcc's &quot;-ansi&quot; flag implies &quot;-std=c89&quot; so we can no longer set that, hence the Configure option &quot;-gccansipedantic&quot; now only adds &quot;-pedantic&quot;.</p>
<p>The Perl core source code files (the ones at the top level of the source code distribution) are automatically compiled with as many as possible of the &quot;-std=gnu99&quot;, &quot;-pedantic&quot;, and a selection of &quot;-W&quot; flags (see cflags.SH). Files in <i>ext/</i> <i>dist/</i> <i>cpan/</i> etc are compiled with the same flags as the installed perl would use to compile XS extensions.</p>
<p>Basically, it's safe to assume that <i>Configure</i> and <i>cflags.SH</i> have picked the best combination of flags for the version of gcc on the platform, and attempting to add more flags related to enforcing a C dialect will cause problems either locally, or on other systems that the code is shipped to.</p>
<p>We believe that the C99 support in gcc 3.1 is good enough for us, but we don't have a 19 year old gcc handy to check this :-) If you have ancient vendor compilers that don't default to C99, the flags you might want to try are</p>
<dl> 
<dt>AIX</dt> 
<dd>&quot;-qlanglvl=stdc99&quot;</dd> 
<dt>HP/UX</dt> 
<dd>&quot;-AC99&quot;</dd> 
<dt>Solaris</dt> 
<dd>&quot;-xc99&quot;</dd>
</dl> <h3>Symbol Names and Namespace Pollution</h3>
<p><i>Choosing legal symbol names</i></p>
<p>C reserves for its implementation any symbol whose name begins with an underscore followed immediately by either an uppercase letter &quot;[A-Z]&quot; or another underscore. C++ further reserves any symbol containing two consecutive underscores, and further reserves in the global name space any symbol beginning with an underscore, not just ones followed by a capital. We care about C++ because header files (<i>*.h</i>) need to be compilable by it, and some people do all their development using a C++ compiler.</p>
<p>The consequences of failing to do this are probably none. Unless you stumble on a name that the implementation uses, things will work. Indeed, the perl core has more than a few instances of using implementation-reserved symbols. (These are gradually being changed.) But your code might stop working any time that the implementation decides to use a name you already had chosen, potentially many years before.</p>
<p>It's best then to:</p>
<dl> 
<dt><b>Don't begin a file-level symbol name with an underscore</b>; (<i>e.g.</i>, don't use: &quot;_FOOBAR&quot;)</dt> 
<dd>It is fine to have a symbol in a function or block like &quot;_ref&quot;, beginning with an underscore followed by a lowercase letter.</dd> 
<dt><b>Don't use two consecutive underscores in a symbol name</b>; (<i>e.g.</i>, don't use &quot;FOO__BAR&quot;)</dt> 

</dl>
<p>POSIX also reserves many symbols. See Section 2.2.2 in &lt;https://pubs.opengroup.org/onlinepubs/9699919799/functions/V2_chap02.html&gt;. Perl also has conflicts with that.</p>
<p>Perl reserves for its use any symbol beginning with &quot;Perl&quot;, &quot;perl&quot;, or &quot;PL_&quot;. Any time you introduce a macro into a header file that doesn't follow that convention, you are creating the possibility of a namespace clash with an existing XS module, unless you restrict it by, say,</p>

<pre> #ifdef PERL_CORE
 #  define my_symbol
 #endif
</pre>
<p>There are many symbols in header files that aren't of this form, and which are accessible from XS namespace, intentionally or not, just about anything in <i>config.h</i>, for example.</p>
<p>Having to use one of these prefixes detracts from the readability of the code, and hasn't been an actual issue for non-trivial names. Things like perl defining its own &quot;MAX&quot; macro have been problematic, but they were quickly discovered, and a &quot;#ifdef PERL_CORE&quot; guard added.</p>
<p>So there's no rule imposed about using such symbols, just be aware of the issues.</p>
<p><i>Choosing good symbol names</i></p>
<p>Ideally, a symbol name should correctly and precisely describe its intended purpose. But there is a tension between that and getting names that are overly long and hence awkward to type and read. Metaphors could be helpful (a poetic name), but those tend to be culturally specific, and may not translate for someone whose native language isn't English, or even comes from a different cultural background. Besides, the talent of writing poetry seems to be rare in programmers.</p>
<p>Certain symbol names don't reflect their purpose, but are nonetheless fine to use because of long-standing conventions. These often originated in the field of Mathematics, where &quot;i&quot; and &quot;j&quot; are frequently used as subscripts, and &quot;n&quot; as a population count. Since at least the 1950's, computer programs have used &quot;i&quot;, <i>etc.</i> as loop variables.</p>
<p>Our guidance is to choose a name that reasonably describes the purpose, and to comment its declaration more precisely.</p>
<p>One certainly shouldn't use misleading nor ambiguous names. &quot;last_foo&quot; could mean either the final &quot;foo&quot; or the previous &quot;foo&quot;, and so could be confusing to the reader, or even to the writer coming back to the code after a few months of working on something else. Sometimes the programmer has a particular line of thought in mind, and it doesn't occur to them that ambiguity is present.</p>
<p>There are probably still many off-by-1 bugs around because the name &quot;&quot;av_len&quot;&quot; in perlapi doesn't correspond to what other <i>-len</i> constructs mean, such as &quot;&quot;sv_len&quot;&quot; in perlapi. Awkward (and controversial) synonyms were created to use instead that conveyed its true meaning (&quot;&quot;av_top_index&quot;&quot; in perlapi). Eventually, though, someone had the better idea to create a new name to signify what most people think &quot;-len&quot; signifies. So &quot;&quot;av_count&quot;&quot; in perlapi was born. And we wish it had been thought up much earlier.</p> <h3>Writing safer macros</h3>
<p>Macros are used extensively in the Perl core for such things as hiding internal details from the caller, so that it doesn't have to be concerned about them. For example, most lines of code don't need to know if they are running on a threaded versus unthreaded perl. That detail is automatically mostly hidden.</p>
<p>It is often better to use an inline function instead of a macro. They are immune to name collisions with the caller, and don't magnify problems when called with parameters that are expressions with side effects. There was a time when one might choose a macro over an inline function because compiler support for inline functions was quite limited. Some only would actually only inline the first two or three encountered in a compilation. But those days are long gone, and inline functions are fully supported in modern compilers.</p>
<p>Nevertheless, there are situations where a function won't do, and a macro is required. One example is when a parameter can be any of several types. A function has to be declared with a single explicit parameter type, so a macro may be called for.</p>
<p>Or maybe the code involved is so trivial that a function would be just complicating overkill, such as when the macro simply creates a mnemonic name for some constant value.</p>
<p>If you do choose to use a non-trivial macro, be aware that there are several avoidable pitfalls that can occur. Keep in mind that a macro is expanded within the lexical context of each place in the source it is called. If you have a token &quot;foo&quot; in the macro and the source happens also to have &quot;foo&quot;, the meaning of the macro's &quot;foo&quot; will become that of the caller's. Sometimes that is exactly the behavior you want, but be aware that this tends to be confusing later on. It effectively turns &quot;foo&quot; into a reserved word for any code that calls the macro, and this fact is usually not documented nor considered. It is safer to pass &quot;foo&quot; as a parameter, so that &quot;foo&quot; remains freely available to the caller and the macro interface is explicitly specified.</p>
<p>Worse is when the equivalence between the two &quot;foo&quot;'s is coincidental. Suppose for example, that the macro declares a variable</p>

<pre> int foo
</pre>
<p>That works fine as long as the caller doesn't define the string &quot;foo&quot; in some way. And it might not be until years later that someone comes along with an instance where &quot;foo&quot; is used. For example a future caller could do this:</p>

<pre> #define foo  bar
</pre>
<p>Then that declaration of &quot;foo&quot; in the macro suddenly becomes</p>

<pre> int bar
</pre>
<p>That could mean that something completely different happens than intended. It is hard to debug; the macro and call may not even be in the same file, so it would require some digging and gnashing of teeth to figure out.</p>
<p>Therefore, if a macro does use variables, their names should be such that it is very unlikely that they would collide with any caller, now or forever. One way to do that, now being used in the perl source, is to include the name of the macro itself as part of the name of each variable in the macro. Suppose the macro is named &quot;SvPV&quot; Then we could have</p>

<pre> int foo_svpv_ = 0;
</pre>
<p>This is harder to read than plain &quot;foo&quot;, but it is pretty much guaranteed that a caller will never naively use &quot;foo_svpv_&quot; (and run into problems). (The lowercasing makes it clearer that this is a variable, but assumes that there won't be two elements whose names differ only in the case of their letters.) The trailing underscore makes it even more unlikely to clash, as those, by convention, signify a private variable name. (See &quot;Choosing legal symbol names&quot; for restrictions on what names you can use.)</p>
<p>This kind of name collision doesn't happen with the macro's formal parameters, so they don't need to have complicated names. But there are pitfalls when a parameter is an expression, or has some Perl magic attached. When calling a function, C will evaluate the parameter once, and pass the result to the function. But when calling a macro, the parameter is copied as-is by the C preprocessor to each instance inside the macro. This means that when evaluating a parameter having side effects, the function and macro results differ. This is particularly fraught when a parameter has overload magic, say it is a tied variable that reads the next line in a file upon each evaluation. Having it read multiple lines per call is probably not what the caller intended. If a macro refers to a potentially overloadable parameter more than once, it should first make a copy and then use that copy the rest of the time. There are macros in the perl core that violate this, but are gradually being converted, usually by changing to use inline functions instead.</p>
<p>Above we said &quot;first make a copy&quot;. In a macro, that is easier said than done, because macros are normally expressions, and declarations aren't allowed in expressions. But the &quot;STMT_START&quot; .. &quot;STMT_END&quot; construct, described in perlapi, allows you to have declarations in most contexts, as long as you don't need a return value. If you do need a value returned, you can make the interface such that a pointer is passed to the construct, which then stores its result there. (Or you can use GCC brace groups. But these require a fallback if the code will ever get executed on a platform that lacks this non-standard extension to C. And that fallback would be another code path, which can get out-of-sync with the brace group one, so doing this isn't advisable.) In situations where there's no other way, Perl does furnish &quot;&quot;PL_Sv&quot;&quot; in perlintern and &quot;&quot;PL_na&quot;&quot; in perlapi to use (with a slight performance penalty) for some such common cases. But beware that a call chain involving multiple macros using them will zap the other's use. These have been very difficult to debug.</p>
<p>For a concrete example of these pitfalls in action, see &lt;https://perlmonks.org/?node_id=11144355&gt;.</p> <h3>Portability problems</h3>
<p>The following are common causes of compilation and/or execution failures, not specific to Perl as such. The C FAQ is good bedtime reading. Please test your changes with as many C compilers and platforms as possible; we will, anyway, and it's nice to save oneself from public embarrassment.</p>
<p>Also study perlport carefully to avoid any bad assumptions about the operating system, filesystems, character set, and so forth.</p>
<p>Do not assume an operating system indicates a certain compiler.</p>
<ul> <li>Casting pointers to integers or casting integers to pointers  <pre>    void castaway(U8* p)
    {
      IV i = p;
    </pre> <p>or</p>  <pre>    void castaway(U8* p)
    {
      IV i = (IV)p;
    </pre> <p>Both are bad, and broken, and unportable. Use the <b>PTR2IV()</b> macro that does it right. (Likewise, there are <b>PTR2UV()</b>, <b>PTR2NV()</b>, <b>INT2PTR()</b>, and <b>NUM2PTR()</b>.)</p> </li> <li>Casting between function pointers and data pointers <p>Technically speaking casting between function pointers and data pointers is unportable and undefined, but practically speaking it seems to work, but you should use the <b>FPTR2DPTR()</b> and <b>DPTR2FPTR()</b> macros. Sometimes you can also play games with unions.</p> </li> <li>Assuming &quot;sizeof(int) == sizeof(long)&quot; <p>There are platforms where longs are 64 bits, and platforms where ints are 64 bits, and while we are out to shock you, even platforms where shorts are 64 bits. This is all legal according to the C standard. (In other words, &quot;long long&quot; is not a portable way to specify 64 bits, and &quot;long long&quot; is not even guaranteed to be any wider than &quot;long&quot;.)</p> <p>Instead, use the definitions &quot;IV&quot;, &quot;UV&quot;, &quot;IVSIZE&quot;, &quot;I32SIZE&quot;, and so forth. Avoid things like &quot;I32&quot; because they are <b>not</b> guaranteed to be <i>exactly</i> 32 bits (they are <i>at least</i> 32 bits), nor are they guaranteed to be &quot;int&quot; or &quot;long&quot;. If you explicitly need 64-bit variables, use &quot;I64&quot; and &quot;U64&quot;.</p> </li> <li>Assuming one can dereference any type of pointer for any type of data  <pre>  char *p = ...;
  long pony = *(long *)p;    /* BAD */
    </pre> <p>Many platforms, quite rightly so, will give you a core dump instead of a pony if the p happens not to be correctly aligned.</p> </li> <li>Lvalue casts  <pre>  (int)*p = ...;    /* BAD */
    </pre> <p>Simply not portable. Get your lvalue to be of the right type, or maybe use temporary variables, or dirty tricks with unions.</p> </li> <li>Assume <b>anything</b> about structs (especially the ones you don't control, like the ones coming from the system headers)</li>
</ul> <ul> <li>That a certain field exists in a struct</li> <li>That no other fields exist besides the ones you know of</li> <li>That a field is of certain signedness, sizeof, or type</li> <li>That the fields are in a certain order</li>
</ul> <dl> 
<dt>•</dt> 
<dd>While C guarantees the ordering specified in the struct definition, between different platforms the definitions might differ</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>That the sizeof(struct) or the alignments are the same everywhere</dd>
</dl> <ul> <li>There might be padding bytes between the fields to align the fields - the bytes can be anything</li> <li>Structs are required to be aligned to the maximum alignment required by the fields - which for native types is usually equivalent to sizeof(the_field).</li>
</ul>  
<ul> <li>Assuming the character set is ASCIIish <p>Perl can compile and run under EBCDIC platforms. See perlebcdic. This is transparent for the most part, but because the character sets differ, you shouldn't use numeric (decimal, octal, nor hex) constants to refer to characters. You can safely say 'A', but not 0x41. You can safely say '\n', but not &quot;\012&quot;. However, you can use macros defined in <i>utf8.h</i> to specify any code point portably. LATIN1_TO_NATIVE(0xDF) is going to be the code point that means LATIN SMALL LETTER SHARP S on whatever platform you are running on (on ASCII platforms it compiles without adding any extra code, so there is zero performance hit on those). The acceptable inputs to &quot;LATIN1_TO_NATIVE&quot; are from 0x00 through 0xFF. If your input isn't guaranteed to be in that range, use &quot;UNICODE_TO_NATIVE&quot; instead. &quot;NATIVE_TO_LATIN1&quot; and &quot;NATIVE_TO_UNICODE&quot; translate the opposite direction.</p> <p>If you need the string representation of a character that doesn't have a mnemonic name in C, you should add it to the list in <i>regen/unicode_constants.pl</i>, and have Perl create &quot;#define&quot;'s for you, based on the current platform.</p> <p>Note that the &quot;is<i>FOO</i>&quot; and &quot;to<i>FOO</i>&quot; macros in <i>handy.h</i> work properly on native code points and strings.</p> <p>Also, the range 'A' - 'Z' in ASCII is an unbroken sequence of 26 upper case alphabetic characters. That is not true in EBCDIC. Nor for 'a' to 'z'. But '0' - '9' is an unbroken range in both systems. Don't assume anything about other ranges. (Note that special handling of ranges in regular expression patterns and transliterations makes it appear to Perl code that the aforementioned ranges are all unbroken.)</p> <p>Many of the comments in the existing code ignore the possibility of EBCDIC, and may be wrong therefore, even if the code works. This is actually a tribute to the successful transparent insertion of being able to handle EBCDIC without having to change pre-existing code.</p> <p>UTF-8 and UTF-EBCDIC are two different encodings used to represent Unicode code points as sequences of bytes. Macros with the same names (but different definitions) in <i>utf8.h</i> and <i>utfebcdic.h</i> are used to allow the calling code to think that there is only one such encoding. This is almost always referred to as &quot;utf8&quot;, but it means the EBCDIC version as well. Again, comments in the code may well be wrong even if the code itself is right. For example, the concept of UTF-8 &quot;invariant characters&quot; differs between ASCII and EBCDIC. On ASCII platforms, only characters that do not have the high-order bit set (i.e. whose ordinals are strict ASCII, 0 - 127) are invariant, and the documentation and comments in the code may assume that, often referring to something like, say, &quot;hibit&quot;. The situation differs and is not so simple on EBCDIC machines, but as long as the code itself uses the NATIVE_IS_INVARIANT() macro appropriately, it works, even if the comments are wrong.</p> <p>As noted in &quot;TESTING&quot; in perlhack, when writing test scripts, the file <i>t/charset_tools.pl</i> contains some helpful functions for writing tests valid on both ASCII and EBCDIC platforms. Sometimes, though, a test can't use a function and it's inconvenient to have different test versions depending on the platform. There are 20 code points that are the same in all 4 character sets currently recognized by Perl (the 3 EBCDIC code pages plus ISO 8859-1 (ASCII/Latin1)). These can be used in such tests, though there is a small possibility that Perl will become available in yet another character set, breaking your test. All but one of these code points are C0 control characters. The most significant controls that are the same are &quot;\0&quot;, &quot;\r&quot;, and &quot;\N{VT}&quot; (also specifiable as &quot;\cK&quot;, &quot;\x0B&quot;, &quot;\N{U+0B}&quot;, or &quot;\013&quot;). The single non-control is U+00B6 PILCROW SIGN. The controls that are the same have the same bit pattern in all 4 character sets, regardless of the UTF8ness of the string containing them. The bit pattern for U+B6 is the same in all 4 for non-UTF8 strings, but differs in each when its containing string is UTF-8 encoded. The only other code points that have some sort of sameness across all 4 character sets are the pair 0xDC and 0xFC. Together these represent upper- and lowercase LATIN LETTER U WITH DIAERESIS, but which is upper and which is lower may be reversed: 0xDC is the capital in Latin1 and 0xFC is the small letter, while 0xFC is the capital in EBCDIC and 0xDC is the small one. This factoid may be exploited in writing case insensitive tests that are the same across all 4 character sets.</p> </li> <li>Assuming the character set is just ASCII <p>ASCII is a 7 bit encoding, but bytes have 8 bits in them. The 128 extra characters have different meanings depending on the locale. Absent a locale, currently these extra characters are generally considered to be unassigned, and this has presented some problems. This has being changed starting in 5.12 so that these characters can be considered to be Latin-1 (ISO-8859-1).</p> </li> <li>Mixing #define and #ifdef  <pre>  #define BURGLE(x) ... \
  #ifdef BURGLE_OLD_STYLE        /* BAD */
  ... do it the old way ... \
  #else
  ... do it the new way ... \
  #endif
    </pre> <p>You cannot portably &quot;stack&quot; cpp directives. For example in the above you need two separate <b>BURGLE()</b> #defines, one for each #ifdef branch.</p> </li> <li>Adding non-comment stuff after #endif or #else  <pre>  #ifdef SNOSH
  ...
  #else !SNOSH    /* BAD */
  ...
  #endif SNOSH    /* BAD */
    </pre> <p>The #endif and #else cannot portably have anything non-comment after them. If you want to document what is going (which is a good idea especially if the branches are long), use (C) comments:</p>  <pre>  #ifdef SNOSH
  ...
  #else /* !SNOSH */
  ...
  #endif /* SNOSH */
    </pre> <p>The gcc option &quot;-Wendif-labels&quot; warns about the bad variant (by default on starting from Perl 5.9.4).</p> </li> <li>Having a comma after the last element of an enum list  <pre>  enum color {
    CERULEAN,
    CHARTREUSE,
    CINNABAR,     /* BAD */
  };
    </pre> <p>is not portable. Leave out the last comma.</p> <p>Also note that whether enums are implicitly morphable to ints varies between compilers, you might need to (int).</p> </li> <li>Mixing signed char pointers with unsigned char pointers  <pre>  int foo(char *s) { ... }
  ...
  unsigned char *t = ...; /* Or U8* t = ... */
  foo(t);   /* BAD */
    </pre> <p>While this is legal practice, it is certainly dubious, and downright fatal in at least one platform: for example VMS cc considers this a fatal error. One cause for people often making this mistake is that a &quot;naked char&quot; and therefore dereferencing a &quot;naked char pointer&quot; have an undefined signedness: it depends on the compiler and the flags of the compiler and the underlying platform whether the result is signed or unsigned. For this very same reason using a 'char' as an array index is bad.</p> </li> <li>Macros that have string constants and their arguments as substrings of the string constants  <pre>  #define FOO(n) printf(&quot;number = %d\n&quot;, n)    /* BAD */
  FOO(10);
    </pre> <p>Pre-ANSI semantics for that was equivalent to</p>  <pre>  printf(&quot;10umber = %d\10&quot;);
    </pre> <p>which is probably not what you were expecting. Unfortunately at least one reasonably common and modern C compiler does &quot;real backward compatibility&quot; here, in AIX that is what still happens even though the rest of the AIX compiler is very happily C89.</p> </li> <li>Using printf formats for non-basic C types  <pre>   IV i = ...;
   printf(&quot;i = %d\n&quot;, i);    /* BAD */
    </pre> <p>While this might by accident work in some platform (where IV happens to be an &quot;int&quot;), in general it cannot. IV might be something larger. Even worse the situation is with more specific types (defined by Perl's configuration step in <i>config.h</i>):</p>  <pre>   Uid_t who = ...;
   printf(&quot;who = %d\n&quot;, who);    /* BAD */
    </pre> <p>The problem here is that Uid_t might be not only not &quot;int&quot;-wide but it might also be unsigned, in which case large uids would be printed as negative values.</p> <p>There is no simple solution to this because of <b>printf()</b>'s limited intelligence, but for many types the right format is available as with either 'f' or '_f' suffix, for example:</p>  <pre>   IVdf /* IV in decimal */
   UVxf /* UV in hexadecimal */
   U32of /* A U32 in octal */
   printf(&quot;i = %&quot;IVdf&quot;\n&quot;, i); /* The IVdf is a string constant. */
   Uid_t_f /* Uid_t in decimal */
   printf(&quot;who = %&quot;Uid_t_f&quot;\n&quot;, who);
    </pre> <p>Or you can try casting to a &quot;wide enough&quot; type:</p>  <pre>   printf(&quot;i = %&quot;IVdf&quot;\n&quot;, (IV)something_very_small_and_signed);
    </pre> <p>See &quot;Formatted Printing of Size_t and SSize_t&quot; in perlguts for how to print those.</p> <p>Also remember that the %p format really does require a void pointer:</p>  <pre>   U8* p = ...;
   printf(&quot;p = %p\n&quot;, (void*)p);
    </pre> <p>The gcc option &quot;-Wformat&quot; scans for such problems.</p> </li> <li>Blindly passing va_list <p>Not all platforms support passing va_list to further varargs (stdarg) functions. The right thing to do is to copy the va_list using the <b>Perl_va_copy()</b> if the NEED_VA_COPY is defined.</p> </li> <li>Using gcc statement expressions  <pre>   val = ({...;...;...});    /* BAD */
    </pre> <p>While a nice extension, it's not portable. Historically, Perl used them in macros if available to gain some extra speed (essentially as a funky form of inlining), but we now support (or emulate) C99 &quot;static inline&quot; functions, so use them instead. Declare functions as &quot;PERL_STATIC_INLINE&quot; to transparently fall back to emulation where needed.</p> </li> <li>Binding together several statements in a macro <p>Use the macros &quot;STMT_START&quot; and &quot;STMT_END&quot;.</p>  <pre>   STMT_START {
      ...
   } STMT_END
    </pre> <p>But there can be subtle (but avoidable if you do it right) bugs introduced with these; see &quot;&quot;STMT_START&quot;&quot; in perlapi for best practices for their use.</p> </li> <li>Testing for operating systems or versions when you should be testing for features  <pre>  #ifdef __FOONIX__    /* BAD */
  foo = quux();
  #endif
    </pre> <p>Unless you know with 100% certainty that <b>quux()</b> is only ever available for the &quot;Foonix&quot; operating system <b>and</b> that is available <b>and</b> correctly working for <b>all</b> past, present, <b>and</b> future versions of &quot;Foonix&quot;, the above is very wrong. This is more correct (though still not perfect, because the below is a compile-time check):</p>  <pre>  #ifdef HAS_QUUX
  foo = quux();
  #endif
    </pre> <p>How does the HAS_QUUX become defined where it needs to be? Well, if Foonix happens to be Unixy enough to be able to run the Configure script, and Configure has been taught about detecting and testing <b>quux()</b>, the HAS_QUUX will be correctly defined. In other platforms, the corresponding configuration step will hopefully do the same.</p> <p>In a pinch, if you cannot wait for Configure to be educated, or if you have a good hunch of where <b>quux()</b> might be available, you can temporarily try the following:</p>  <pre>  #if (defined(__FOONIX__) || defined(__BARNIX__))
  # define HAS_QUUX
  #endif
  ...
  #ifdef HAS_QUUX
  foo = quux();
  #endif
    </pre> <p>But in any case, try to keep the features and operating systems separate.</p> <p>A good resource on the predefined macros for various operating systems, compilers, and so forth is &lt;https://sourceforge.net/p/predef/wiki/Home/&gt;.</p> </li> <li>Assuming the contents of static memory pointed to by the return values of Perl wrappers for C library functions doesn't change. Many C library functions return pointers to static storage that can be overwritten by subsequent calls to the same or related functions. If you handle those returns before one of those functions that share the storage gets called, this is fine, but in embedded perls, or when using threads, such a function may get called before you get a chance to handle it. <p>&quot;Dealing with embedded perls and threads&quot; in perlclib contains a list of problematic functions with good advice as to how to cope with them.</p> </li>
</ul> <h3>Problematic System Interfaces</h3>
<p>There are lots of issues with using various C library functions, including security ones. You should read perlclib which covers things in detail.</p>
<p>Remember that Perl strings are NOT the same as C strings: They may contain &quot;NUL&quot; characters, whereas a C string is terminated by the first &quot;NUL&quot;. That is why Perl API functions that deal with strings generally take a pointer to the first byte and either a length or a pointer to the byte just beyond the final one.</p>
<p>And this is the reason that many of the C library string handling functions should not be used. They don't cope with the full generality of Perl strings. It may be that your test cases don't have embedded &quot;NUL&quot;s, and so the tests pass, whereas there may well eventually arise real-world cases where they fail. A lesson here is to include &quot;NUL&quot;s in your tests. Now it's fairly rare in most real world cases to get &quot;NUL&quot;s, so your code may seem to work, until one day a &quot;NUL&quot; comes along.</p>
<p>Here's an example. It used to be a common paradigm, for decades, in the perl core to use &quot;strchr(&quot;list&quot;, c)&quot; to see if the character &quot;c&quot; is any of the ones given in &quot;list&quot;, a double-quote-enclosed string of the set of characters that we are seeing if &quot;c&quot; is one of. As long as &quot;c&quot; isn't a &quot;NUL&quot;, it works. But when &quot;c&quot; is a &quot;NUL&quot;, &quot;strchr&quot; returns a pointer to the terminating &quot;NUL&quot; in &quot;list&quot;. This likely will result in a segfault or a security issue when the caller uses that end pointer as the starting point to read from.</p>
<p>A solution to this and many similar issues is to use the &quot;mem&quot;<i>-foo</i> C library functions instead. In this case &quot;memchr&quot; can be used to see if &quot;c&quot; is in &quot;list&quot; and works even if &quot;c&quot; is &quot;NUL&quot;. These functions need an additional parameter to give the string length. In the case of literal string parameters, perl has defined macros that calculate the length for you. See &quot;String Handling&quot; in perlapi.</p> <h2>DEBUGGING</h2>
<p>You can compile a special debugging version of Perl, which allows you to use the &quot;-D&quot; option of Perl to tell more about what Perl is doing. But sometimes there is no alternative than to dive in with a debugger, either to see the stack trace of a core dump (very useful in a bug report), or trying to figure out what went wrong before the core dump happened, or how did we end up having wrong or unexpected results.</p> <h3>Poking at Perl</h3>
<p>To really poke around with Perl, you'll probably want to build Perl for debugging, like this:</p>

<pre>    ./Configure -d -DDEBUGGING
    make
</pre>
<p>&quot;-DDEBUGGING&quot; turns on the C compiler's &quot;-g&quot; flag to have it produce debugging information which will allow us to step through a running program, and to see in which C function we are at (without the debugging information we might see only the numerical addresses of the functions, which is not very helpful). It will also turn on the &quot;DEBUGGING&quot; compilation symbol which enables all the internal debugging code in Perl. There are a whole bunch of things you can debug with this: perlrun lists them all, and the best way to find out about them is to play about with them. The most useful options are probably</p>

<pre>    l  Context (loop) stack processing
    s  Stack snapshots (with v, displays all stacks)
    t  Trace execution
    o  Method and overloading resolution
    c  String/numeric conversions
</pre>
<p>For example</p>

<pre>    $ perl -Dst -e '$x + 1'
    ....
    (-e:1)      gvsv(main::x)
        =&gt;  UNDEF
    (-e:1)      const(IV(1))
        =&gt;  UNDEF  IV(1)
    (-e:1)      add
        =&gt;  NV(1)
</pre>
<p>Some of the functionality of the debugging code can be achieved with a non-debugging perl by using XS modules:</p>

<pre>    -Dr =&gt; use re 'debug'
    -Dx =&gt; use O 'Debug'
</pre> <h3>Using a source-level debugger</h3>
<p>If the debugging output of &quot;-D&quot; doesn't help you, it's time to step through perl's execution with a source-level debugger.</p>
<dl> 
<dt>•</dt> 
<dd>We'll use &quot;gdb&quot; for our examples here; the principles will apply to any debugger (many vendors call their debugger &quot;dbx&quot;), but check the manual of the one you're using.</dd>
</dl>
<p>To fire up the debugger, type</p>

<pre>    gdb ./perl
</pre>
<p>Or if you have a core dump:</p>

<pre>    gdb ./perl core
</pre>
<p>You'll want to do that in your Perl source tree so the debugger can read the source code. You should see the copyright message, followed by the prompt.</p>

<pre>    (gdb)
</pre>
<p>&quot;help&quot; will get you into the documentation, but here are the most useful commands:</p>
<ul> <li>run [args] <p>Run the program with the given arguments.</p> </li> <li>break function_name</li> <li>break source.c:xxx <p>Tells the debugger that we'll want to pause execution when we reach either the named function (but see &quot;Internal Functions&quot; in perlguts!) or the given line in the named source file.</p> </li> <li>step <p>Steps through the program a line at a time.</p> </li> <li>next <p>Steps through the program a line at a time, without descending into functions.</p> </li> <li>continue <p>Run until the next breakpoint.</p> </li> <li>finish <p>Run until the end of the current function, then stop again.</p> </li> <li>'enter' <p>Just pressing Enter will do the most recent operation again - it's a blessing when stepping through miles of source code.</p> </li> <li>ptype <p>Prints the C definition of the argument given.</p>  <pre>  (gdb) ptype PL_op
  type = struct op {
      OP *op_next;
      OP *op_sibparent;
      OP *(*op_ppaddr)(void);
      PADOFFSET op_targ;
      unsigned int op_type : 9;
      unsigned int op_opt : 1;
      unsigned int op_slabbed : 1;
      unsigned int op_savefree : 1;
      unsigned int op_static : 1;
      unsigned int op_folded : 1;
      unsigned int op_spare : 2;
      U8 op_flags;
      U8 op_private;
  } *
    </pre> </li> <li>print <p>Execute the given C code and print its results. <b>WARNING</b>: Perl makes heavy use of macros, and <i>gdb</i> does not necessarily support macros (see later &quot;gdb macro support&quot;). You'll have to substitute them yourself, or to invoke cpp on the source code files (see &quot;The .i Targets&quot;) So, for instance, you can't say</p>  <pre>    print SvPV_nolen(sv)
    </pre> <p>but you have to say</p>  <pre>    print Perl_sv_2pv_nolen(sv)
    </pre> </li>
</ul>
<p>You may find it helpful to have a &quot;macro dictionary&quot;, which you can produce by saying &quot;cpp -dM perl.c | sort&quot;. Even then, <i>cpp</i> won't recursively apply those macros for you.</p> <h3>gdb macro support</h3>
<p>Recent versions of <i>gdb</i> have fairly good macro support, but in order to use it you'll need to compile perl with macro definitions included in the debugging information. Using <i>gcc</i> version 3.1, this means configuring with &quot;-Doptimize=-g3&quot;. Other compilers might use a different switch (if they support debugging macros at all).</p> <h3>Dumping Perl Data Structures</h3>
<p>One way to get around this macro hell is to use the dumping functions in <i>dump.c</i>; these work a little like an internal Devel::Peek, but they also cover OPs and other structures that you can't get at from Perl. Let's take an example. We'll use the &quot;$x = $y + $z&quot; we used before, but give it a bit of context: &quot;$y = &quot;6XXXX&quot;; $z = 2.3;&quot;. Where's a good place to stop and poke around?</p>
<p>What about &quot;pp_add&quot;, the function we examined earlier to implement the &quot;+&quot; operator:</p>

<pre>    (gdb) break Perl_pp_add
    Breakpoint 1 at 0x46249f: file pp_hot.c, line 309.
</pre>
<p>Notice we use &quot;Perl_pp_add&quot; and not &quot;pp_add&quot; - see &quot;Internal Functions&quot; in perlguts. With the breakpoint in place, we can run our program:</p>

<pre>    (gdb) run -e '$y = &quot;6XXXX&quot;; $z = 2.3; $x = $y + $z'
</pre>
<p>Lots of junk will go past as gdb reads in the relevant source files and libraries, and then:</p>

<pre>    Breakpoint 1, Perl_pp_add () at pp_hot.c:309
    1396    dSP; dATARGET; bool useleft; SV *svl, *svr;
    (gdb) step
    311           dPOPTOPnnrl_ul;
    (gdb)
</pre>
<p>We looked at this bit of code before, and we said that &quot;dPOPTOPnnrl_ul&quot; arranges for two &quot;NV&quot;s to be placed into &quot;left&quot; and &quot;right&quot; - let's slightly expand it:</p>

<pre> #define dPOPTOPnnrl_ul  NV right = POPn; \
                         SV *leftsv = TOPs; \
                         NV left = USE_LEFT(leftsv) ? SvNV(leftsv) : 0.0
</pre>
<p>&quot;POPn&quot; takes the SV from the top of the stack and obtains its NV either directly (if &quot;SvNOK&quot; is set) or by calling the &quot;sv_2nv&quot; function. &quot;TOPs&quot; takes the next SV from the top of the stack - yes, &quot;POPn&quot; uses &quot;TOPs&quot; - but doesn't remove it. We then use &quot;SvNV&quot; to get the NV from &quot;leftsv&quot; in the same way as before - yes, &quot;POPn&quot; uses &quot;SvNV&quot;.</p>
<p>Since we don't have an NV for $y, we'll have to use &quot;sv_2nv&quot; to convert it. If we step again, we'll find ourselves there:</p>

<pre>    (gdb) step
    Perl_sv_2nv (sv=0xa0675d0) at sv.c:1669
    1669        if (!sv)
    (gdb)
</pre>
<p>We can now use &quot;Perl_sv_dump&quot; to investigate the SV:</p>

<pre>    (gdb) print Perl_sv_dump(sv)
    SV = PV(0xa057cc0) at 0xa0675d0
    REFCNT = 1
    FLAGS = (POK,pPOK)
    PV = 0xa06a510 &quot;6XXXX&quot;\0
    CUR = 5
    LEN = 6
    $1 = void
</pre>
<p>We know we're going to get 6 from this, so let's finish the subroutine:</p>

<pre>    (gdb) finish
    Run till exit from #0  Perl_sv_2nv (sv=0xa0675d0) at sv.c:1671
    0x462669 in Perl_pp_add () at pp_hot.c:311
    311           dPOPTOPnnrl_ul;
</pre>
<p>We can also dump out this op: the current op is always stored in &quot;PL_op&quot;, and we can dump it with &quot;Perl_op_dump&quot;. This'll give us similar output to CPAN module B::Debug.</p>

<pre>    (gdb) print Perl_op_dump(PL_op)
    {
    13  TYPE = add  ===&gt; 14
        TARG = 1
        FLAGS = (SCALAR,KIDS)
        {
            TYPE = null  ===&gt; (12)
              (was rv2sv)
            FLAGS = (SCALAR,KIDS)
            {
    11          TYPE = gvsv  ===&gt; 12
                FLAGS = (SCALAR)
                GV = main::b
            }
        }
</pre>
<p># finish this later #</p> <h3>Using gdb to look at specific parts of a program</h3>
<p>With the example above, you knew to look for &quot;Perl_pp_add&quot;, but what if there were multiple calls to it all over the place, or you didn't know what the op was you were looking for?</p>
<p>One way to do this is to inject a rare call somewhere near what you're looking for. For example, you could add &quot;study&quot; before your method:</p>

<pre>    study;
</pre>
<p>And in gdb do:</p>

<pre>    (gdb) break Perl_pp_study
</pre>
<p>And then step until you hit what you're looking for. This works well in a loop if you want to only break at certain iterations:</p>

<pre>    for my $i (1..100) {
        study if $i == 50;
    }
</pre> <h3>Using gdb to look at what the parser/lexer are doing</h3>
<p>If you want to see what perl is doing when parsing/lexing your code, you can use &quot;BEGIN {}&quot;:</p>

<pre>    print &quot;Before\n&quot;;
    BEGIN { study; }
    print &quot;After\n&quot;;
</pre>
<p>And in gdb:</p>

<pre>    (gdb) break Perl_pp_study
</pre>
<p>If you want to see what the parser/lexer is doing inside of &quot;if&quot; blocks and the like you need to be a little trickier:</p>

<pre>    if ($x &amp;&amp; $y &amp;&amp; do { BEGIN { study } 1 } &amp;&amp; $z) { ... }
</pre> <h2>SOURCE CODE STATIC ANALYSIS</h2>
<p>Various tools exist for analysing C source code <b>statically</b>, as opposed to <b>dynamically</b>, that is, without executing the code. It is possible to detect resource leaks, undefined behaviour, type mismatches, portability problems, code paths that would cause illegal memory accesses, and other similar problems by just parsing the C code and looking at the resulting graph, what does it tell about the execution and data flows. As a matter of fact, this is exactly how C compilers know to give warnings about dubious code.</p> <h3>lint</h3>
<p>The good old C code quality inspector, &quot;lint&quot;, is available in several platforms, but please be aware that there are several different implementations of it by different vendors, which means that the flags are not identical across different platforms.</p>
<p>There is a &quot;lint&quot; target in Makefile, but you may have to diddle with the flags (see above).</p> <h3>Coverity</h3>
<p>Coverity (&lt;https://www.coverity.com/&gt;) is a product similar to lint and as a testbed for their product they periodically check several open source projects, and they give out accounts to open source developers to the defect databases.</p>
<p>There is Coverity setup for the perl5 project: &lt;https://scan.coverity.com/projects/perl5&gt;</p> <h3>HP-UX cadvise (Code Advisor)</h3>
<p>HP has a C/C++ static analyzer product for HP-UX caller Code Advisor. (Link not given here because the URL is horribly long and seems horribly unstable; use the search engine of your choice to find it.) The use of the &quot;cadvise_cc&quot; recipe with &quot;Configure ... -Dcc=./cadvise_cc&quot; (see cadvise &quot;User Guide&quot;) is recommended; as is the use of &quot;+wall&quot;.</p> <h3>cpd (cut-and-paste detector)</h3>
<p>The cpd tool detects cut-and-paste coding. If one instance of the cut-and-pasted code changes, all the other spots should probably be changed, too. Therefore such code should probably be turned into a subroutine or a macro.</p>
<p>cpd (&lt;https://docs.pmd-code.org/latest/pmd_userdocs_cpd.html&gt;) is part of the pmd project (&lt;https://pmd.github.io/&gt;). pmd was originally written for static analysis of Java code, but later the cpd part of it was extended to parse also C and C++.</p>
<p>Download the pmd-bin-X.Y.zip () from the SourceForge site, extract the pmd-X.Y.jar from it, and then run that on source code thusly:</p>

<pre>  java -cp pmd-X.Y.jar net.sourceforge.pmd.cpd.CPD \
   --minimum-tokens 100 --files /some/where/src --language c &gt; cpd.txt
</pre>
<p>You may run into memory limits, in which case you should use the -Xmx option:</p>

<pre>  java -Xmx512M ...
</pre> <h3>gcc warnings</h3>
<p>Though much can be written about the inconsistency and coverage problems of gcc warnings (like &quot;-Wall&quot; not meaning &quot;all the warnings&quot;, or some common portability problems not being covered by &quot;-Wall&quot;, or &quot;-ansi&quot; and &quot;-pedantic&quot; both being a poorly defined collection of warnings, and so forth), gcc is still a useful tool in keeping our coding nose clean.</p>
<p>The &quot;-Wall&quot; is by default on.</p>
<p>It would be nice for &quot;-pedantic&quot;) to be on always, but unfortunately it is not safe on all platforms - for example fatal conflicts with the system headers (Solaris being a prime example). If Configure &quot;-Dgccansipedantic&quot; is used, the &quot;cflags&quot; frontend selects &quot;-pedantic&quot; for the platforms where it is known to be safe.</p>
<p>The following extra flags are added:</p>
<ul> <li>&quot;-Wendif-labels&quot;</li> <li>&quot;-Wextra&quot;</li> <li>&quot;-Wc++-compat&quot;</li> <li>&quot;-Wwrite-strings&quot;</li> <li>&quot;-Werror=pointer-arith&quot;</li> <li>&quot;-Werror=vla&quot;</li>
</ul>
<p>The following flags would be nice to have but they would first need their own Augean stablemaster:</p>
<ul> <li>&quot;-Wshadow&quot;</li> <li>&quot;-Wstrict-prototypes&quot;</li>
</ul>
<p>The &quot;-Wtraditional&quot; is another example of the annoying tendency of gcc to bundle a lot of warnings under one switch (it would be impossible to deploy in practice because it would complain a lot) but it does contain some warnings that would be beneficial to have available on their own, such as the warning about string constants inside macros containing the macro arguments: this behaved differently pre-ANSI than it does in ANSI, and some C compilers are still in transition, AIX being an example.</p> <h3>Warnings of other C compilers</h3>
<p>Other C compilers (yes, there <b>are</b> other C compilers than gcc) often have their &quot;strict ANSI&quot; or &quot;strict ANSI with some portability extensions&quot; modes on, like for example the Sun Workshop has its &quot;-Xa&quot; mode on (though implicitly), or the DEC (these days, HP...) has its &quot;-std1&quot; mode on.</p> <h2>MEMORY DEBUGGERS</h2>
<p><b>NOTE 1</b>: Running under older memory debuggers such as Purify, valgrind or Third Degree greatly slows down the execution: seconds become minutes, minutes become hours. For example as of Perl 5.8.1, the <i>ext/Encode/t/Unicode.t</i> test takes extraordinarily long to complete under e.g. Purify, Third Degree, and valgrind. Under valgrind it takes more than six hours, even on a snappy computer. Said test must be doing something that is quite unfriendly for memory debuggers. If you don't feel like waiting, you can simply kill the perl process. Roughly valgrind slows down execution by factor 10, AddressSanitizer by factor 2.</p>
<p><b>NOTE 2</b>: To minimize the number of memory leak false alarms (see &quot;PERL_DESTRUCT_LEVEL&quot; for more information), you have to set the environment variable &quot;PERL_DESTRUCT_LEVEL&quot; to 2. For example, like this:</p>

<pre>    env PERL_DESTRUCT_LEVEL=2 valgrind ./perl -Ilib ...
</pre>
<p><b>NOTE 3</b>: There are known memory leaks when there are compile-time errors within &quot;eval&quot; or &quot;require&quot;; seeing &quot;S_doeval&quot; in the call stack is a good sign of these. Fixing these leaks is non-trivial, unfortunately, but they must be fixed eventually.</p>
<p><b>NOTE 4</b>: DynaLoader will not clean up after itself completely unless Perl is built with the Configure option &quot;-Accflags=-DDL_UNLOAD_ALL_AT_EXIT&quot;.</p> <h3>valgrind</h3>
<p>The valgrind tool can be used to find out both memory leaks and illegal heap memory accesses. As of version 3.3.0, Valgrind only supports Linux on x86, x86-64 and PowerPC and Darwin (OS X) on x86 and x86-64. The special &quot;test.valgrind&quot; target can be used to run the tests under valgrind. Found errors and memory leaks are logged in files named <i>testfile.valgrind</i> and by default output is displayed inline.</p>
<p>Example usage:</p>

<pre>    make test.valgrind
</pre>
<p>Since valgrind adds significant overhead, tests will take much longer to run. The valgrind tests support being run in parallel to help with this:</p>

<pre>    TEST_JOBS=9 make test.valgrind
</pre>
<p>Note that the above two invocations will be very verbose as reachable memory and leak-checking is enabled by default. If you want to just see pure errors, try:</p>

<pre>    VG_OPTS='-q --leak-check=no --show-reachable=no' TEST_JOBS=9 \
        make test.valgrind
</pre>
<p>Valgrind also provides a cachegrind tool, invoked on perl as:</p>

<pre>    VG_OPTS=--tool=cachegrind make test.valgrind
</pre>
<p>As system libraries (most notably glibc) are also triggering errors, valgrind allows to suppress such errors using suppression files. The default suppression file that comes with valgrind already catches a lot of them. Some additional suppressions are defined in <i>t/perl.supp</i>.</p>
<p>To get valgrind and for more information see &lt;https://valgrind.org/&gt;.</p> <h3>AddressSanitizer</h3>
<p>AddressSanitizer (&quot;ASan&quot;) consists of a compiler instrumentation module and a run-time &quot;malloc&quot; library. ASan is available for a variety of architectures, operating systems, and compilers (see project link below). It checks for unsafe memory usage, such as use after free and buffer overflow conditions, and is fast enough that you can easily compile your debugging or optimized perl with it. Modern versions of ASan check for memory leaks by default on most platforms, otherwise (e.g. x86_64 OS X) this feature can be enabled via &quot;ASAN_OPTIONS=detect_leaks=1&quot;.</p>
<p>To build perl with AddressSanitizer, your Configure invocation should look like:</p>

<pre>    sh Configure -des -Dcc=clang \
       -Accflags=-fsanitize=address -Aldflags=-fsanitize=address \
       -Alddlflags=-shared\ -fsanitize=address \
       -fsanitize-blacklist=`pwd`/asan_ignore
</pre>
<p>where these arguments mean:</p>
<ul> <li>-Dcc=clang <p>This should be replaced by the full path to your clang executable if it is not in your path.</p> </li> <li>-Accflags=-fsanitize=address <p>Compile perl and extensions sources with AddressSanitizer.</p> </li> <li>-Aldflags=-fsanitize=address <p>Link the perl executable with AddressSanitizer.</p> </li> <li>-Alddlflags=-shared\ -fsanitize=address <p>Link dynamic extensions with AddressSanitizer. You must manually specify &quot;-shared&quot; because using &quot;-Alddlflags=-shared&quot; will prevent Configure from setting a default value for &quot;lddlflags&quot;, which usually contains &quot;-shared&quot; (at least on Linux).</p> </li> <li>-fsanitize-blacklist=`pwd`/asan_ignore <p>AddressSanitizer will ignore functions listed in the &quot;asan_ignore&quot; file. (This file should contain a short explanation of why each of the functions is listed.)</p> </li>
</ul>
<p>See also &lt;https://github.com/google/sanitizers/wiki/AddressSanitizer&gt;.</p> <h3>Dr Memory</h3>
<p>Dr. Memory is a tool similar to valgrind which is usable on Windows and Linux.</p>
<p>It supports heap checking like &quot;memcheck&quot; from valgrind. There are also other tools included.</p>
<p>See &lt;https://drmemory.org/&gt;.</p> <h2>PROFILING</h2>
<p>Depending on your platform there are various ways of profiling Perl.</p>
<p>There are two commonly used techniques of profiling executables: <i>statistical time-sampling</i> and <i>basic-block counting</i>.</p>
<p>The first method takes periodically samples of the CPU program counter, and since the program counter can be correlated with the code generated for functions, we get a statistical view of in which functions the program is spending its time. The caveats are that very small/fast functions have lower probability of showing up in the profile, and that periodically interrupting the program (this is usually done rather frequently, in the scale of milliseconds) imposes an additional overhead that may skew the results. The first problem can be alleviated by running the code for longer (in general this is a good idea for profiling), the second problem is usually kept in guard by the profiling tools themselves.</p>
<p>The second method divides up the generated code into <i>basic blocks</i>. Basic blocks are sections of code that are entered only in the beginning and exited only at the end. For example, a conditional jump starts a basic block. Basic block profiling usually works by <i>instrumenting</i> the code by adding <i>enter basic block #nnnn</i> book-keeping code to the generated code. During the execution of the code the basic block counters are then updated appropriately. The caveat is that the added extra code can skew the results: again, the profiling tools usually try to factor their own effects out of the results.</p> <h3>Gprof Profiling</h3>
<p><i>gprof</i> is a profiling tool available in many Unix platforms which uses <i>statistical time-sampling</i>. You can build a profiled version of <i>perl</i> by compiling using gcc with the flag &quot;-pg&quot;. Either edit <i>config.sh</i> or re-run <i>Configure</i>. Running the profiled version of Perl will create an output file called <i>gmon.out</i> which contains the profiling data collected during the execution.</p>
<p>quick hint:</p>

<pre>    $ sh Configure -des -Dusedevel -Accflags='-pg' \
        -Aldflags='-pg' -Alddlflags='-pg -shared' \
        &amp;&amp; make perl
    $ ./perl ... # creates gmon.out in current directory
    $ gprof ./perl &gt; out
    $ less out
</pre>
<p>(you probably need to add &quot;-shared&quot; to the &lt;-Alddlflags&gt; line until RT #118199 is resolved)</p>
<p>The <i>gprof</i> tool can then display the collected data in various ways. Usually <i>gprof</i> understands the following options:</p>
<ul> <li>-a <p>Suppress statically defined functions from the profile.</p> </li> <li>-b <p>Suppress the verbose descriptions in the profile.</p> </li> <li>-e routine <p>Exclude the given routine and its descendants from the profile.</p> </li> <li>-f routine <p>Display only the given routine and its descendants in the profile.</p> </li> <li>-s <p>Generate a summary file called <i>gmon.sum</i> which then may be given to subsequent gprof runs to accumulate data over several runs.</p> </li> <li>-z <p>Display routines that have zero usage.</p> </li>
</ul>
<p>For more detailed explanation of the available commands and output formats, see your own local documentation of <i>gprof</i>.</p> <h3>GCC gcov Profiling</h3>
<p><i>basic block profiling</i> is officially available in gcc 3.0 and later. You can build a profiled version of <i>perl</i> by compiling using gcc with the flags &quot;-fprofile-arcs -ftest-coverage&quot;. Either edit <i>config.sh</i> or re-run <i>Configure</i>.</p>
<p>quick hint:</p>

<pre>    $ sh Configure -des -Dusedevel -Doptimize='-g' \
        -Accflags='-fprofile-arcs -ftest-coverage' \
        -Aldflags='-fprofile-arcs -ftest-coverage' \
        -Alddlflags='-fprofile-arcs -ftest-coverage -shared' \
        &amp;&amp; make perl
    $ rm -f regexec.c.gcov regexec.gcda
    $ ./perl ...
    $ gcov regexec.c
    $ less regexec.c.gcov
</pre>
<p>(you probably need to add &quot;-shared&quot; to the &lt;-Alddlflags&gt; line until RT #118199 is resolved)</p>
<p>Running the profiled version of Perl will cause profile output to be generated. For each source file an accompanying <i>.gcda</i> file will be created.</p>
<p>To display the results you use the <i>gcov</i> utility (which should be installed if you have gcc 3.0 or newer installed). <i>gcov</i> is run on source code files, like this</p>

<pre>    gcov sv.c
</pre>
<p>which will cause <i>sv.c.gcov</i> to be created. The <i>.gcov</i> files contain the source code annotated with relative frequencies of execution indicated by &quot;#&quot; markers. If you want to generate <i>.gcov</i> files for all profiled object files, you can run something like this:</p>

<pre>    for file in `find . -name \*.gcno`
    do sh -c &quot;cd `dirname $file` &amp;&amp; gcov `basename $file .gcno`&quot;
    done
</pre>
<p>Useful options of <i>gcov</i> include &quot;-b&quot; which will summarise the basic block, branch, and function call coverage, and &quot;-c&quot; which instead of relative frequencies will use the actual counts. For more information on the use of <i>gcov</i> and basic block profiling with gcc, see the latest GNU CC manual. As of gcc 4.8, this is at &lt;https://gcc.gnu.org/onlinedocs/gcc/Gcov-Intro.html#Gcov-Intro&gt;.</p> <h3>callgrind profiling</h3>
<p>callgrind is a valgrind tool for profiling source code. Paired with kcachegrind (a Qt based UI), it gives you an overview of where code is taking up time, as well as the ability to examine callers, call trees, and more. One of its benefits is you can use it on perl and XS modules that have not been compiled with debugging symbols.</p>
<p>If perl is compiled with debugging symbols (&quot;-g&quot;), you can view the annotated source and click around, much like Devel::NYTProf's HTML output.</p>
<p>For basic usage:</p>

<pre>    valgrind --tool=callgrind ./perl ...
</pre>
<p>By default it will write output to <i>callgrind.out.PID</i>, but you can change that with &quot;--callgrind-out-file=...&quot;</p>
<p>To view the data, do:</p>

<pre>    kcachegrind callgrind.out.PID
</pre>
<p>If you'd prefer to view the data in a terminal, you can use <i>callgrind_annotate</i>. In its basic form:</p>

<pre>    callgrind_annotate callgrind.out.PID | less
</pre>
<p>Some useful options are:</p>
<ul> <li>--threshold <p>Percentage of counts (of primary sort event) we are interested in. The default is 99%, 100% might show things that seem to be missing.</p> </li> <li>--auto <p>Annotate all source files containing functions that helped reach the event count threshold.</p> </li>
</ul> <h3>&quot;profiler&quot; profiling (Cygwin)</h3>
<p>Cygwin allows for &quot;gprof&quot; profiling and &quot;gcov&quot; coverage testing, but this only profiles the main executable.</p>
<p>You can use the &quot;profiler&quot; tool to perform sample based profiling, it requires no special preparation of the executables beyond debugging symbols.</p>
<p>This produces sampling data which can be processed with &quot;gprof&quot;.</p>
<p>There is limited documentation &lt;https://www.cygwin.com/cygwin-ug-net/profiler.html&gt; on the Cygwin web site.</p> <h3>Visual Studio Profiling</h3>
<p>You can use the Visual Studio profiler to profile perl if you've built perl with MSVC, even though we build perl at the command-line. You will need to build perl with &quot;CFG=Debug&quot; or &quot;CFG=DebugSymbols&quot;.</p>
<p>The Visual Studio profiler is a sampling profiler.</p>
<p>See the Visual Studio documentation &lt;https://github.com/MicrosoftDocs/visualstudio-docs/blob/main/docs/profiling/beginners-guide-to-performance-profiling.md&gt; to get started.</p> <h2>MISCELLANEOUS TRICKS</h2> <h3>PERL_DESTRUCT_LEVEL</h3>
<p>If you want to run any of the tests yourself manually using e.g. valgrind, please note that by default perl <b>does not</b> explicitly clean up all the memory it has allocated (such as global memory arenas) but instead lets the exit() of the whole program &quot;take care&quot; of such allocations, also known as &quot;global destruction of objects&quot;.</p>
<p>There is a way to tell perl to do complete cleanup: set the environment variable &quot;PERL_DESTRUCT_LEVEL&quot; to a non-zero value. The <i>t/TEST</i> wrapper does set this to 2, and this is what you need to do too, if you don't want to see the &quot;global leaks&quot;: For example, for running under valgrind</p>

<pre>    env PERL_DESTRUCT_LEVEL=2 valgrind ./perl -Ilib t/foo/bar.t
</pre>
<p>(Note: the mod_perl Apache module uses this environment variable for its own purposes and extends its semantics. Refer to the mod_perl documentation &lt;https://perl.apache.org/docs/&gt; for more information. Also, spawned threads do the equivalent of setting this variable to the value 1.)</p>
<p>If, at the end of a run, you get the message <i>N scalars leaked</i>, you can recompile with &quot;-DDEBUG_LEAKING_SCALARS&quot; (&quot;Configure -Accflags=-DDEBUG_LEAKING_SCALARS&quot;), which will cause the addresses of all those leaked SVs to be dumped along with details as to where each SV was originally allocated. This information is also displayed by Devel::Peek. Note that the extra details recorded with each SV increase memory usage, so it shouldn't be used in production environments. It also converts new_SV() from a macro into a real function, so you can use your favourite debugger to discover where those pesky SVs were allocated.</p>
<p>If you see that you're leaking memory at runtime, but neither valgrind nor &quot;-DDEBUG_LEAKING_SCALARS&quot; will find anything, you're probably leaking SVs that are still reachable and will be properly cleaned up during destruction of the interpreter. In such cases, using the &quot;-Dm&quot; switch can point you to the source of the leak. If the executable was built with &quot;-DDEBUG_LEAKING_SCALARS&quot;, &quot;-Dm&quot; will output SV allocations in addition to memory allocations. Each SV allocation has a distinct serial number that will be written on creation and destruction of the SV. So if you're executing the leaking code in a loop, you need to look for SVs that are created, but never destroyed between each cycle. If such an SV is found, set a conditional breakpoint within new_SV() and make it break only when &quot;PL_sv_serial&quot; is equal to the serial number of the leaking SV. Then you will catch the interpreter in exactly the state where the leaking SV is allocated, which is sufficient in many cases to find the source of the leak.</p>
<p>As &quot;-Dm&quot; is using the PerlIO layer for output, it will by itself allocate quite a bunch of SVs, which are hidden to avoid recursion. You can bypass the PerlIO layer if you use the SV logging provided by &quot;-DPERL_MEM_LOG&quot; instead.</p> <h3>Leaked SV spotting: <b>sv_mark_arenas()</b> and <b>sv_sweep_arenas()</b></h3>
<p>These functions exist only on &quot;DEBUGGING&quot; builds. The first marks all live SVs which can be found in the SV arenas with the &quot;SVf_BREAK&quot; flag. The second lists any such SVs which don't have the flag set, and resets the flag on the rest. They are intended to identify SVs which are being created, but not freed, between two points in code. They can be used either by temporarily adding calls to them in the relevant places in the code, or by calling them directly from a debugger.</p>
<p>For example, suppose the following code was found to be leaking:</p>

<pre>    while (1) { eval '\(1..3)' }
</pre>
<p>A <i>gdb</i> session on a threaded perl might look something like this:</p>

<pre>    $ gdb ./perl
    (gdb) break Perl_pp_entereval
    (gdb) run -e'while (1) { eval q{\(1..3)} }'
    ...
    Breakpoint 1, Perl_pp_entereval ....
    (gdb) call Perl_sv_mark_arenas(my_perl)
    (gdb) continue
    ...
    Breakpoint 1, Perl_pp_entereval ....`
    (gdb) call Perl_sv_sweep_arenas(my_perl)
    Unmarked SV: 0xaf23a8: AV()
    Unmarked SV: 0xaf2408: IV(1)
    Unmarked SV: 0xaf2468: IV(2)
    Unmarked SV: 0xaf24c8: IV(3)
    Unmarked SV: 0xace6c8: PV(&quot;AV()&quot;\0)
    Unmarked SV: 0xace848: PV(&quot;IV(1)&quot;\0)
    (gdb)
</pre>
<p>Here, at the start of the first call to <b>pp_entereval()</b>, all existing SVs are marked. Then at the start of the second call, we list all the SVs which have been since been created but not yet freed. It is quickly clear that an array and its three elements are likely not being freed, perhaps as a result of a bug during constant folding. The final two SVs are just temporaries created during the debugging output and can be ignored.</p>
<p>This trick relies on the &quot;SVf_BREAK&quot; flag not otherwise being used. This flag is typically used only during global destruction, but also sometimes for a mark and sweep operation when looking for common elements on the two sides of a list assignment. The presence of the flag can also alter the behaviour of some specific actions in the core, such as choosing whether to copy or to COW a string SV. So turning it on can occasionally alter the behaviour of code slightly.</p> <h3>PERL_MEM_LOG</h3>
<p>If compiled with &quot;-DPERL_MEM_LOG&quot; (&quot;-Accflags=-DPERL_MEM_LOG&quot;), both memory and SV allocations go through logging functions, which is handy for breakpoint setting.</p>
<p>Unless &quot;-DPERL_MEM_LOG_NOIMPL&quot; (&quot;-Accflags=-DPERL_MEM_LOG_NOIMPL&quot;) is also compiled, the logging functions read $ENV{PERL_MEM_LOG} to determine whether to log the event, and if so how:</p>

<pre>    $ENV{PERL_MEM_LOG} =~ /m/           Log all memory ops
    $ENV{PERL_MEM_LOG} =~ /s/           Log all SV ops
    $ENV{PERL_MEM_LOG} =~ /c/           Additionally log C backtrace for
                                        new_SV events
    $ENV{PERL_MEM_LOG} =~ /t/           include timestamp in Log
    $ENV{PERL_MEM_LOG} =~ /^(\d+)/      write to FD given (default is 2)
</pre>
<p>Memory logging is somewhat similar to &quot;-Dm&quot; but is independent of &quot;-DDEBUGGING&quot;, and at a higher level; all uses of <b>Newx()</b>, <b>Renew()</b>, and <b>Safefree()</b> are logged with the caller's source code file and line number (and C function name, if supported by the C compiler). In contrast, &quot;-Dm&quot; is directly at the point of malloc(). SV logging is similar.</p>
<p>Since the logging doesn't use PerlIO, all SV allocations are logged and no extra SV allocations are introduced by enabling the logging. If compiled with &quot;-DDEBUG_LEAKING_SCALARS&quot;, the serial number for each SV allocation is also logged.</p>
<p>The &quot;c&quot; option uses the &quot;Perl_c_backtrace&quot; facility, and therefore additionally requires the Configure &quot;-Dusecbacktrace&quot; compile flag in order to access it.</p> <h3>DDD over gdb</h3>
<p>Those debugging perl with the DDD frontend over gdb may find the following useful:</p>
<p>You can extend the data conversion shortcuts menu, so for example you can display an SV's IV value with one click, without doing any typing. To do that simply edit ~/.ddd/init file and add after:</p>

<pre>  ! Display shortcuts.
  Ddd*gdbDisplayShortcuts: \
  /t ()   // Convert to Bin\n\
  /d ()   // Convert to Dec\n\
  /x ()   // Convert to Hex\n\
  /o ()   // Convert to Oct(\n\
</pre>
<p>the following two lines:</p>

<pre>  ((XPV*) (())-&gt;sv_any )-&gt;xpv_pv  // 2pvx\n\
  ((XPVIV*) (())-&gt;sv_any )-&gt;xiv_iv // 2ivx
</pre>
<p>so now you can do ivx and pvx lookups or you can plug there the sv_peek &quot;conversion&quot;:</p>

<pre>  Perl_sv_peek(my_perl, (SV*)()) // sv_peek
</pre>
<p>(The my_perl is for threaded builds.) Just remember that every line, but the last one, should end with \n\</p>
<p>Alternatively edit the init file interactively via: 3rd mouse button -&gt; New Display -&gt; Edit Menu</p>
<p>Note: you can define up to 20 conversion shortcuts in the gdb section.</p> <h3>C backtrace</h3>
<p>On some platforms Perl supports retrieving the C level backtrace (similar to what symbolic debuggers like gdb do).</p>
<p>The backtrace returns the stack trace of the C call frames, with the symbol names (function names), the object names (like &quot;perl&quot;), and if it can, also the source code locations (file:line).</p>
<p>The supported platforms are Linux, and OS X (some *BSD might work at least partly, but they have not yet been tested).</p>
<p>This feature hasn't been tested with multiple threads, but it will only show the backtrace of the thread doing the backtracing.</p>
<p>The feature needs to be enabled with &quot;Configure -Dusecbacktrace&quot;.</p>
<p>The &quot;-Dusecbacktrace&quot; also enables keeping the debug information when compiling/linking (often: &quot;-g&quot;). Many compilers/linkers do support having both optimization and keeping the debug information. The debug information is needed for the symbol names and the source locations.</p>
<p>Static functions might not be visible for the backtrace.</p>
<p>Source code locations, even if available, can often be missing or misleading if the compiler has e.g. inlined code. Optimizer can make matching the source code and the object code quite challenging.</p>
<dl> 
<dt>Linux</dt> 
<dd>You <b>must</b> have the BFD (-lbfd) library installed, otherwise &quot;perl&quot; will fail to link. The BFD is usually distributed as part of the GNU binutils. <p>Summary: &quot;Configure ... -Dusecbacktrace&quot; and you need &quot;-lbfd&quot;.</p> </dd> 
<dt>OS X</dt> 
<dd>The source code locations are supported <b>only</b> if you have the Developer Tools installed. (BFD is <b>not</b> needed.) <p>Summary: &quot;Configure ... -Dusecbacktrace&quot; and installing the Developer Tools would be good.</p> </dd>
</dl>
<p>Optionally, for trying out the feature, you may want to enable automatic dumping of the backtrace just before a warning or croak (die) message is emitted, by adding &quot;-Accflags=-DUSE_C_BACKTRACE_ON_ERROR&quot; for Configure.</p>
<p>Unless the above additional feature is enabled, nothing about the backtrace functionality is visible, except for the Perl/XS level.</p>
<p>Furthermore, even if you have enabled this feature to be compiled, you need to enable it in runtime with an environment variable: &quot;PERL_C_BACKTRACE_ON_ERROR=10&quot;. It must be an integer higher than zero, telling the desired frame count.</p>
<p>Retrieving the backtrace from Perl level (using for example an XS extension) would be much less exciting than one would hope: normally you would see &quot;runops&quot;, &quot;entersub&quot;, and not much else. This API is intended to be called <b>from within</b> the Perl implementation, not from Perl level execution.</p>
<p>The C API for the backtrace is as follows:</p>
<dl> 
<dt>get_c_backtrace</dt> 
 
<dt>free_c_backtrace</dt> 
 
<dt>get_c_backtrace_dump</dt> 
 
<dt>dump_c_backtrace</dt> 

</dl> <h3>Poison</h3>
<p>If you see in a debugger a memory area mysteriously full of 0xABABABAB or 0xEFEFEFEF, you may be seeing the effect of the <b>Poison()</b> macros, see perlclib.</p> <h3>Read-only optrees</h3>
<p>Under ithreads the optree is read only. If you want to enforce this, to check for write accesses from buggy code, compile with &quot;-Accflags=-DPERL_DEBUG_READONLY_OPS&quot; to enable code that allocates op memory via &quot;mmap&quot;, and sets it read-only when it is attached to a subroutine. Any write access to an op results in a &quot;SIGBUS&quot; and abort.</p>
<p>This code is intended for development only, and may not be portable even to all Unix variants. Also, it is an 80% solution, in that it isn't able to make all ops read only. Specifically it does not apply to op slabs belonging to &quot;BEGIN&quot; blocks.</p>
<p>However, as an 80% solution it is still effective, as it has caught bugs in the past.</p> <h3>When is a bool not a bool?</h3>
<p>There wasn't necessarily a standard &quot;bool&quot; type on compilers prior to C99, and so some workarounds were created. The &quot;TRUE&quot; and &quot;FALSE&quot; macros are still available as alternatives for &quot;true&quot; and &quot;false&quot;. And the &quot;cBOOL&quot; macro was created to correctly cast to a true/false value in all circumstances, but should no longer be necessary. Using &quot;(bool)&quot; <i>expr</i> should now always work.</p>
<p>There are no plans to remove any of &quot;TRUE&quot;, &quot;FALSE&quot;, nor &quot;cBOOL&quot;.</p> <h3>Finding unsafe truncations</h3>
<p>You may wish to run &quot;Configure&quot; with something like</p>

<pre>    -Accflags='-Wconversion -Wno-sign-conversion -Wno-shorten-64-to-32'
</pre>
<p>or your compiler's equivalent to make it easier to spot any unsafe truncations that show up.</p> <h3>The .i Targets</h3>
<p>You can expand the macros in a <i>foo.c</i> file by saying</p>

<pre>    make foo.i
</pre>
<p>which will expand the macros using cpp. Don't be scared by the results.</p> <h2>AUTHOR</h2>
<p>This document was originally written by Nathan Torkington, and is maintained by the perl5-porters mailing list.</p>
