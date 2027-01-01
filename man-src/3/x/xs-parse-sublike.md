---
title: "XS::Parse::Sublike(3)"
name: "xs-parse-sublike"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-parse-sublike/"
description: "\"XS::Parse::Sublike\" – XS functions to assist in parsing \"sub\"-like syntax"
---

<p>&quot;XS::Parse::Sublike&quot; – XS functions to assist in parsing &quot;sub&quot;-like syntax</p> <h2>DESCRIPTION</h2>
<p>This module provides some XS functions to assist in writing parsers for &quot;sub&quot;-like syntax, primarily for authors of keyword plugins using the &quot;PL_keyword_plugin&quot; hook mechanism. It is unlikely to be of much use to anyone else; and highly unlikely to be any use when writing perl code using these. Unless you are writing a keyword plugin using XS, this module is not for you.</p>
<p>This module is also currently experimental, and the design is still evolving and subject to change. Later versions may break ABI compatibility, requiring changes or at least a rebuild of any module that depends on it.</p> <h2>XS FUNCTIONS</h2> <h3>boot_xs_parse_sublike</h3>
<pre>  void boot_xs_parse_sublike(double ver)
</pre>
<p>Call this function from your &quot;BOOT&quot; section in order to initialise the module and parsing hooks.</p>
<p><i>ver</i> should either be 0 or a decimal number for the module version requirement; e.g.</p>

<pre>   boot_xs_parse_sublike(0.04);
</pre> <h3>xs_parse_sublike</h3>
<pre>   int xs_parse_sublike(const struct XSParseSublikeHooks *hooks, void *hookdata, OP **op_ptr)
</pre>
<p>This function performs the actual parsing of a &quot;sub&quot;-like keyword. It expects the lexer to be at a position just after the introduction keyword has been consumed, and will proceed to parse an optional name, list of attributes, signature (if enabled by &quot;use feature 'signatures'&quot;), and code body. The return value and &quot;op_ptr&quot; can be used directly from the keyword plugin function. It is intended this function be invoked from it, and the result returned directly.</p>
<p>For a more automated handling of keywords, see &quot;register_xs_parse_sublike&quot;.</p>
<p><i>hooks</i> should be a structure that can provide optional function pointers used to customise the parsing process at various stages. <i>hookdata</i> is an opaque pointer which is passed through to each of the hook stage functions.</p> <h3>register_xs_parse_sublike</h3>
<pre>   void register_xs_parse_sublike(const char *keyword,
     const struct XSParseSublikeHooks *hooks, void *hookdata)
</pre>
<p>This function installs a set of parsing hooks to be associated with the given keyword. Such a keyword will then be handled automatically by a keyword parser installed by &quot;XS::Parse::Sublike&quot; itself.</p>
<p>When the keyword is encountered, the hook's &quot;permit&quot; function is first tested to see if the keyword is permitted at this point. If the function returns true then the keyword is consumed and parsed as per &quot;xs_parse_sublike&quot;.</p>
<p><i>hookdata</i> is an opaque pointer which is passed through to each of the hook stage functions when they are invoked.</p> <h3>xs_parse_sublike_any</h3>
<pre>   int xs_parse_sublike_any(const struct XSParseSublikeHooks *hooks, void *hookdata,
     OP **op_ptr)
</pre>
<p>This function expects to consume an introduction keyword at the lexer position which is either &quot;sub&quot; or the name of another &quot;sub&quot;-like keyword, which has been previously registered using &quot;register_xs_parse_sublike&quot;. It then proceeds to parse the subsequent syntax similar to how it would have parsed if encountered by the module's own keyword parser plugin, except that the second set of hooks given here also take effect.</p>
<p>If a regular &quot;sub&quot; is encountered, then this is parsed using the <i>hooks</i> in a similar way to xs_parse_sublike().</p>
<p>If a different registered &quot;sub&quot;-like keyword is encountered, then parsing is performed using <b>both</b> sets of hooks - the ones given to this function as well as the ones registered with the keyword. This allows their effects to combined. The hooks given by the <i>hooks</i> argument are considered to be on the &quot;outside&quot; from those of the registered keyword &quot;inside&quot;. The outside ones run first for all stages, except &quot;pre_blockend&quot; which runs them inside-out.</p>
<p><i>hookdata</i> is an opaque pointer which is passed through to each of the hook stage functions when they are invoked.</p>
<p>Note that this function is now vaguely discouraged, in favour of using a prefixing keyword instead, by using the &quot;XS_PARSE_SUBLIKE_FLAG_PREFIX&quot; flag.</p> <h3>xps_signature_add_param</h3>
<pre>   void xps_signature_add_param(struct XSParseSublikeContext *ctx,
      struct XPSSignatureParamDetails *details);
