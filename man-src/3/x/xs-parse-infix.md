---
title: "XS::Parse::Infix(3)"
name: "xs-parse-infix"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-parse-infix/"
description: "\"XS::Parse::Infix\" – XS functions to assist in parsing infix operators"
---

<p>&quot;XS::Parse::Infix&quot; – XS functions to assist in parsing infix operators</p> <h2>DESCRIPTION</h2>
<p>This module provides some XS functions to assist in writing syntax modules that provide new infix operators as perl syntax, primarily for authors of syntax plugins. It is unlikely to be of much use to anyone else; and highly unlikely to be of any use when writing perl code using these. Unless you are writing a syntax plugin using XS, this module is not for you.</p>
<p>This module is also currently experimental, and the design is still evolving and subject to change. Later versions may break ABI compatibility, requiring changes or at least a rebuild of any module that depends on it.</p>
<p>In addition, the places this functionality can be used are relatively small. Support for custom infix operators as added in Perl development release &quot;v5.37.7&quot;, and is therefore present in Perl &quot;v5.38.0&quot;.</p>
<p>In addition, the various &quot;XPK_INFIX_*&quot; token types of XS::Parse::Keyword support querying on this module, so some syntax provided by other modules may be able to make use of these new infix operators.</p> <h3>Lexically-named vs. Globally-named Operators</h3>
<p>At version 0.43, the way this module operates has changed. Since this version, the preferred method of operation for infix operators is that the module that registers them creates them with a fully-qualified name (i.e. including the name of the package that implements them). Other code which wishes to import the operator can then provide a local name for it visible within a scope. This acts as an alias for the fully-qualified registered one. The imported name needs not be the same in various scopes - this allows imported operators to be renamed in specific scopes to avoid name clashes.</p>
<p>Prior versions of this module only supported operators that have one global name that may or may not be enabled in lexical scopes. With this model, while the visiblity of an operator can be controlled per scope, if it is visible it must always have the same name and cannot be renamed to avoid a name clash.</p>
<p>At some future version of this module the older method may be removed, once all of the existing CPAN modules have been updated to the new model.</p> <h2>CONSTANTS</h2> <h3>HAVE_PL_INFIX_PLUGIN</h3>
<pre>   if( XS::Parse::Infix::HAVE_PL_INFIX_PLUGIN ) { ... }
</pre>
<p>This constant is true if built on a perl that supports the &quot;PL_infix_plugin&quot; extension mechanism, meaning that custom infix operators registered with this module will actually be recognised by the perl parser.</p>
<p>No actual production releases of perl yet support this feature, but see above for details of development versions which do.</p> <h2>PERL FUNCTIONS</h2> <h3>apply_infix</h3>
<pre>   $pkg-&gt;apply_infix( $on, $args, @infix );
</pre>
<p><i>Since version 0.43.</i></p>
<p>Intended to be called by the &quot;import&quot; and &quot;unimport&quot; methods of a module that implements infix operators. This sets up the various keys required in the lexical hints hash to create a lexical alias for the requested operator(s).</p>
<p><i>$on</i><i></i> should be a true value for &quot;import&quot; or a false value for &quot;unimport&quot;. <i></i><i>$args</i><i></i> should be an array reference to the arguments array, which will be modified to splice out recognised values, leaving behind anything else unrecognised. <i></i><i>@infix</i><i></i> should be a list of names of operators implemented by the importing package, named by <i></i><i>$pkg</i><i></i>.</p>
<p>After invoking this method, the caller should inspect for any remaining values in the arguments array, either to handle them in some other way, or just complain about them.</p>

<pre>   package Some::Infix::Module;
   sub import
   {
      my $pkg = shift;
      $pkg-&gt;XS::Parse::Infix::apply_infix( 1, \@_, qw( operator names here ) );
      die &quot;Unrecognised symbols: @_&quot; if @_;
   }
</pre>
<p>When this module is &quot;use&quot;d, named operators are aliased from the fully-qualified names.</p>

