---

title: "perlreapi(1)"
name: "perlreapi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlreapi/"
description: "perlreapi – Perl regular expression plugin interface"
---

<p>perlreapi – Perl regular expression plugin interface</p> <h2>DESCRIPTION</h2>
<p>As of Perl 5.9.5 there is a new interface for plugging and using regular expression engines other than the default one.</p>
<p>Each engine is supposed to provide access to a constant structure of the following format:</p>

<pre>    typedef struct regexp_engine {
        REGEXP* (*comp) (pTHX_
                         const SV * const pattern, const U32 flags);
        I32     (*exec) (pTHX_
                         REGEXP * const rx,
                         char* stringarg,
                         char* strend, char* strbeg,
                         SSize_t minend, SV* sv,
                         void* data, U32 flags);
        char*   (*intuit) (pTHX_
                           REGEXP * const rx, SV *sv,
                           const char * const strbeg,
                           char *strpos, char *strend, U32 flags,
                           struct re_scream_pos_data_s *data);
        SV*     (*checkstr) (pTHX_ REGEXP * const rx);
        void    (*free) (pTHX_ REGEXP * const rx);
        void    (*numbered_buff_FETCH) (pTHX_
                                        REGEXP * const rx,
                                        const I32 paren,
                                        SV * const sv);
        void    (*numbered_buff_STORE) (pTHX_
                                        REGEXP * const rx,
                                        const I32 paren,
                                        SV const * const value);
        I32     (*numbered_buff_LENGTH) (pTHX_
                                         REGEXP * const rx,
                                         const SV * const sv,
                                         const I32 paren);
        SV*     (*named_buff) (pTHX_
                               REGEXP * const rx,
                               SV * const key,
                               SV * const value,
                               U32 flags);
        SV*     (*named_buff_iter) (pTHX_
                                    REGEXP * const rx,
                                    const SV * const lastkey,
                                    const U32 flags);
        SV*     (*qr_package)(pTHX_ REGEXP * const rx);
    #ifdef USE_ITHREADS
        void*   (*dupe) (pTHX_ REGEXP * const rx, CLONE_PARAMS *param);
    #endif
        REGEXP* (*op_comp) (...);
</pre>
<p>When a regexp is compiled, its &quot;engine&quot; field is then set to point at the appropriate structure, so that when it needs to be used Perl can find the right routines to do so.</p>
<p>In order to install a new regexp handler, $^H{regcomp} is set to an integer which (when casted appropriately) resolves to one of these structures. When compiling, the &quot;comp&quot; method is executed, and the resulting &quot;regexp&quot; structure's engine field is expected to point back at the same structure.</p>
<p>The pTHX_ symbol in the definition is a macro used by Perl under threading to provide an extra argument to the routine holding a pointer back to the interpreter that is executing the regexp. So under threading all routines get an extra argument.</p> <h2>Callbacks</h2> <h3>comp</h3>
<pre>    REGEXP* comp(pTHX_ const SV * const pattern, const U32 flags);
</pre>
<p>Compile the pattern stored in &quot;pattern&quot; using the given &quot;flags&quot; and return a pointer to a prepared &quot;REGEXP&quot; structure that can perform the match. See &quot;The REGEXP structure&quot; below for an explanation of the individual fields in the REGEXP struct.</p>
<p>The &quot;pattern&quot; parameter is the scalar that was used as the pattern. Previous versions of Perl would pass two &quot;char*&quot; indicating the start and end of the stringified pattern; the following snippet can be used to get the old parameters:</p>

<pre>    STRLEN plen;
    char*  exp = SvPV(pattern, plen);
    char* xend = exp + plen;
</pre>
<p>Since any scalar can be passed as a pattern, it's possible to implement an engine that does something with an array (&quot;&quot;ook&quot; =~ [ qw/ eek hlagh / ]&quot;) or with the non-stringified form of a compiled regular expression (&quot;&quot;ook&quot; =~ qr/eek/&quot;). Perl's own engine will always stringify everything using the snippet above, but that doesn't mean other engines have to.</p>
<p>The &quot;flags&quot; parameter is a bitfield which indicates which of the &quot;msixpn&quot; flags the regex was compiled with. It also contains additional info, such as if &quot;use locale&quot; is in effect.</p>
<p>The &quot;eogc&quot; flags are stripped out before being passed to the comp routine. The regex engine does not need to know if any of these are set, as those flags should only affect what Perl does with the pattern and its match variables, not how it gets compiled and executed.</p>
<p>By the time the comp callback is called, some of these flags have already had effect (noted below where applicable). However most of their effect occurs after the comp callback has run, in routines that read the &quot;rx-&gt;extflags&quot; field which it populates.</p>
<p>In general the flags should be preserved in &quot;rx-&gt;extflags&quot; after compilation, although the regex engine might want to add or delete some of them to invoke or disable some special behavior in Perl. The flags along with any special behavior they cause are documented below:</p>
<p>The pattern modifiers:</p>
<dl> 
<dt>&quot;/m&quot; - RXf_PMf_MULTILINE</dt> 
<dd>If this is in &quot;rx-&gt;extflags&quot; it will be passed to &quot;Perl_fbm_instr&quot; by &quot;pp_split&quot; which will treat the subject string as a multi-line string.</dd> 
<dt>&quot;/s&quot; - RXf_PMf_SINGLELINE</dt> 
 
<dt>&quot;/i&quot; - RXf_PMf_FOLD</dt> 
 
<dt>&quot;/x&quot; - RXf_PMf_EXTENDED</dt> 
<dd>If present on a regex, &quot;#&quot; comments will be handled differently by the tokenizer in some cases. <p>TODO: Document those cases.</p> </dd> 
<dt>&quot;/p&quot; - RXf_PMf_KEEPCOPY</dt> 
<dd>TODO: Document this</dd> 
<dt>Character set</dt> 
<dd>The character set rules are determined by an enum that is contained in this field. This is still experimental and subject to change, but the current interface returns the rules by use of the in-line function &quot;get_regex_charset(const U32 flags)&quot;. The only currently documented value returned from it is REGEX_LOCALE_CHARSET, which is set if &quot;use locale&quot; is in effect. If present in &quot;rx-&gt;extflags&quot;, &quot;split&quot; will use the locale dependent definition of whitespace when RXf_SKIPWHITE or RXf_WHITE is in effect. ASCII whitespace is defined as per isSPACE, and by the internal macros &quot;is_utf8_space&quot; under UTF-8, and &quot;isSPACE_LC&quot; under &quot;use locale&quot;.</dd>
</dl>
<p>Additional flags:</p>
<dl> 
<dt>RXf_SPLIT</dt> 
<dd>This flag was removed in perl 5.18.0. &quot;split ' '&quot; is now special-cased solely in the parser. RXf_SPLIT is still #defined, so you can test for it. This is how it used to work: <p>If &quot;split&quot; is invoked as &quot;split ' '&quot; or with no arguments (which really means &quot;split(' ', $_)&quot;, see split), Perl will set this flag. The regex engine can then check for it and set the SKIPWHITE and WHITE extflags. To do this, the Perl engine does:</p>  <pre>    if (flags &amp; RXf_SPLIT &amp;&amp; r-&gt;prelen == 1 &amp;&amp; r-&gt;precomp[0] == ' ')
        r-&gt;extflags |= (RXf_SKIPWHITE|RXf_WHITE);
    </pre> </dd>
</dl>
<p>These flags can be set during compilation to enable optimizations in the &quot;split&quot; operator.</p>
<dl> 
<dt>RXf_SKIPWHITE</dt> 
<dd>This flag was removed in perl 5.18.0. It is still #defined, so you can set it, but doing so will have no effect. This is how it used to work: <p>If the flag is present in &quot;rx-&gt;extflags&quot; &quot;split&quot; will delete whitespace from the start of the subject string before it's operated on. What is considered whitespace depends on if the subject is a UTF-8 string and if the &quot;RXf_PMf_LOCALE&quot; flag is set.</p> <p>If RXf_WHITE is set in addition to this flag, &quot;split&quot; will behave like &quot;split &quot; &quot;&quot; under the Perl engine.</p> </dd> 
<dt>RXf_START_ONLY</dt> 
<dd>Tells the split operator to split the target string on newlines (&quot;\n&quot;) without invoking the regex engine. <p>Perl's engine sets this if the pattern is &quot;/^/&quot; (&quot;plen == 1 &amp;&amp; *exp == '^'&quot;), even under &quot;/^/s&quot;; see split. Of course a different regex engine might want to use the same optimizations with a different syntax.</p> </dd> 
<dt>RXf_WHITE</dt> 
<dd>Tells the split operator to split the target string on whitespace without invoking the regex engine. The definition of whitespace varies depending on if the target string is a UTF-8 string and on if RXf_PMf_LOCALE is set. <p>Perl's engine sets this flag if the pattern is &quot;\s+&quot;.</p> </dd> 
<dt>RXf_NULL</dt> 
<dd>Tells the split operator to split the target string on characters. The definition of character varies depending on if the target string is a UTF-8 string. <p>Perl's engine sets this flag on empty patterns, this optimization makes &quot;split //&quot; much faster than it would otherwise be. It's even faster than &quot;unpack&quot;.</p> </dd> 
<dt>RXf_NO_INPLACE_SUBST</dt> 
<dd>Added in perl 5.18.0, this flag indicates that a regular expression might perform an operation that would interfere with inplace substitution. For instance it might contain lookbehind, or assign to non-magical variables (such as $REGMARK and $REGERROR) during matching. &quot;s///&quot; will skip certain optimisations when this is set.</dd>
</dl> <h3>exec</h3>
<pre>    I32 exec(pTHX_ REGEXP * const rx,
             char *stringarg, char* strend, char* strbeg,
             SSize_t minend, SV* sv,
             void* data, U32 flags);
</pre>
<p>Execute a regexp. The arguments are</p>
<dl> 
<dt>rx</dt> 
<dd>The regular expression to execute.</dd> 
<dt>sv</dt> 
<dd>This is the SV to be matched against. Note that the actual char array to be matched against is supplied by the arguments described below; the SV is just used to determine UTF8ness, pos() etc.</dd> 
<dt>strbeg</dt> 
<dd>Pointer to the physical start of the string.</dd> 
<dt>strend</dt> 
<dd>Pointer to the character following the physical end of the string (i.e. the &quot;\0&quot;, if any).</dd> 
<dt>stringarg</dt> 
<dd>Pointer to the position in the string where matching should start; it might not be equal to &quot;strbeg&quot; (for example in a later iteration of &quot;/.../g&quot;).</dd> 
<dt>minend</dt> 
<dd>Minimum length of string (measured in bytes from &quot;stringarg&quot;) that must match; if the engine reaches the end of the match but hasn't reached this position in the string, it should fail.</dd> 
<dt>data</dt> 
<dd>Optimisation data; subject to change.</dd> 
<dt>flags</dt> 
<dd>Optimisation flags; subject to change.</dd>
</dl> <h3>intuit</h3>
<pre>    char* intuit(pTHX_
                REGEXP * const rx,
                SV *sv,
                const char * const strbeg,
                char *strpos,
                char *strend,
                const U32 flags,
                struct re_scream_pos_data_s *data);
</pre>
<p>Find the start position where a regex match should be attempted, or possibly if the regex engine should not be run because the pattern can't match. This is called, as appropriate, by the core, depending on the values of the &quot;extflags&quot; member of the &quot;regexp&quot; structure.</p>
<p>Arguments:</p>

<pre>    rx:     the regex to match against
    sv:     the SV being matched: only used for utf8 flag; the string
            itself is accessed via the pointers below. Note that on
            something like an overloaded SV, SvPOK(sv) may be false
            and the string pointers may point to something unrelated to
            the SV itself.
    strbeg: real beginning of string
    strpos: the point in the string at which to begin matching
    strend: pointer to the byte following the last char of the string
    flags   currently unused; set to 0
    data:   currently unused; set to NULL
</pre> <h3>checkstr</h3>
<pre>    SV* checkstr(pTHX_ REGEXP * const rx);
</pre>
<p>Return a SV containing a string that must appear in the pattern. Used by &quot;split&quot; for optimising matches.</p> <h3>free</h3>
<pre>    void free(pTHX_ REGEXP * const rx);
</pre>
<p>Called by Perl when it is freeing a regexp pattern so that the engine can release any resources pointed to by the &quot;pprivate&quot; member of the &quot;regexp&quot; structure. This is only responsible for freeing private data; Perl will handle releasing anything else contained in the &quot;regexp&quot; structure.</p> <h3>Numbered capture callbacks</h3>
<p>Called to get/set the value of &quot;$`&quot;, &quot;$'&quot;, $&amp; and their named equivalents, ${^PREMATCH}, ${^POSTMATCH} and ${^MATCH}, as well as the numbered capture groups ($1, $2, ...).</p>
<p>The &quot;paren&quot; parameter will be 1 for $1, 2 for $2 and so forth, and have these symbolic values for the special variables:</p>

<pre>    ${^PREMATCH}  RX_BUFF_IDX_CARET_PREMATCH
    ${^POSTMATCH} RX_BUFF_IDX_CARET_POSTMATCH
    ${^MATCH}     RX_BUFF_IDX_CARET_FULLMATCH
    $`            RX_BUFF_IDX_PREMATCH
    $'            RX_BUFF_IDX_POSTMATCH
    $&amp;            RX_BUFF_IDX_FULLMATCH
</pre>
<p>Note that in Perl 5.17.3 and earlier, the last three constants were also used for the caret variants of the variables.</p>
<p>The names have been chosen by analogy with Tie::Scalar methods names with an additional <b>LENGTH</b> callback for efficiency. However named capture variables are currently not tied internally but implemented via magic.</p>
<p><i>numbered_buff_FETCH</i></p>

<pre>    void numbered_buff_FETCH(pTHX_ REGEXP * const rx, const I32 paren,
                             SV * const sv);
</pre>
<p>Fetch a specified numbered capture. &quot;sv&quot; should be set to the scalar to return, the scalar is passed as an argument rather than being returned from the function because when it's called Perl already has a scalar to store the value, creating another one would be redundant. The scalar can be set with &quot;sv_setsv&quot;, &quot;sv_setpvn&quot; and friends, see perlapi.</p>
<p>This callback is where Perl untaints its own capture variables under taint mode (see perlsec). See the &quot;Perl_reg_numbered_buff_fetch&quot; function in <i>regcomp.c</i> for how to untaint capture variables if that's something you'd like your engine to do as well.</p>
<p><i>numbered_buff_STORE</i></p>

<pre>    void    (*numbered_buff_STORE) (pTHX_
                                    REGEXP * const rx,
                                    const I32 paren,
                                    SV const * const value);
</pre>
<p>Set the value of a numbered capture variable. &quot;value&quot; is the scalar that is to be used as the new value. It's up to the engine to make sure this is used as the new value (or reject it).</p>
<p>Example:</p>

<pre>    if (&quot;ook&quot; =~ /(o*)/) {
        # 'paren' will be '1' and 'value' will be 'ee'
        $1 =~ tr/o/e/;
    }
</pre>
<p>Perl's own engine will croak on any attempt to modify the capture variables, to do this in another engine use the following callback (copied from &quot;Perl_reg_numbered_buff_store&quot;):</p>

<pre>    void
    Example_reg_numbered_buff_store(pTHX_
                                    REGEXP * const rx,
                                    const I32 paren,
                                    SV const * const value)
    {
        PERL_UNUSED_ARG(rx);
        PERL_UNUSED_ARG(paren);
        PERL_UNUSED_ARG(value);
        if (!PL_localizing)
            Perl_croak(aTHX_ PL_no_modify);
    }
</pre>
<p>Actually Perl will not <i>always</i> croak in a statement that looks like it would modify a numbered capture variable. This is because the STORE callback will not be called if Perl can determine that it doesn't have to modify the value. This is exactly how tied variables behave in the same situation:</p>

<pre>    package CaptureVar;
    use parent 'Tie::Scalar';
    sub TIESCALAR { bless [] }
    sub FETCH { undef }
    sub STORE { die &quot;This doesn't get called&quot; }
    package main;
    tie my $sv =&gt; &quot;CaptureVar&quot;;
    $sv =~ y/a/b/;
</pre>
<p>Because $sv is &quot;undef&quot; when the &quot;y///&quot; operator is applied to it, the transliteration won't actually execute and the program won't &quot;die&quot;. This is different to how 5.8 and earlier versions behaved since the capture variables were READONLY variables then; now they'll just die when assigned to in the default engine.</p>
<p><i>numbered_buff_LENGTH</i></p>

<pre>    I32 numbered_buff_LENGTH (pTHX_
                              REGEXP * const rx,
                              const SV * const sv,
                              const I32 paren);
</pre>
<p>Get the &quot;length&quot; of a capture variable. There's a special callback for this so that Perl doesn't have to do a FETCH and run &quot;length&quot; on the result, since the length is (in Perl's case) known from an offset stored in &quot;rx-&gt;offs&quot;, this is much more efficient:</p>

<pre>    I32 s1  = rx-&gt;offs[paren].start;
    I32 s2  = rx-&gt;offs[paren].end;
    I32 len = t1 - s1;
</pre>
<p>This is a little bit more complex in the case of UTF-8, see what &quot;Perl_reg_numbered_buff_length&quot; does with is_utf8_string_loclen.</p> <h3>Named capture callbacks</h3>
<p>Called to get/set the value of &quot;%+&quot; and &quot;%-&quot;, as well as by some utility functions in re.</p>
<p>There are two callbacks, &quot;named_buff&quot; is called in all the cases the FETCH, STORE, DELETE, CLEAR, EXISTS and SCALAR Tie::Hash callbacks would be on changes to &quot;%+&quot; and &quot;%-&quot; and &quot;named_buff_iter&quot; in the same cases as FIRSTKEY and NEXTKEY.</p>
<p>The &quot;flags&quot; parameter can be used to determine which of these operations the callbacks should respond to. The following flags are currently defined:</p>
<p>Which Tie::Hash operation is being performed from the Perl level on &quot;%+&quot; or &quot;%+&quot;, if any:</p>

<pre>    RXapif_FETCH
    RXapif_STORE
    RXapif_DELETE
    RXapif_CLEAR
    RXapif_EXISTS
    RXapif_SCALAR
    RXapif_FIRSTKEY
    RXapif_NEXTKEY
</pre>
<p>If &quot;%+&quot; or &quot;%-&quot; is being operated on, if any.</p>

<pre>    RXapif_ONE /* %+ */
    RXapif_ALL /* %- */
</pre>
<p>If this is being called as &quot;re::regname&quot;, &quot;re::regnames&quot; or &quot;re::regnames_count&quot;, if any. The first two will be combined with &quot;RXapif_ONE&quot; or &quot;RXapif_ALL&quot;.</p>

<pre>    RXapif_REGNAME
    RXapif_REGNAMES
    RXapif_REGNAMES_COUNT
</pre>
<p>Internally &quot;%+&quot; and &quot;%-&quot; are implemented with a real tied interface via Tie::Hash::NamedCapture. The methods in that package will call back into these functions. However the usage of Tie::Hash::NamedCapture for this purpose might change in future releases. For instance this might be implemented by magic instead (would need an extension to mgvtbl).</p>
<p><i>named_buff</i></p>

<pre>    SV*     (*named_buff) (pTHX_ REGEXP * const rx, SV * const key,
                           SV * const value, U32 flags);
</pre>
<p><i>named_buff_iter</i></p>

<pre>    SV*     (*named_buff_iter) (pTHX_
                                REGEXP * const rx,
                                const SV * const lastkey,
                                const U32 flags);
</pre> <h3>qr_package</h3>
<pre>    SV* qr_package(pTHX_ REGEXP * const rx);
</pre>
<p>The package the qr// magic object is blessed into (as seen by &quot;ref qr//&quot;). It is recommended that engines change this to their package name for identification regardless of if they implement methods on the object.</p>
<p>The package this method returns should also have the internal &quot;Regexp&quot; package in its @ISA. &quot;qr//-&gt;isa(&quot;Regexp&quot;)&quot; should always be true regardless of what engine is being used.</p>
<p>Example implementation might be:</p>

<pre>    SV*
    Example_qr_package(pTHX_ REGEXP * const rx)
    {
        PERL_UNUSED_ARG(rx);
        return newSVpvs(&quot;re::engine::Example&quot;);
    }
</pre>
<p>Any method calls on an object created with &quot;qr//&quot; will be dispatched to the package as a normal object.</p>

<pre>    use re::engine::Example;
    my $re = qr//;
    $re-&gt;meth; # dispatched to re::engine::Example::meth()
</pre>
<p>To retrieve the &quot;REGEXP&quot; object from the scalar in an XS function use the &quot;SvRX&quot; macro, see &quot;REGEXP Functions&quot; in perlapi.</p>

<pre>    void meth(SV * rv)
    PPCODE:
        REGEXP * re = SvRX(sv);
</pre> <h3>dupe</h3>
<pre>    void* dupe(pTHX_ REGEXP * const rx, CLONE_PARAMS *param);
</pre>
<p>On threaded builds a regexp may need to be duplicated so that the pattern can be used by multiple threads. This routine is expected to handle the duplication of any private data pointed to by the &quot;pprivate&quot; member of the &quot;regexp&quot; structure. It will be called with the preconstructed new &quot;regexp&quot; structure as an argument, the &quot;pprivate&quot; member will point at the <b>old</b> private structure, and it is this routine's responsibility to construct a copy and return a pointer to it (which Perl will then use to overwrite the field as passed to this routine.)</p>
<p>This allows the engine to dupe its private data but also if necessary modify the final structure if it really must.</p>
<p>On unthreaded builds this field doesn't exist.</p> <h3>op_comp</h3>
<p>This is private to the Perl core and subject to change. Should be left null.</p> <h2>The REGEXP structure</h2>
<p>The REGEXP struct is defined in <i>regexp.h</i>. All regex engines must be able to correctly build such a structure in their &quot;comp&quot; routine.</p>
<p>The REGEXP structure contains all the data that Perl needs to be aware of to properly work with the regular expression. It includes data about optimisations that Perl can use to determine if the regex engine should really be used, and various other control info that is needed to properly execute patterns in various contexts, such as if the pattern anchored in some way, or what flags were used during the compile, or if the program contains special constructs that Perl needs to be aware of.</p>
<p>In addition it contains two fields that are intended for the private use of the regex engine that compiled the pattern. These are the &quot;intflags&quot; and &quot;pprivate&quot; members. &quot;pprivate&quot; is a void pointer to an arbitrary structure, whose use and management is the responsibility of the compiling engine. Perl will never modify either of these values.</p>

<pre>    /* copied from: regexp.h */
    typedef struct regexp {
        /*----------------------------------------------------------------------
         * Fields required for compatibility with SV types
         */
        _XPV_HEAD;
        /*----------------------------------------------------------------------
         * Operational fields
         */
        const struct regexp_engine* engine; /* what engine created this regexp? */
        REGEXP *mother_re; /* what re is this a lightweight copy of? */
        HV *paren_names;   /* Optional hash of paren names */
        /*----------------------------------------------------------------------
         * Information about the match that the perl core uses to manage things
         */
        /* see comment in regcomp_internal.h about branch reset to understand
           the distinction between physical and logical capture buffers */
        U32 nparens;                    /* physical number of capture buffers */
        U32 logical_nparens;            /* logical_number of capture buffers */
        I32 *logical_to_parno;          /* map logical parno to first physical */
        I32 *parno_to_logical;          /* map every physical parno to logical */
        I32 *parno_to_logical_next;     /* map every physical parno to the next
                                           physical with the same logical id */
        SSize_t maxlen;    /* maximum possible number of chars in string to match */
        SSize_t minlen;    /* minimum possible number of chars in string to match */
        SSize_t minlenret; /* minimum possible number of chars in $&amp; */
        STRLEN gofs;       /* chars left of pos that we search from */
                           /* substring data about strings that must appear in
                            * the final match, used for optimisations */
        struct reg_substr_data *substrs;
        /* private engine specific data */
        void *pprivate;    /* Data private to the regex engine which
                            * created this object. */
        U32 extflags;      /* Flags used both externally and internally */
        U32 intflags;      /* Engine Specific Internal flags */
        /*----------------------------------------------------------------------
         * Data about the last/current match. These are modified during matching
         */
        U32 lastparen;           /* highest close paren matched ($+) */
        U32 lastcloseparen;      /* last close paren matched ($^N) */
        regexp_paren_pair *offs; /* Array of offsets for (@-) and (@+) */
        char **recurse_locinput; /* used to detect infinite recursion, XXX: move to internal */
        /*---------------------------------------------------------------------- */
        /* offset from wrapped to the start of precomp */
        PERL_BITFIELD32 pre_prefix:4;
        /* original flags used to compile the pattern, may differ from
         * extflags in various ways */
        PERL_BITFIELD32 compflags:9;
        /*---------------------------------------------------------------------- */
        char *subbeg;       /* saved or original string so \digit works forever. */
        SV_SAVED_COPY       /* If non-NULL, SV which is COW from original */
        SSize_t sublen;     /* Length of string pointed by subbeg */
        SSize_t suboffset;  /* byte offset of subbeg from logical start of str */
        SSize_t subcoffset; /* suboffset equiv, but in chars (for @-/@+) */
        /*----------------------------------------------------------------------
         * More Operational fields
         */
        CV *qr_anoncv;      /* the anon sub wrapped round qr/(?{..})/ */
    } regexp;
</pre>
<p>Most of the fields contained in this structure are accessed via macros with a prefix of &quot;RX_&quot; or &quot;RXp_&quot;. The fields are discussed in more detail below:</p> <h3>&quot;engine&quot;</h3>
<p>This field points at a &quot;regexp_engine&quot; structure which contains pointers to the subroutines that are to be used for performing a match. It is the compiling routine's responsibility to populate this field before returning the regexp object.</p>
<p>Internally this is set to &quot;NULL&quot; unless a custom engine is specified in $^H{regcomp}, Perl's own set of callbacks can be accessed in the struct pointed to by &quot;RE_ENGINE_PTR&quot;.</p> <h3>&quot;mother_re&quot;</h3>
<p>This is a pointer to another struct regexp which this one was derived from. &quot;qr//&quot; objects means that the same regexp pattern can be used in different contexts at the same time, and as long as match status information is stored in the structure (there are plans to change this eventually) we need to support having multiple copies of the structure in use at the same time. The fields related to the regexp program itself are copied from the mother_re, and owned by the mother_re, whereas the match state variables are owned by the struct itself.</p> <h3>&quot;extflags&quot;</h3>
<p>This will be used by Perl to see what flags the regexp was compiled with, this will normally be set to the value of the flags parameter by the comp callback. See the comp documentation for valid flags.</p> <h3>&quot;minlen&quot; &quot;minlenret&quot;</h3>
<p>The minimum string length (in characters) required for the pattern to match. This is used to prune the search space by not bothering to match any closer to the end of a string than would allow a match. For instance there is no point in even starting the regex engine if the minlen is 10 but the string is only 5 characters long. There is no way that the pattern can match.</p>
<p>&quot;minlenret&quot; is the minimum length (in characters) of the string that would be found in $&amp; after a match.</p>
<p>The difference between &quot;minlen&quot; and &quot;minlenret&quot; can be seen in the following pattern:</p>

<pre>    /ns(?=\d)/
</pre>
<p>where the &quot;minlen&quot; would be 3 but &quot;minlenret&quot; would only be 2 as the \d is required to match but is not actually included in the matched content. This distinction is particularly important as the substitution logic uses the &quot;minlenret&quot; to tell if it can do in-place substitutions (these can result in considerable speed-up).</p> <h3>&quot;gofs&quot;</h3>
<p>Left offset from <b>pos()</b> to start match at.</p> <h3>&quot;substrs&quot;</h3>
<p>Substring data about strings that must appear in the final match. This is currently only used internally by Perl's engine, but might be used in the future for all engines for optimisations.</p> <h3>&quot;nparens&quot;, &quot;logical_nparens&quot;</h3>
<p>These fields are used to keep track of the number of physical and logical paren capture groups there are in the pattern, which may differ if the pattern includes the use of the branch reset construct &quot;(?| ... | ... )&quot;. For instance the pattern &quot;/(?|(foo)|(bar))/&quot; contains two physical capture buffers, but only one logical capture buffer. Most internals logic in the regex engine uses the physical capture buffer ids, but the user exposed logic uses logical capture buffer ids. See the next section for data-structures that allow mapping from one to the other.</p> <h3>&quot;logical_to_parno&quot;, &quot;parno_to_logical&quot;, &quot;parno_to_logical_next&quot;</h3>
<p>These fields facilitate mapping between logical and physical capture buffer numbers. &quot;logical_to_parno&quot; is an array whose Kth element contains the lowest physical capture buffer id for the Kth logical capture buffer. &quot;parno_to_logical&quot; is an array whose Kth element contains the logical capture buffer associated with the Kth physical capture buffer. &quot;parno_to_logical_next&quot; is an array whose Kth element contains the next physical capture buffer with the same logical id, or 0 if there is none.</p>
<p>Note that all three of these arrays are ONLY populated when the pattern includes the use of the branch reset concept. Patterns which do not use branch-reset effectively have a 1:1 to mapping between logical and physical so there is no need for this meta-data.</p>
<p>The following table gives an example of how this works.</p>

<pre>     Pattern /(a) (?| (b) (c) (d) | (e) (f) | (g) ) (h)/
     Logical: $1      $2  $3  $4    $2  $3    $2    $5
     Physical: 1       2   3   4     5   6     7     8
     Next:     0       5   6   0     7   0     0     0
</pre>
<p>Also note that the 0th element of any of these arrays is not used as it represents the &quot;entire pattern&quot;.</p> <h3>&quot;lastparen&quot;, and &quot;lastcloseparen&quot;</h3>
<p>These fields are used to keep track of: which was the highest paren to be closed (see &quot;$+&quot; in perlvar); and which was the most recent paren to be closed (see &quot;$^N&quot; in perlvar).</p> <h3>&quot;intflags&quot;</h3>
<p>The engine's private copy of the flags the pattern was compiled with. Usually this is the same as &quot;extflags&quot; unless the engine chose to modify one of them.</p> <h3>&quot;pprivate&quot;</h3>
<p>A void* pointing to an engine-defined data structure. The Perl engine uses the &quot;regexp_internal&quot; structure (see &quot;Base Structures&quot; in perlreguts) but a custom engine should use something else.</p> <h3>&quot;offs&quot;</h3>
<p>A &quot;regexp_paren_pair&quot; structure which defines offsets into the string being matched which correspond to the $&amp; and $1, $2 etc. captures, the &quot;regexp_paren_pair&quot; struct is defined as follows:</p>

<pre>    typedef struct regexp_paren_pair {
        I32 start;
        I32 end;
    } regexp_paren_pair;
</pre>
<p>If &quot;-&gt;offs[num].start&quot; or &quot;-&gt;offs[num].end&quot; is -1 then that capture group did not match. &quot;-&gt;offs[0].start/end&quot; represents $&amp; (or &quot;${^MATCH}&quot; under &quot;/p&quot;) and &quot;-&gt;offs[paren].end&quot; matches $$paren where $paren = 1&gt;.</p> <h3>&quot;RX_PRECOMP&quot; &quot;RX_PRELEN&quot;</h3>
<p>Used for optimisations. &quot;RX_PRECOMP&quot; holds a copy of the pattern that was compiled and &quot;RX_PRELEN&quot; its length. When a new pattern is to be compiled (such as inside a loop) the internal &quot;regcomp&quot; operator checks if the last compiled &quot;REGEXP&quot;'s &quot;RX_PRECOMP&quot; and &quot;RX_PRELEN&quot; are equivalent to the new one, and if so uses the old pattern instead of compiling a new one.</p>
<p>In older perls these two macros were actually fields in the structure with the names &quot;precomp&quot; and &quot;prelen&quot; respectively.</p> <h3>&quot;paren_names&quot;</h3>
<p>This is a hash used internally to track named capture groups and their offsets. The keys are the names of the buffers the values are dualvars, with the IV slot holding the number of buffers with the given name and the pv being an embedded array of I32. The values may also be contained independently in the data array in cases where named backreferences are used.</p> <h3>&quot;substrs&quot;</h3>
<p>Holds information on the longest string that must occur at a fixed offset from the start of the pattern, and the longest string that must occur at a floating offset from the start of the pattern. Used to do Fast-Boyer-Moore searches on the string to find out if its worth using the regex engine at all, and if so where in the string to search.</p> <h3>&quot;subbeg&quot; &quot;sublen&quot; &quot;saved_copy&quot; &quot;suboffset&quot; &quot;subcoffset&quot;</h3>
<p>Used during the execution phase for managing search and replace patterns, and for providing the text for $&amp;, $1 etc. &quot;subbeg&quot; points to a buffer (either the original string, or a copy in the case of RX_MATCH_COPIED(rx_sv)), and &quot;sublen&quot; is the length of the buffer. The &quot;RX_OFFS_START(rx_sv,n)&quot; and &quot;RX_OFFS_END(rx_sv,n)&quot; macros index into this buffer. as does the data structure returned by RX_OFFSp(rx_sv) but you should not use that directly.</p>
<p>In the presence of the &quot;REXEC_COPY_STR&quot; flag, but with the addition of the &quot;REXEC_COPY_SKIP_PRE&quot; or &quot;REXEC_COPY_SKIP_POST&quot; flags, an engine can choose not to copy the full buffer (although it must still do so in the presence of &quot;RXf_PMf_KEEPCOPY&quot; or the relevant bits being set in &quot;PL_sawampersand&quot;). In this case, it may set &quot;suboffset&quot; to indicate the number of bytes from the logical start of the buffer to the physical start (i.e. &quot;subbeg&quot;). It should also set &quot;subcoffset&quot;, the number of characters in the offset. The latter is needed to support &quot;@-&quot; and &quot;@+&quot; which work in characters, not bytes.</p> <h3>&quot;RX_WRAPPED&quot; &quot;RX_WRAPLEN&quot;</h3>
<p>Macros which access the string the &quot;qr//&quot; stringifies to. The Perl engine for example stores &quot;(?^:eek)&quot; in the case of &quot;qr/eek/&quot;.</p>
<p>When using a custom engine that doesn't support the &quot;(?:)&quot; construct for inline modifiers, it's probably best to have &quot;qr//&quot; stringify to the supplied pattern, note that this will create undesired patterns in cases such as:</p>

<pre>    my $x = qr/a|b/;  # &quot;a|b&quot;
    my $y = qr/c/i;   # &quot;c&quot;
    my $z = qr/$x$y/; # &quot;a|bc&quot;
</pre>
<p>There's no solution for this problem other than making the custom engine understand a construct like &quot;(?:)&quot;.</p> <h3>RX_REFCNT()</h3>
<p>The number of times the structure is referenced. When this falls to 0, the regexp is automatically freed by a call to &quot;pregfree&quot;. This should be set to 1 in each engine's &quot;comp&quot; routine. Note that in older perls this was a member in the struct called &quot;refcnt&quot; but in more modern perls where the regexp structure was unified with the SV structure this is an alias to <b>SvREFCNT()</b>.</p> <h2>HISTORY</h2>
<p>Originally part of perlreguts.</p> <h2>AUTHORS</h2>
<p>Originally written by Yves Orton, expanded by Ævar Arnfjörð Bjarmason.</p> <h2>LICENSE</h2>
<p>Copyright 2006 Yves Orton and 2007 Ævar Arnfjörð Bjarmason.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
