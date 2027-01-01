---
title: "XS::Parse::Keyword(3)"
name: "xs-parse-keyword"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-parse-keyword/"
description: "\"XS::Parse::Keyword\" – XS functions to assist in parsing keyword syntax"
---

<p>&quot;XS::Parse::Keyword&quot; – XS functions to assist in parsing keyword syntax</p> <h2>DESCRIPTION</h2>
<p>This module provides some XS functions to assist in writing syntax modules that provide new perl-visible syntax, primarily for authors of keyword plugins using the &quot;PL_keyword_plugin&quot; hook mechanism. It is unlikely to be of much use to anyone else; and highly unlikely to be any use when writing perl code using these. Unless you are writing a keyword plugin using XS, this module is not for you.</p>
<p>This module is also currently experimental, and the design is still evolving and subject to change. Later versions may break ABI compatibility, requiring changes or at least a rebuild of any module that depends on it.</p> <h2>XS FUNCTIONS</h2> <h3>boot_xs_parse_keyword</h3>
<pre>   void boot_xs_parse_keyword(double ver);
</pre>
<p>Call this function from your &quot;BOOT&quot; section in order to initialise the module and parsing hooks.</p>
<p><i>ver</i> should either be 0 or a decimal number for the module version requirement; e.g.</p>

<pre>   boot_xs_parse_keyword(0.14);
</pre> <h3>register_xs_parse_keyword</h3>
<pre>   void register_xs_parse_keyword(const char *keyword,
     const struct XSParseKeywordHooks *hooks, void *hookdata);
</pre>
<p>This function installs a set of parsing hooks to be associated with the given keyword. Such a keyword will then be handled automatically by a keyword parser installed by &quot;XS::Parse::Keyword&quot; itself.</p> <h2>PARSE HOOKS</h2>
<p>The &quot;XSParseKeywordHooks&quot; structure provides the following hook stages, which are invoked in the given order.</p> <h3>flags</h3>
<p>The following flags are defined:</p>
<dl> 
<dt>&quot;XPK_FLAG_EXPR&quot;</dt> 
<dd>The parse or build function is expected to return &quot;KEYWORD_PLUGIN_EXPR&quot;.</dd> 
<dt>&quot;XPK_FLAG_STMT&quot;</dt> 
<dd>The parse or build function is expected to return &quot;KEYWORD_PLUGIN_STMT&quot;. <p>These two flags are largely for the benefit of giving static information at registration time to assist static parsing or other related tasks to know what kind of grammatical element this keyword will produce.</p> </dd> 
<dt>&quot;XPK_FLAG_AUTOSEMI&quot;</dt> 
<dd>The syntax forms a complete statement, which should be followed by a statement separator semicolon (&quot;;&quot;). This semicolon is optional at the end of a block. <p>The semicolon, if present, will be consumed automatically.</p> </dd> 
<dt>&quot;XPK_FLAG_BLOCKSCOPE&quot;</dt> 
<dd>The entire parse and build process will be wrapped in a pair of block_start() and block_end() calls. This ensures that, for example, any newly-introduced lexical variables do not escape from the scope of the syntax created by the keyword.</dd> 
<dt>&quot;XPK_FLAG_PERMIT_LEXICAL&quot;</dt> 
<dd>The keyword permits a prefixed &quot;my&quot;, for the author to indicate that it should have lexical effect. Typically this would only make sense for keywords that declare some new named entity, where normally that keyword's entity is named in the symbol table instead. <p>At &quot;parse&quot; and &quot;build&quot; time, this fact will be indicated by &quot;PL_parser-&gt;in_my&quot; being set to the &quot;KEY_my&quot; value, rather than its usual zero.</p> <p>This flag is silently ignored on versions of Perl before 5.16, because on earlier versions the &quot;my&quot; prefix-detecting workaround causes seemingly-unrelated parse failures in <i>utf8.pm</i>.</p> </dd>
</dl> <h3>The &quot;permit&quot; Stage</h3>
<pre>   const char *permit_hintkey;
   bool (*permit) (pTHX_ void *hookdata);