<pre>   use Some::Infix::Module qw( operator );
   my $z = $x operator $y;
</pre>
<p>At this point, the name &quot;operator&quot; becomes a lexical alias to &quot;Some::Infix::Module::operator&quot;.</p>
<p>Each imported operator name can optionally be followed by import options, given in a hash reference. Currently the only named option recognised is &quot;-as&quot;, which allows the importing scope to provide a different name for the imported operator, perhaps to avoid name clashes, or for neatness.</p>

<pre>   use Some::Infix::Module operator =&gt; { -as =&gt; &quot;myname&quot; };
   my $z = $x myname $y;  # invokes Some::Infix::Module::operator
</pre> <h2>XS FUNCTIONS</h2> <h3>boot_xs_parse_infix</h3>
<pre>  void boot_xs_parse_infix(double ver);
</pre>
<p>Call this function from your &quot;BOOT&quot; section in order to initialise the module and parsing hooks.</p>
<p><i>ver</i> should either be 0 or a decimal number for the module version requirement; e.g.</p>

<pre>   boot_xs_parse_infix(0.14);
</pre> <h3>parse_infix</h3>
<pre>   bool parse_infix(enum XSParseInfixSelection select, struct XSParseInfixInfo **infop);
</pre>
<p><i>Since version 0.27.</i></p>
<p>This function attempts to parse syntax for an infix operator from the current parser position. If it is successful, it fills in the variable pointed to by <i>infop</i> with a pointer to the actual information structure and returns &quot;true&quot;. If no suitable operator is found, returns &quot;false&quot;.</p> <h3>xs_parse_infix_new_op</h3>
<pre>   OP *xs_parse_infix_new_op(const struct XSParseInfixInfo *info, U32 flags,
      OP *lhs, OP *rhs);
</pre>
<p>This function constructs a new optree fragment to represent invoking the infix operator with the given operands. It should be used much the same as core perl's &quot;newBINOP&quot; function.</p>
<p>The &quot;info&quot; structure pointer would be obtained from the &quot;infix&quot; field of the result of invoking the various &quot;XPK_INFIX_*&quot; token types from &quot;XS::Parse::Keyword&quot;, or by calling &quot;parse_infix&quot; directly.</p> <h3>register_xs_parse_infix</h3>
<pre>   void register_xs_parse_infix(const char *opname,
      const struct XSParseInfixHooks *hooks, void *hookdata);
</pre>
<p>This function installs a set of parsing hooks to be associated with the given operator name. This new operator will then be available via XS::Parse::Keyword by the various &quot;XPK_INFIX_*&quot; token types, &quot;parse_infix&quot;, or to core perl's &quot;PL_infix_plugin&quot; if available.</p>
<p>These tokens will all yield an info structure, with the following fields:</p>

<pre>   struct XSParseInfixInfo {
      const char *opname;
      OPCODE opcode;  /* for built-in operators, or OP_CUSTOM for 
                         custom-registered ones */
      struct XSParseInfixHooks *hooks;
      void                     *hookdata;
      enum XSParseInfixClassification cls;  /* since version 0.28 */
   };
</pre>
<p>If the operator name contains any non-ASCII characters they are presumed to be in UTF-8 encoding. This will matter for deparse purposes.</p>
<p>If <i>opname</i> contains a double-colon (&quot;::&quot;) sequence, it is presumed to be a fully-qualified operator name in the new interface style. If not, it is presumed to be an older globally-named one.</p> <h2>PARSE HOOKS</h2>
<p>The &quot;XSParseInfixHooks&quot; structure provides the following fields which are used at various stages of parsing.</p>