</pre>
<p><i>Since version 0.31; experimental.</i></p>
<p>This <b>experimental</b> function may only be called during the &quot;start_signature&quot; or &quot;finish_signature&quot; hook stages. It is used to insert extra signature parameters, either at the beginning (when called by the start hook), or at the end (when called by the finish hook). It takes details of the parameter to add from an addressed structure, which has the following fields.</p>

<pre>   struct XPSSignatureParamDetails {
      U32 ver;
      char sigil;
      PADOFFSET padix;
   };
</pre>
<p>The caller must set the <i>ver</i> field equal to &quot;XSPARSESUBLIKE_ABI_VERSION&quot;.</p>
<p>The <i>sigil</i> field gives the leading sigil of the parameter; &quot;$&quot; for mandatory scalars, &quot;@&quot; or &quot;%&quot; for a final slurpy. The <i>padix</i> field gives the pad offset for a pad variable to store the value into. The caller is (currently) responsible for creating that pad variable.</p>
<p>At the present version, this API cannot create optional, or named parameters. These abilities may be added in a later version which expands on the structure's definition to add new fields to support this.</p> <h3>xps_signature_query_*</h3>
<pre>   IV xps_signature_query_params(struct XSParseSublikeContext *ctx);
   IV xps_signature_query_optparams(struct XSParseSublikeContext *ctx);
   char xps_signature_query_slurpy(struct XSParseSublikeContext *ctx);
</pre>
<p><i>Since version 0.37; experimental.</i></p>
<p>These <b>experimental</b> functions may only be called during the &quot;start_signature&quot; or &quot;finish_signature&quot; hook stages. They are used to query details about the accumulated set of signature parameters. The &quot;_params&quot; query returns the total number of defined parameters - counting all mandatory, optional, and a final slurpy if present. &quot;_optparams&quot; returns a count of only the optional parameters. &quot;_slurpy&quot; returns the sigil character of a final slurpy parameter (&quot;@&quot; or &quot;%&quot;), or zero if no slurpy parameter is present.</p> <h2>PARSE CONTEXT</h2>
<p>The various hook stages all share state about the ongoing parse process using various fields of the &quot;XSParseSublikeContext&quot; structure.</p>

<pre>   struct XSParseSublikeContext {
      SV *name;
      OP *attrs;
      OP *body;
      CV *cv;
      U32 actions;
      HV *moddata;
   }