</pre>
<p>Called by the installed keyword parser hook which is used to handle keywords registered by &quot;register_xs_parse_keyword&quot;.</p>
<p>As a shortcut for the common case, the &quot;permit_hintkey&quot; may point to a string to look up from the hints hash. If the given key name is not found in the hints hash then the keyword is not permitted. If the key is present then the &quot;permit&quot; function is invoked as normal.</p>
<p>If not rejected by a hint key that was not found in the hints hash, the function part of the stage is called next and should inspect whether the keyword is permitted at this time perhaps by inspecting other lexical clues, and return true only if the keyword is permitted.</p>
<p>Both the string and the function are optional. Either or both may be present. If neither is present then the keyword is always permitted - which is likely not what you wanted to do.</p> <h3>The &quot;check&quot; Stage</h3>
<pre>   void (*check)(pTHX_ void *hookdata);
</pre>
<p>Invoked once the keyword has been permitted. If present, this hook function can check the surrounding lexical context, state, or other information and throw an exception if it is unhappy that the keyword should apply in this position.</p> <h3>The &quot;parse&quot; Stage</h3>
<p>This stage is invoked once the keyword has been checked, and actually parses the incoming text into an optree. It is implemented by calling the <b>first</b> of the following function pointers which is not NULL. The invoked function may optionally build an optree to represent the parsed syntax, and place it into the variable addressed by &quot;out&quot;. If it does not, then a simple &quot;OP_NULL&quot; will be constructed in its place.</p>
<p>lex_read_space() is called both before and after this stage is invoked, so in many simple cases the hook function itself does not need to bother with it.</p>

<pre>   int (*parse)(pTHX_ OP **out, void *hookdata);
</pre>
<p>If present, this should consume text from the parser buffer by invoking &quot;lex_*&quot; or &quot;parse_*&quot; functions and eventually return a &quot;KEYWORD_PLUGIN_*&quot; result value.</p>
<p>This is the most generic and powerful of the options, but requires the most amount of implementation work.</p>

<pre>   int (*build)(pTHX_ OP **out, XSParseKeywordPiece *args[], size_t nargs, void *hookdata);
</pre>
<p>If &quot;parse&quot; is not present, this is called instead after parsing a sequence of arguments, of types given by the <i>pieces</i> field; which should be a zero- terminated array of piece types.</p>
<p>This alternative is somewhat less generic and powerful than providing &quot;parse&quot; yourself, but involves much less parsing work and is shorter and easier to implement.</p>

<pre>   int (*build1)(pTHX_ OP **out, XSParseKeywordPiece *arg0, void *hookdata);
</pre>
<p>If neither &quot;parse&quot; nor &quot;build&quot; are present, this is called as a simpler variant of &quot;build&quot; when only a single argument is required. It takes its type from the &quot;piece1&quot; field instead.</p> <h2>PIECES AND PIECE TYPES</h2>
<p>When using the &quot;build&quot; or &quot;build1&quot; alternatives for the &quot;parse&quot; phase, the actual syntax is parsed automatically by this module, according to the specification given by the <i>pieces</i> or <i>piece1</i> field. The result of that parsing step is placed into the <i>args</i> or <i>arg0</i> parameter to the invoked function, using a &quot;struct&quot; type consisting of the following fields:</p>

<pre>   typedef struct {
      union {
         OP *op;
         CV *cv;
         SV *sv;
         int i;
         struct {
            SV *name;
            SV *value;
         } attr;
         PADOFFSET padix;
         struct XSParseInfixInfo *infix;
      };
      int line;
   } XSParseKeywordPiece;