<pre>   struct XSParseInfixHooks {
      U16 flags;
      U8 lhs_flags;
      U8 rhs_flags;
      enum XSParseInfixClassification cls;
      const char *wrapper_func_name;
      const char *permit_hintkey;
      bool (*permit)(pTHX_ void *hookdata);
      OP *(*new_op)(pTHX_ U32 flags, OP *lhs, OP *rhs, SV **parsedata, void *hookdata);
      OP *(*ppaddr)(pTHX);
      /* optional */
      void (*parse)(pTHX_ U32 flags, SV **parsedata, void *hookdata);
   };
</pre> <h3>Flags</h3>
<p>The &quot;flags&quot; field gives details on how to handle the operator overall. It should be a bitmask of the following constants, or left as zero:</p>
<dl> 
<dt>XPI_FLAG_LISTASSOC</dt> 
<dd><i>Since version 0.40.</i> <p>If set, the operator supports n-way list-associative syntax; written in the form</p>  <pre>   OPERAND op OPERAND op OPERAND op ...
    </pre> <p>In this case, the custom operator will be a LISTOP rather than a BINOP, and every operand of the entire chain will be stored as a child op of it. The op function will need to know how many operands it is working on. There are two ways this may be indicated, depending on whether it was known at compile-time.</p> <p>If the number operands is known at compile-time, the &quot;OPf_STACKED&quot; flag is not set, and the &quot;op_private&quot; field indicates the number of operand expressions that were present.</p> <p>If the number is not known (for example, the operator is being used as the body of a generated wrapper function), the &quot;OPf_STACKED&quot; flag is set. The number of arguments will be passed as the UV of an extra SV which is pushed last to the stack. The op function should pop this first to find out.</p> <p>It is typical to begin a list-associative op function with code such as:</p>  <pre>   int n = (PL_op-&gt;op_flags &amp; OPf_STACKED) ? POPu : PL_op-&gt;op_private;
    </pre> <p>If the operator is list-associative, then &quot;lhs_flags&quot; and &quot;rhs_flags&quot; must be equal.</p> </dd>