</pre>
<p>The &quot;actions&quot; field will contain a bitmask of action flags that control the various steps that &quot;XS::Parse::Sublike&quot; might take inbetween invoking hook stages. The initial value of this field is set after the name-parsing stage, depending on whether or not a name is found. Stage hook functions may modify the field to adjust the subsequent behaviour.</p>
<p>At the current ABI version, a module will have to set the &quot;XS_PARSE_SUBLIKE_COMPAT_FLAG_DYNAMIC_ACTIONS&quot; bit of the &quot;flags&quot; field in order to make use of the <i>actions</i> field. A future ABI version may remove this restriction.</p>
<dl> 
<dt>XS_PARSE_SUBLIKE_ACTION_CVf_ANON</dt> 
<dd>If set, the start_subparse() call will be set up for an anonymous function protosub; if not it will be set for a named function. This is set by default if a name was not found.</dd> 
<dt>XS_PARSE_SUBLIKE_ACTION_SET_CVNAME</dt> 
<dd>If set, the newly-constructed CV will have the given name set on it. This is set by default if a name was found. <p>On Perl versions 5.22 and above, this flag can be set even if &quot;XS_PARSE_SUBLIKE_ACTION_INSTALL_SYMBOL&quot; is not. In this case, the CV will not be reachable via the symbol table, even though it knows its own name and pretends that it is. On earlier versions of perl this flag will be ignored in that case.</p> </dd> 
<dt>XS_PARSE_SUBLIKE_ACTION_INSTALL_SYMBOL</dt> 
<dd>If set, the newly-constructed CV will be installed into the symbol table at its given name. Note that it is not possible to enable this flag without also enabling &quot;XS_PARSE_SUBLIKE_ACTION_SET_CVNAME&quot;. This is set by default if a name was found.</dd> 
<dt>XS_PARSE_SUBLIKE_ACTION_INSTALL_LEXICAL</dt> 
<dd>If set, the newly-constructed CV will be installed into the currently compiling lexical pad as its given name. This is only available on Perl version 5.18 or above, and conflicts with the alternative of &quot;XS_PARSE_SUBLIKE_ACTION_INSTALL_SYMBOL&quot;. This is set by default if a name was found <i>and</i> the &quot;my&quot; keyword appeared before the construction.</dd> 
<dt>XS_PARSE_SUBLIKE_ACTION_REFGEN_ANONCODE</dt> 
<dd>If set, the syntax will yield the &quot;OP_REFGEN&quot; / &quot;OP_ANONCODE&quot; optree fragment typical of anonymous code expressions; if not it will be &quot;OP_NULL&quot;. This is set by default if a name was not found.</dd> 
<dt>XS_PARSE_SUBLIKE_ACTION_RET_EXPR</dt> 
<dd>If set, the syntax will parse like an expression; if not it will parse like a statement. This is set by default if a name was not found.</dd>
</dl>
<p>The <i>moddata</i> field will point towards an HV that modules can used to store extra data between stages. As a naming convention a module should prefix its keys with its own module name and a slash character, &quot;Some::Module/field&quot;. The field will point to a newly-created HV for every parse invocation, and will be released when each parse is complete.</p> <h2>PARSE HOOKS</h2>
<p>The &quot;XSParseSublikeHooks&quot; structure provides the following hook stages, which are invoked in the given order.</p>
<p>The structure has a <i>flags</i> field, which controls various optional parts of operation. The following flags are defined.</p>
<dl> 
<dt>XS_PARSE_SUBLIKE_FLAG_BODY_OPTIONAL</dt> 
<dd>If <b>not</b> set, the <i>require_parts</i> field will imply the &quot;XS_PARSE_SUBLIKE_PART_BODY&quot; flag, making the body part required. By setting this flag this will no longer happen. If all hooks agree, then the body will become optional.</dd> 
<dt>XS_PARSE_SUBLIKE_FLAG_PREFIX</dt> 
<dd>If set, the keyword is considered to be a prefix that can be placed in front of &quot;sub&quot; or another sub-like keyword, to add its set of hooks in addition to those of the following keyword. These prefices may be further stacked.</dd> 
<dt>XS_PARSE_SUBLIKE_FLAG_ALLOW_PKGNAME</dt> 
<dd><i>Since version 0.31.</i> <p>If <b>not</b> set, then fully-qualified identifiers that include a package name are not allowed when declaring a named function. If all hooks agree by all setting the flag, then the name may be fully-qualified to add the newly-declared function into a different package.</p> </dd> 
<dt>XS_PARSE_SUBLIKE_FLAG_SIGNATURE_NAMED_PARAMS</dt> 
<dd>If set, use the extended signature parser of this module when parsing a signature and additionally permit the use of named parameter syntax, as documented in Sublike::Extended.</dd> 
<dt>XS_PARSE_SUBLIKE_FLAG_SIGNATURE_PARAM_ATTRIBUTES</dt> 
<dd>If set, use the extended signature parser of this module when parsing a signature and additionally permit the use of attribute declarations on parameter variables, as documented in Sublike::Extended.</dd> 
<dt>XS_PARSE_SUBLIKE_FLAG_SIGNATURE_REFALIAS</dt> 
<dd>If set, use the extended signature parser of this module when parsing a signature and additionally permit the use of refalias parameter syntax, as documented in Sublike::Extended.</dd>
</dl>
<p>In addition there are two &quot;U8&quot; fields named <i>require_parts</i> and <i>skip_parts</i> which control the behaviour of various parts of the syntax which are usually optional. Any parts with bits set in <i>require_parts</i> become non-optional, and an error if they are missing. Any parts with bits set in <i>skip_parts</i> will skip the relevant part of the parsing process.</p>
<p>When multiple sets of hooks are combined by the &quot;xs_parse_sublike_any&quot; function, or as part of parsing prefixing keywords, these bitmasks are accumulated together with inclusive or. Any part required by any set of hooks will still be required; any step skipped by either will be skipped entirely.</p>
<p>If the same bit is set in both fields then the relevant parsing step will not be performed but it will still be an error for that section to be missing. This is likely not useful.</p>
<p>Note that for skipped parts, only the actual parsing steps are skipped. A hook function can still set the relevant fields in the context structure anyway to force a particular value for those parts.</p>
<dl> 
<dt>XS_PARSE_SUBLIKE_PART_NAME</dt> 
<dd>The name of the function.</dd> 
<dt>XS_PARSE_SUBLIKE_PART_ATTRS</dt> 
<dd>The attributes of the function. <p>This part can be skipped, but the bit is ignored when in <i>require_parts</i>. It is always permitted to not provide any additional attributes to a function definition.</p> </dd> 
<dt>XS_PARSE_SUBLIKE_PART_SIGNATURE</dt> 
<dd>The parameter signature of the function. <p>This part can be skipped, but it is always permitted not to provide a signature for a function definition even if the bit it set in <i>require_parts</i>. This is because such syntax only applies when &quot;use feature 'signatures'&quot; is in effect, and only on supporting perl versions.</p> <p>However, setting the bit in <i>require_parts</i> instead has the effect of enabling &quot;use feature 'signatures'&quot; (at least on supporting perl versions), thus permitting the syntax to use a signature even if the signatures feature was not previously enabled.</p> </dd> 
<dt>XS_PARSE_SUBLIKE_PART_BODY</dt> 
<dd>The actual body of the function, expressed as a brace-delimited block. <p>This part cannot be skipped, but it can be made optional by omitting it from the <i>require_parts</i> field. Instead of the block, it is permitted to place a single semicolon (&quot;;&quot;) to act as a statement terminator; thus giving the same syntax as a subroutine forward declaration.</p> <p>In this case, the &quot;body&quot; and &quot;cv&quot; fields of the context structure will remain &quot;NULL&quot;.</p> <p>This flag is currently implied on the <i>require_parts</i> field if the hook does not supply the &quot;XS_PARSE_SUBLIKE_FLAG_BODY_OPTIONAL&quot; flag; meaning that most use-cases will make it a required part.</p> </dd>
</dl> <h3>The &quot;permit&quot; Stage</h3>
<pre>   const char *permit_hintkey
   bool (*permit)(pTHX_ void *hookdata)