</pre>
<p>Which field of the anonymous union is set depends on the type of the piece. The <i>line</i> field contains the line number of the source file where parsing of that piece began.</p>
<p>Some piece types are &quot;atomic&quot;, whose definition is self-contained. Others are structural, defined in terms of inner pieces. Together these form an entire tree-shaped definition of the syntax that the keyword expects to find.</p>
<p>Atomic types generally provide exactly one argument into the list of <i>args</i> (with the exception of literal matches, which do not provide anything). Structural types may provide an initial argument themselves, followed by a list of the values of each sub-piece they contained inside them. Thus, while the data structure defining the syntax shape is a tree, the argument values it parses into is passed as a flat array to the &quot;build&quot; function.</p>
<p>Some structural types need to be able to determine whether or not syntax relating some optional part of them is present in the incoming source text. In this case, the pieces relating to those optional parts must support &quot;probing&quot;. This ability is also noted below.</p>
<p>Many of the atomic piece types have a variant which is optional; if the given input does not look like the expected syntax for the piece type then an &quot;_OPT&quot;-suffixed version of the type will instead yield &quot;NULL&quot; in its result pointer.</p>
<p>The type of each piece should be one of the following macro values.</p> <h3>XPK_BLOCK</h3>
<p><i>atomic, can probe, emits op.</i></p>