</dl>
<p>The &quot;lhs_flags&quot; and &quot;rhs_flags&quot; fields give details on how to handle the left- and right-hand side operands, respectively.</p>
<p>It should be set to one of the following constants, or left as zero:</p>
<dl> 
<dt>XPI_OPERAND_TERM_LIST</dt> 
<dd>The operand will be foced into list context, preserving the &quot;OP_PUSHMARK&quot; at the beginning. This means that the ppfunc for this infix operator will have to &quot;POPMARK&quot; to find that.</dd> 
<dt>XPI_OPERAND_LIST</dt> 
<dd>The same as above.</dd>
</dl>
<p>Older versions used to provide constants named &quot;XPI_OPERAND_ARITH&quot; and &quot;XPI_OPERAND_TERM&quot; but they related to an older version of the core perl branch. These names are now aliases for zero, and can be removed from new code.</p>
<p>In addition the following extra bitflags are defined:</p>
<dl> 
<dt>XPI_OPERAND_ONLY_LOOK</dt> 
<dd>If set, the operator function promises that it will not mutate any of its passed values, nor allow leaking of direct alias pointers to them via return value or other locations. <p>This flag is optional; omitting it when applicable will not change any observed behaviour. Setting it may enable certain optimisations to be performed.</p> <p>Currently, this flag simply enables an optimisation in the call-checker for infix operator wrapper functions that take list-shaped operands. This optimisation discards an &quot;OP_ANONLIST&quot; operation which would create a temporary anonymous array reference for its operand values, allowing a slight saving of memory use and CPU time. This optimisation is only safe to perform if the operator does not mutate or retain aliases of any of the arguments, as otherwise the caller might see unexpected modifications or value references to the values passed.</p> </dd>
</dl> <h3>The Selection Stage</h3>
<p>The &quot;cls&quot; field gives a &quot;classification&quot; of the operator, suggesting what sort of operation it provides. This is used as a filter by the various &quot;XS::Parse::Keyword&quot; selection macros.</p>
<p>The classification should be one of the &quot;XPI_CLS_*&quot; constants found and described further in the main <i>XSParseInfix.h</i> file.</p> <h3>The &quot;permit&quot; Stage</h3>
<p>As a shortcut for the common case, the &quot;permit_hintkey&quot; may point to a string to look up from the hints hash. If the given key name is not found in the hints hash then the keyword is not permitted. If the key is present then the &quot;permit&quot; function is invoked as normal.</p>
<p>If not rejected by a hint key that was not found in the hints hash, the function part of the stage is called next and should inspect whether the keyword is permitted at this time perhaps by inspecting other lexical clues, and return true only if the keyword is permitted.</p>
<p>Both the string and the function are optional. Either or both may be present. If neither is present then the keyword is always permitted - which is likely not what you wanted to do.</p> <h3>The &quot;parse&quot; Stage</h3>
<p>If the optional &quot;parse&quot; hook function is present, it is called immediately after the parser has recognised the presence of the named operator itself but before it attempts to consume the right-hand side term. This hook function can attempt further parsing, in order to implement more complex syntax such as hyper-operators.</p>
<p>When invoked, it is passed a pointer to an &quot;SV *&quot;-typed storage variable. It is free to use this variable it desires to store a result, which will then later be made available to the &quot;new_op&quot; function.</p> <h3>The Op Generation Stage</h3>
<p>If the infix operator is going to be used, then one of the &quot;new_op&quot; or the &quot;ppaddr&quot; fields explain how to create a new optree fragment.</p>
<p>If &quot;new_op&quot; is defined then it will be used, and is expected to return an optree fragment that consumes the LHS and RHS arguments to implement the semantics of the operator. If the optional &quot;parse&quot; stage had been present earlier, the &quot;SV **&quot; pointer passed here will point to the same storage that &quot;parse&quot; had previously had access to, so it can retrieve the results.</p>
<p>If &quot;new_op&quot; is not present, then the &quot;ppaddr&quot; will be used instead to construct a new BINOP or LISTOP of the &quot;OP_CUSTOM&quot; type. If an earlier &quot;parse&quot; stage had stored additional results into the &quot;SV *&quot; variable these will be lost here.</p> <h3>The Wrapper Function</h3>
<p>Additionally, if the &quot;wrapper_func_name&quot; field is set to a string, this gives the (fully-qualified) name for a function to be generated as part of registering the operator. This newly-generated function will act as a wrapper for the operator.</p>
<p>For operators whose RHS is a scalar, the wrapper function is assumed to take two simple scalar arguments. The result of invoking the function on those arguments will be determined by using the operator code.</p>

<pre>   $result = $lhs OP $rhs;
   $result = WRAPPERFUNC( $lhs, $rhs );
</pre>
<p>For operators whose RHS is a list, the wrapper function takes at least one argument, possibly more. The first argument is the scalar on the LHS, and the remaining arguments, however many there are, form the RHS:</p>

<pre>   $result = $lhs OP @rhs;
   $result = WRAPPERFUNC( $lhs, @rhs );
</pre>
<p>For operators whose LHS and RHS is a list, the wrapper function takes two arguments which must be array references containing the lists.</p>

<pre>   $result = @lhs OP @rhs;
   $result = WRAPPERFUNC( \@lhs, \@rhs );
</pre>
<p>This creates a convenience for accessing the operator from perls that do not support &quot;PL_infix_plugin&quot;.</p>
<p>In the case of scalar infix operators, the wrapper function also includes a call-checker which attempts to inline the operator directly into the callsite. Thus, in simple cases where the function is called directly on exactly two scalar arguments (such as in the following), no &quot;ENTERSUB&quot; overhead will be incurred and the generated optree will be identical to that which would have been generated by using infix operator syntax directly:</p>

<pre>   WRAPPERFUNC( $lhs, $rhs );
   WRAPPERFUNC( $lhs, CONSTANT );
   WRAPPERFUNC( $args[0], $args[1] );
   WRAPPERFUNC( $lhs, scalar otherfunc() );