</pre>
<p>Called by the installed keyword parser hook which is used to handle keywords registered by &quot;register_xs_parse_sublike&quot;.</p>
<p>As a shortcut for the common case, the &quot;permit_hintkey&quot; may point to a string to look up from the hints hash. If the given key name is not found in the hints hash then the keyword is not permitted. If the key is present then the &quot;permit&quot; function is invoked as normal.</p>
<p>If not rejected by a hint key that was not found in the hints hash, the function part of the stage is called next and should inspect whether the keyword is permitted at this time perhaps by inspecting other lexical clues, and return true only if the keyword is permitted.</p>
<p>Both the string and the function are optional. Either or both may be present. If neither is present then the keyword is always permitted - which is likely not what you wanted to do.</p> <h3>Parse Name</h3>
<p>At this point, the optional name is parsed and filled into the &quot;name&quot; field of the context.</p> <h3>The &quot;pre_subparse&quot; Stage</h3>
<pre>   void (*pre_subparse)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata)
</pre>
<p>Invoked just before start_subparse() is called.</p> <h3>Parse Attrs</h3>
<p>At this point the optional sub attributes are parsed and filled into the &quot;attrs&quot; field of the context, then block_start() is called.</p> <h3>The &quot;filter_attr&quot; Stage</h3>
<pre>   bool (*filter_attr)(pTHX_ struct XSParseSublikeContext *ctx,
      SV *attr, SV *val, void *hookdata);
</pre>
<p>If this optional stage is defined, then each individual attribute is passed through this optional filter function immediately as each is parsed. <i>attr</i> will be a string SV containing the name of the attribute, and <i>val</i> will either be &quot;NULL&quot;, or a string SV containing the contents of the parens after its name (without the parens themselves).</p>
<p>If the filter returns &quot;true&quot;, it indicates that it has in some way handled the attribute and it should not be added to the list given to newATTRSUB(). If the filter returns &quot;false&quot; it will be handled in the usual way; equivalent to the case where the filter function did not exist.</p> <h3>The &quot;post_blockstart&quot; Stage</h3>
<pre>   void (*post_blockstart)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata)
</pre>
<p>Invoked after the block_start() function has been called. This hook stage may wish to perform any alterations of &quot;PL_compcv&quot; or related, inspect or alter the lexical pad, provide hints hash values, or any other tasks before the signature and code body are parsed.</p> <h3>Parse Signature</h3>
<p>If the perl version supports subroutine signatures, and the feature is enabled at this point, then an optional signatured is expected.</p>
<p><i>Since version 0.31</i>: if the open parenthesis of a signature declaration is found, then the &quot;start_signature&quot; stage is invoked. Once the signature has been parsed, the &quot;finish_signature&quot; stage is invoked.</p>

<pre>   void (*start_signature)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata);
   void (*finish_signature)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata);
</pre>
<p>Code in either of these hook stages is permitted to call &quot;xps_signature_add_param&quot;, or any of the &quot;xps_signature_query_*()&quot; functions.</p> <h3>Parse Body</h3>
<p>At this point, the main body of the function is parsed and the optree is stored in the &quot;body&quot; field of the context. If a subroutine signature was found, the body will be prefixed with the signature ops as well.</p> <h3>The &quot;pre_blockend&quot; Stage</h3>
<pre>   void (*pre_blockend)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata)
</pre>
<p>Invoked just before the block_end() function is invoked. The hook stage may wish to inspect or alter the optree stored in the &quot;body&quot; context field.</p> <h3>The &quot;post_newcv&quot; Stage</h3>
<pre>   void (*post_newcv)(pTHX_ struct XSParseSublikeContext *ctx, void *hookdata)
</pre>
<p>Invoked just after newATTRSUB() has been invoked on the optree. The hook stage may wish to inspect or alter the CV stored in the &quot;cv&quot; context field.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