<pre>   XPK_BLOCK
</pre>
<p>A brace-delimited block of code is expected, passed as an optree in the <i>op</i> field. This will be parsed as a block within the current function scope.</p>
<p>This can be probed by checking for the presence of an open-brace (&quot;{&quot;) character.</p>
<p>Be careful defining grammars with this because an open-brace is also a valid character to start a term expression, for example. Given a choice between &quot;XPK_BLOCK&quot; and &quot;XPK_TERMEXPR&quot;, either of them could try to consume such code as</p>

<pre>   { 123, 456 }
</pre> <h3>XPK_BLOCK_VOIDCTX, XPK_BLOCK_SCALARCTX, XPK_BLOCK_LISTCTX</h3>
<p>Variants of &quot;XPK_BLOCK&quot; which wrap a void, scalar or list-context scope around the block.</p> <h3>XPK_PREFIXED_BLOCK</h3>
<p><i>structural, emits op.</i></p>

<pre>   XPK_PREFIXED_BLOCK(pieces ...)
</pre>
<p>Some pieces are expected, followed by a brace-delimited block of code, which is passed as an optree in the <i>op</i> field. The prefix pieces are parsed first, and their results are passed before the block itself.</p>
<p>The entire sequence, including the prefix items, is contained within a pair of block_start() / block_end() calls. This permits the prefix pieces to introduce new items into the lexical scope of the block - for example by the use of &quot;XPK_LEXVAR_MY&quot;.</p>
<p>A call to intro_my() is automatically made at the end of the prefix pieces, before the block itself is parsed, ensuring any new lexical variables are now visible.</p>
<p>In addition, the following extra piece types are recognised here:</p>
<dl> 
<dt>XPK_SETUP</dt> 
<dd> <pre>   void setup(pTHX_ void *hookdata);
   XPK_SETUP(&amp;setup)
    </pre> <p><i>atomic, emits nothing.</i></p> <p>This piece type runs a function given by pointer. Typically this function may be used to introduce new lexical state into the parser, or in some other way have some side-effect on the parsing context of the block to be parsed.</p> </dd>
</dl> <h3>XPK_PREFIXED_BLOCK_ENTERLEAVE</h3>
<p>A variant of &quot;XPK_PREFIXED_BLOCK&quot; which additionally wraps the entire parsing operation, including the block_start(), block_end() and any calls to &quot;XPK_SETUP&quot; functions, within a &quot;ENTER&quot;/&quot;LEAVE&quot; pair.</p>
<p>This should not make a difference to the standard parser pieces provided here, but may be useful behaviour for the code in the setup function, especially if it wishes to modify parser state and use the savestack to ensure it is restored again when parsing has finished.</p> <h3>XPK_ANONSUB</h3>
<p><i>atomic, emits cv.</i></p>
<p>A brace-delimited block of code is expected, and assembled into the body of a new anonymous subroutine. This will be passed as a protosub CV in the <i>cv</i> field.</p> <h3>XPK_STAGED_ANONSUB</h3>
<pre>   XPK_STAGED_ANONSUB(stages ...)
</pre>
<p><i>structural, emits cv.</i></p>
<p>A variant of &quot;XPK_ANONSUB&quot; which accepts additional function pointers to be invoked at various points during parsing and compilation. These can be used to interrupt the normal parsing in a manner similar to XS::Parse::Sublike, though currently somewhat less flexibly.</p>
<p>The <i>stages</i> list may contain elements of the following types. Not every stage must be present, but any that are present must be in the following order. Multiple copies of each stage are permitted; they are invoked in the written order, with parser code happening inbetween.</p>
<dl> 
<dt>XPK_ANONSUB_PREPARE</dt> 
<dd> <pre>   XPK_ANONSUB_PREPARE(&amp;callback)
    </pre> <p><i>atomic, emits nothing.</i></p> <p>Invokes the callback before start_subparse().</p> </dd> 
<dt>XPK_ANONSUB_START</dt> 
<dd> <pre>   XPK_ANONSUB_START(&amp;callback)
    </pre> <p><i>atomic, emits nothing.</i></p> <p>Invokes the callback after block_start() but before parsing the actual block contents.</p> </dd> 
<dt>XPK_ANONSUB_END</dt> 
<dd> <pre>   OP *op_wrapper_callback(pTHX_ OP *o, void *hookdata);
   XPK_ANONSUB_END(&amp;op_wrapper_callback)
    </pre> <p><i>atomic, emits nothing.</i></p> <p>Invokes the callback after parsing the block contents but before calling block_end(). The callback may modify the optree if required and return a new one.</p> </dd> 
<dt>XPK_ANONSUB_WRAP</dt> 
<dd> <pre>   XPK_ANONSUB_WRAP(&amp;op_wrapper_callback)
    </pre> <p><i>atomic, emits nothing.</i></p> <p>Invokes the callback after block_end() but before passing the optree to newATTRSUB(). The callback may modify the optree if required and return a new one.</p> </dd>
</dl> <h3>XPK_ARITHEXPR. XPK_ARITHEXPR_OPT</h3>
<p><i>atomic, emits op.</i></p>

<pre>   XPK_ARITHEXPR
</pre>
<p>An arithmetic expression is expected, parsed using parse_arithexpr(), and passed as an optree in the <i>op</i> field.</p> <h3>XPK_ARITHEXPR_VOIDCTX, XPK_ARITHEXPR_OPT</h3> <h3>XPK_ARITHEXPR_SCALARCTX, XPK_ARITHEXPR_SCALARCTX_OPT</h3>
<p>Variants of &quot;XPK_ARITHEXPR&quot; which puts the expression in void or scalar context.</p> <h3>XPK_TERMEXPR, XPK_TERMEXPR_OPT</h3>
<p><i>atomic, emits op.</i></p>

<pre>   XPK_TERMEXPR
</pre>
<p>A term expression is expected, parsed using parse_termexpr(), and passed as an optree in the <i>op</i> field.</p> <h3>XPK_TERMEXPR_VOIDCTX, XPK_TERMEXPR_VOIDCTX</h3> <h3>XPK_TERMEXPR_SCALARCTX, XPK_TERMEXPR_SCALARCTX_OPT</h3>
<p>Variants of &quot;XPK_TERMEXPR&quot; which puts the expression in void or scalar context.</p> <h3>XPK_LISTEXPR, XPK_LISTEXPR_OPT</h3>
<p><i>atomic, emits op.</i></p>

<pre>   XPK_LISTEXPR
</pre>
<p>A list expression is expected, parsed using parse_listexpr(), and passed as an optree in the <i>op</i> field.</p> <h3>XPK_LISTEXPR_LISTCTX, XPK_LISTEXPR_LISTCTX_OPT</h3>
<p>Variant of &quot;XPK_LISTEXPR&quot; which puts the expression in list context.</p> <h3>XPK_PREFIXED_TERMEXPR_ENTERLEAVE, XPK_PREFIXED_LISTEXPR_ENTERLEAVE</h3>
<pre>   XPK_PREFIXED_TERMEXPR_ENTERLEAVE(pieces ...)
   XPK_PREFIXED_LISTEXPR_ENTERLEAVE(pieces ...)
</pre>
<p>Variants of &quot;XPK_TERMEXPR&quot; or &quot;XPK_LISTEXPR&quot; which expect a sequence pieces first before it parses a term expression, similar to how &quot;XPK_PREFIXED_BLOCK_ENTERLEAVE&quot; works. The entire operation is wrapped in an &quot;ENTER&quot;/&quot;LEAVE&quot; pair.</p>
<p>These are intended just for use of &quot;XPK_SETUP&quot; pieces as prefixes. Any other pieces which actually parse real input are likely to cause overly-complex, subtle, or outright ambiguous grammars, and should be avoided.</p> <h3>XPK_IDENT, XPK_IDENT_OPT</h3>
<p><i>atomic, can probe, emits sv.</i></p>
<p>A bareword identifier name is expected, and passed as an SV containing a PV in the <i>sv</i> field. An identifier is not permitted to contain a double colon (&quot;::&quot;).</p> <h3>XPK_PACKAGENAME, XPK_PACKAGENAME_OPT</h3>
<p><i>atomic, can probe, emits sv.</i></p>
<p>A bareword package name is expected, and passed as an SV containing a PV in the <i>sv</i> field. A package name is similar to an identifier, except it permits double colons in the middle.</p> <h3>XPK_LEXVARNAME</h3>
<p><i>atomic, emits sv.</i></p>

<pre>   XPK_LEXVARNAME(kind)
</pre>
<p>A lexical variable name is expected, and passed as an SV containing a PV in the <i>sv</i> field. The &quot;kind&quot; argument specifies what kinds of variable are permitted, and should be a bitmask of one or more bits from &quot;XPK_LEXVAR_SCALAR&quot;, &quot;XPK_LEXVAR_ARRAY&quot; and &quot;XPK_LEXVAR_HASH&quot;. A convenient shortcut &quot;XPK_LEXVAR_ANY&quot; permits all three.</p> <h3>XPK_ATTRIBUTES</h3>
<p><i>atomic, emits i followed by more args.</i></p>
<p>A list of &quot;:&quot;-prefixed attributes is expected, in the same format as sub or variable attributes. An optional leading &quot;:&quot; indicates the presence of attributes, then one or more of them are parsed. Attributes may be optionally separated by additional &quot;:&quot;s, but this is not required.</p>
<p>Each attribute is expected to be an identifier name, followed by an optional value wrapped in parentheses. Whitespace is <b>NOT</b> permitted between the name and value, as per standard Perl parsing rules.</p>

<pre>   :attrname
   :attrname(value)
</pre>
<p>The <i>i</i> field indicates how many attributes were found. That number of additional arguments are then passed, each containing two SVs in the <i>attr.name</i> and <i>attr.value</i> fields. This number may be zero.</p>
<p>It is not an error for there to be no attributes present, or for the optional colon to be missing. In this case <i>i</i> will be set to zero.</p> <h3>XPK_VSTRING, XPK_VSTRING_OPT</h3>
<p><i>atomic, can probe, emits sv.</i></p>
<p>A version string is expected, of the form &quot;v1.234&quot; including the leading &quot;v&quot; character. It is passed as a version SV object in the <i>sv</i> field.</p> <h3>XPK_LEXVAR</h3>
<p><i>atomic, emits padix.</i></p>

<pre>   XPK_LEXVAR(kind)
</pre>
<p>A lexical variable name is expected and looked up from the current pad. The resulting pad index is passed in the <i>padix</i> field. No error happens if the variable is not found; the value &quot;NOT_IN_PAD&quot; is passed instead.</p>
<p>The &quot;kind&quot; argument specifies what kinds of variable are permitted, as per &quot;XPK_LEXVARNAME&quot;.</p> <h3>XPK_LEXVAR_MY</h3>
<p><i>atomic, emits padix.</i></p>

<pre>   XPK_LEXVAR_MY(kind)
</pre>
<p>A lexical variable name is expected, added to the current pad as if specified in a &quot;my&quot; expression, and passed as the pad index in the <i>padix</i> field.</p>
<p>The &quot;kind&quot; argument specifies what kinds of variable are permitted, as per &quot;XPK_LEXVARNAME&quot;.</p> <h3>XPK_COMMA, XPK_COLON, XPK_EQUALS</h3>
<p><i>atomic, can probe, emits nothing.</i></p>
<p>A literal character (&quot;,&quot;, &quot;:&quot; or &quot;=&quot;) is expected. No argument value is passed.</p> <h3>XPK_AUTOSEMI</h3>
<p><i>atomic, emits nothing.</i></p>
<p>A literal semicolon (&quot;;&quot;) as a statement terminator is optionally expected. If the next token is a closing brace to indicate the end of a block, then a semicolon is not required. If anything else is encountered an error will be raised.</p>
<p>This piece type is the same as specifying the &quot;XPK_FLAG_AUTOSEMI&quot;. It is useful to put at the end of a sequence that forms part of a choice of syntax, where some forms indicate a statement ending in a semicolon, whereas others may end in a full block that does not need one.</p> <h3>XPK_INFIX_*</h3>
<p><i>atomic, can probe, emits infix.</i></p>
<p>An infix operator as recognised by XS::Parse::Infix. The returned pointer points to a structure allocated by &quot;XS::Parse::Infix&quot; describing the operator.</p>
<p>Various versions of the macro are provided, each using a different selection filter to choose certain available infix operators:</p>

<pre>   XPK_INFIX_RELATION         // any relational operator
   XPK_INFIX_EQUALITY         // an equality operator like `==` or `eq`
   XPK_INFIX_MATCH_NOSMART    // any sort of &quot;match&quot;-like operator, except smartmatch
   XPK_INFIX_MATCH_SMART      // XPK_INFIX_MATCH_NOSMART plus smartmatch
</pre> <h3>XPK_LITERAL</h3>
<p><i>atomic, can probe, emits nothing.</i></p>

<pre>   XPK_LITERAL(&quot;literal&quot;)
</pre>
<p>A literal string match is expected. No argument value is passed.</p>
<p>This form should generally be avoided if at all possible, because it is very easy to abuse to make syntaxes which confuse humans and code tools alike. Generally it is best reserved just for the first component of a &quot;XPK_OPTIONAL&quot; or &quot;XPK_REPEATED&quot; sequence, to provide a &quot;secondary keyword&quot; that such a repeated item can look out for.</p> <h3>XPK_KEYWORD</h3>
<p><i>atomic, can probe, emits nothing.</i></p>

<pre>   XPK_KEYWORD(&quot;keyword&quot;)
</pre>
<p>A literal string match is expected. No argument value is passed.</p>
<p>This is similar to &quot;XPK_LITERAL&quot; except that it additionally checks that the following character is not an identifier character. This ensures that the expected keyword-like behaviour is preserved. For example, given the input &quot;keyword&quot;, the piece XPK_LITERAL(&quot;key&quot;) would match it, whereas XPK_KEYWORD(&quot;key&quot;) would not because of the subsequent &quot;w&quot; character.</p> <h3>XPK_INTRO_MY</h3>
<p><i>atomic, emits nothing.</i></p>
<p>Calls the core perl intro_my() function immediately. No input is consumed and no output value is generated. This is often useful after &quot;XPK_LEXVAR_MY&quot;.</p> <h3>XPK_WARNING</h3>
<p><i>atomic, emits nothing.</i></p>

<pre>   XPK_WARNING(&quot;message here&quot;)
</pre>
<p>Emits a warning by calling the core perl warn() function on the given string literal. This is equivalent to simply calling warn() from the build function, except that it is emitted immediately at parse time, so line numbering will be more accurate. Also, by placing it as part of an optional or choice sequence, the warning will only be emitted conditionally if that part of the grammar structure is encountered.</p> <h3>XPK_WARNING_...</h3>
<p>Several variants of &quot;XPK_WARNING&quot; exist that are conditional on particular warning categories being enabled. These are ones that are likely to be useful at parse time:</p>

<pre>   XPK_WARNING_AMBIGUOUS
   XPK_WARNING_DEPRECATED
   XPK_WARNING_EXPERIMENTAL
   XPK_WARNING_PRECEDENCE
   XPK_WARNING_SYNTAX
</pre> <h3>XPK_SEQUENCE</h3>
<p><i>structural, might support probe, emits nothing.</i></p>

<pre>   XPK_SEQUENCE(pieces ...)
</pre>
<p>A structural type which contains a number of pieces. This is normally equivalent to simply placing the pieces in sequence inside their own container, but it is useful inside &quot;XPK_CHOICE&quot; or &quot;XPK_TAGGEDCHOICE&quot;.</p>
<p>An &quot;XPK_SEQUENCE&quot; supports probe if its first contained piece does; i.e. is transparent to probing.</p> <h3>XPK_OPTIONAL</h3>
<p><i>structural, emits i.</i></p>

<pre>   XPK_OPTIONAL(pieces ...)
</pre>
<p>A structural type which may expects to find its contained pieces, or is happy not to. This will pass an argument whose <i>i</i> field contains either 1 or 0, depending whether the contents were found. The first piece type within must support probe.</p> <h3>XPK_REPEATED</h3>
<p><i>structural, emits i.</i></p>

<pre>   XPK_REPEATED(pieces ...)
</pre>
<p>A structural type which expects to find zero or more repeats of its contained pieces. This will pass an argument whose <i>i</i> field contains the count of the number of repeats it found. The first piece type within must support probe.</p> <h3>XPK_CHOICE</h3>
<p><i>structural, can probe, emits i.</i></p>

<pre>   XPK_CHOICE(options ...)
</pre>
<p>A structural type which expects to find one of a number of alternative options. An ordered list of types is provided, all of which must support probe. This will pass an argument whose <i>i</i> field gives the index of the first choice that was accepted. The first option takes the value 0.</p>
<p>As each of the options is interpreted as an alternative, not a sequence, you should use &quot;XPK_SEQUENCE&quot; if a sequence of multiple items should be considered as a single alternative.</p>
<p>It is not an error if no choice matches. At that point, the <i>i</i> field will be set to -1.</p>
<p>If you require a failure message in this case, set the final choice to be of type &quot;XPK_FAILURE&quot;. This will cause an error message to be printed instead.</p>

<pre>   XPK_FAILURE(&quot;message string&quot;)
</pre> <h3>XPK_TAGGEDCHOICE</h3>
<p><i>structural, can probe, emits i.</i></p>

<pre>   XPK_TAGGEDCHOICE(choice, tag, ...)
</pre>
<p>A structural type similar to &quot;XPK_CHOICE&quot;, except that each choice type is followed by an element of type &quot;XPK_TAG&quot; which gives an integer. It is that integer value, rather than the positional index of the choice within the list, which is passed in the <i>i</i> field.</p>

<pre>   XPK_TAG(value)
</pre>
<p>As each of the options is interpreted as an alternative, not a sequence, you should use &quot;XPK_SEQUENCE&quot; if a sequence of multiple items should be considered as a single alternative.</p> <h3>XPK_COMMALIST</h3>
<p><i>structural, might support probe, emits i.</i></p>

<pre>   XPK_COMMALIST(pieces ...)
</pre>
<p>A structural type which expects to find one or more repeats of its contained pieces, separated by literal comma (&quot;,&quot;) characters. This is somewhat similar to &quot;XPK_REPEATED&quot;, except that it needs at least one copy, needs commas between its items, but does not require that the first contained piece support probe (the comma itself is sufficient to indicate a repeat).</p>
<p>An &quot;XPK_COMMALIST&quot; supports probe if its first contained piece does; i.e. is transparent to probing.</p> <h3>XPK_PARENS</h3>
<p><i>structural, can probe, emits nothing.</i></p>

<pre>   XPK_PARENS(pieces ...)
</pre>
<p>A structural type which expects to find a sequence of pieces, all contained in parentheses as &quot;( ... )&quot;. This will pass no extra arguments.</p> <h3>XPK_ARGS</h3>
<p><i>structural, emits nothing.</i></p>

<pre>   XPK_ARGS(pieces ...)
</pre>
<p>A structural type similar to &quot;XPK_PARENS&quot;, except that the parentheses themselves are optional; much like Perl's parsing of calls to known functions.</p>
<p>If parentheses are encountered in the input, they will be consumed by this piece and it will behave identically to &quot;XPK_PARENS&quot;. If there is no open parenthesis, this piece will behave like &quot;XPK_SEQUENCE&quot; and consume all the pieces inside it, without expecting a closing parenthesis.</p> <h3>XPK_BRACKETS</h3>
<p><i>structural, can probe, emits nothing.</i></p>

<pre>   XPK_BRACKETS(pieces ...)
</pre>
<p>A structural type which expects to find a sequence of pieces, all contained in square brackets as &quot;[ ... ]&quot;. This will pass no extra arguments.</p> <h3>XPK_BRACES</h3>
<p><i>structural, can probe, emits nothing.</i></p>

<pre>   XPK_BRACES(pieces ...)
</pre>
<p>A structural type which expects to find a sequence of pieces, all contained in braces as &quot;{ ... }&quot;. This will pass no extra arguments.</p>
<p>Note that this is not necessary to use with &quot;XPK_BLOCK&quot; or &quot;XPK_ANONSUB&quot;; those will already consume a set of braces. This is intended for special constrained syntax that should not just accept an arbitrary block.</p> <h3>XPK_CHEVRONS</h3>
<p><i>structural, can probe, emits nothing.</i></p>

<pre>   XPK_CHEVRONS(pieces ...)
</pre>
<p>A structural type which expects to find a sequence of pieces, all contained in angle brackets as &quot;&lt; ... &gt;&quot;. This will pass no extra arguments.</p>
<p>Remember that expressions like &quot;a &gt; b&quot; are valid term expressions, so the contents of this scope shouldn't allow arbitrary expressions or the closing bracket will be ambiguous.</p> <h3>XPK_PARENS_OPT, XPK_BRACKETS_OPT, XPK_BRACES_OPT, XPK_CHEVRONS_OPT</h3>
<p><i>structural, can probe, emits i.</i></p>

<pre>   XPK_PARENS_OPT(pieces ...)
   XPK_BRACKETS_OPT(pieces ...)
   XPK_BRACES_OPT(pieces ...)
   XPK_CHEVERONS_OPT(pieces ...)
</pre>
<p>Each of the four contained structure macros above has an optional variant, whose name is suffixed by &quot;_OPT&quot;. These pass an argument whose <i>i</i> field is either true or false, indicating whether the scope was found, followed by the values from the scope itself.</p>
<p>This is a convenient shortcut to nesting the scope within a &quot;XPK_OPTIONAL&quot; macro.</p> <h3>XPK_..._pieces</h3>
<pre>   XPK_SEQUENCE_pieces(ptr)
   XPK_OPTIONAL_pieces(ptr)
   ...
</pre>
<p>For each of the &quot;XPK_...&quot; macros that takes a variable-length list of pieces, there is a variant whose name ends with &quot;..._pieces&quot;, taking a single pointer argument directly. This must point at a &quot;const XSParseKeywordPieceType []&quot; array whose final element is the zero element.</p>
<p>Normally hand-written C code of a fixed grammar would be unlikely to use these forms, but they may be useful in dynamically-generated cases.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