</pre>
<p>The checker is very pessimistic and will only rewrite callsites where it determines this can be done safely. It will not rewrite any of the following forms:</p>

<pre>   WRAPPERFUNC( $onearg );            # not enough args
   WRAPPERFUNC( $x, $y, $z );         # too many args
   WRAPPERFUNC( @args[0,1] );         # not a scalar
   WRAPPERFUNC( $lhs, otherfunc() );  # not a scalar
</pre>
<p>The wrapper function for infix operators which take lists on both sides also has a call-checker which will attempt to inline the operator in similar circumstances. In addition to the optimisations described above for scalar operators, this checker will also inline an array-reference operator and omit the resulting dereference behaviour. Thus, the two following lines emit the same optree, without an &quot;OP_SREFGEN&quot; or &quot;OP_RV2AV&quot;:</p>

<pre>   @lhs OP @rhs;
   WRAPPERFUNC( \@lhs, \@rhs );
</pre>
<p><b>Note</b> that technically, this optimisation isn't strictly transparent in the odd cornercase that one of the referenced arrays is also the backing store for a blessed object reference, and that object class has a &quot;@{}&quot; overload.</p>

<pre>   my @arr;
   package SomeClass {
      use overload '@{}' =&gt; sub { return [&quot;values&quot;, &quot;go&quot;, &quot;here&quot;]; };
   }
   bless \@arr, &quot;SomeClass&quot;;
   # this will not actually invoke the overload operator
   WRAPPERFUNC( \@arr, [4, 5, 6] );
</pre>
<p>As this cornercase relates to taking duplicate references to the same blessed object's backing store variable, it should not matter to any real code; regular objects that are passed by reference into the wrapper function will run their overload methods as normal.</p>
<p>The callchecker for list operands can optionally also discard an op of the &quot;OP_ANONLIST&quot; type, which is used by anonymous array-ref construction:</p>

<pre>   ($u, $v, $w) OP ($x, $y, $z);
   WRAPPERFUNC( [$u, $v, $w], [$x, $y, $z] );
</pre>
<p>This optimisation is only performed if the operator declared it safe to do so, via the &quot;XPI_OPERAND_ONLY_LOOK&quot; flag.</p>
<p>If a function of the given name already exists at registration time it will be left undisturbed and no new wrapper will be created. This permits the same infix operator to have multiple spellings of its name; for example to allow both a real Unicode and a fallback ASCII transliteration of the same operator. The first registration will create the wrapper function; the subsequent one will skip it because it would otherwise be identical.</p>
<p>Note that when generating an optree for a wrapper function call, the &quot;new_op&quot; hook function will be invoked with a &quot;NULL&quot; pointer for the &quot;SV *&quot;-typed parse data storage, as there won't be an opporunity for the &quot;parse&quot; hook to run in this case.</p> <h2>DEPARSE</h2>
<p>This module operates with B::Deparse in order to automatically provide deparse support for infix operators. Every infix operator that is implemented as a custom op (and thus has the &quot;ppaddr&quot; hook field set) will have deparse logic added. This will allow it to deparse to either the named wrapper function, or to the infix operator syntax if on a &quot;PL_infix_plugin&quot;-enabled perl and the appropriate lexical hint is enabled at the callsite.</p>
<p>In order for this to work, it is important that your custom operator is <i>not</i> registered as a custom op using the Perl_register_custom_op() function. This registration will be performed by &quot;XS::Parse::Infix&quot; itself at the time the infix operator is registered.</p> <h2>TODO</h2>
<ul> <li>Have the entersub checker for list/list operators unwrap arrayref or anon-array argument forms (&quot;WRAPPERFUNC( \@lhs, \@rhs )&quot; or &quot;WRAPPERFUNC( [LHS], [RHS] )&quot;).</li> <li>Further thoughts about how infix operators with &quot;parse&quot; hooks will work with automatic deparse, and also how to integrate them with XS::Parse::Keyword's grammar piece.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
