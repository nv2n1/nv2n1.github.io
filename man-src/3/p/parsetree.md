---
title: "Parsetree(3)"
name: "parsetree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parsetree/"
description: "Parsetree – Abstract syntax tree produced by parsing"
---

<p>Parsetree – Abstract syntax tree produced by parsing</p> <h2>Module</h2>
<p>Module Parsetree</p> <h2>Documentation</h2>
<p>Module <b>Parsetree</b> <br/> : <b>sig end</b></p>

<p>Abstract syntax tree produced by parsing</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type constant</i> = { <br/> pconst_desc : <b>constant_desc</b> ; <br/> pconst_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type constant_desc</i> = <br/> | Pconst_integer <b>of</b> <b>string * char option</b> <i> </i> <br/> (* Integer constants such as <b>3</b> <b>3l</b> <b>3L</b> <b>3n</b> .</p>
<p>Suffixes <b>[g-z][G-Z]</b> are accepted by the parser. Suffixes except <b>'l'</b> , <b>'L'</b> and <b>'n'</b> are rejected by the typechecker <br/> *) <br/> | Pconst_char <b>of</b> <b>char</b> <i> </i> <br/> (* Character such as <b>'c'</b> . <br/> *) <br/> | Pconst_string <b>of</b> <b>string * Location.t * string option</b> <i> </i> <br/> (* Constant string such as <b>&quot;constant&quot;</b> or <b>{delim|other constant|delim}</b> .</p>
<p>The location span the content of the string, without the delimiters. <br/> *) <br/> | Pconst_float <b>of</b> <b>string * char option</b> <i> </i> <br/> (* Float constant such as <b>3.4</b> , <b>2e5</b> or <b>1.4e-4</b> .</p>
<p>Suffixes <b>g-z</b> <b>G-Z</b> are accepted by the parser. Suffixes are rejected by the typechecker. <br/> *)</p>

<p><i>type location_stack</i> = <b>Location.t list</b></p>

 <h3>Extension points</h3>
<p><i>type attribute</i> = { <br/> attr_name : <b>string Asttypes.loc</b> ; <br/> attr_payload : <b>payload</b> ; <br/> attr_loc : <b>Location.t</b> ; <br/> }</p>

<p>Attributes such as <b>[@id ARG]</b> and <b>[@@id ARG]</b> .</p>
<p>Metadata containers passed around within the AST. The compiler ignores unknown attributes.</p>

<p><i>type extension</i> = <b>string Asttypes.loc * payload</b></p>

<p>Extension points such as <b>[%id ARG] and [%%id ARG]</b> .</p>
<p>Sub-language placeholder -- rejected by the typechecker.</p>

<p><i>type attributes</i> = <b>attribute list</b></p>

<p><i>type payload</i> = <br/> | PStr <b>of</b> <b>structure</b> <br/> | PSig <b>of</b> <b>signature</b> <i> </i> <br/> (* <b>: SIG</b> in an attribute or an extension point <br/> *) <br/> | PTyp <b>of</b> <b>core_type</b> <i> </i> <br/> (* <b>: T</b> in an attribute or an extension point <br/> *) <br/> | PPat <b>of</b> <b>pattern * expression option</b> <i> </i> <br/> (* <b>? P</b> or <b>? P when E</b> , in an attribute or an extension point <br/> *)</p>

 <h3>Core language</h3> <h3>Type expressions</h3>
<p><i>type core_type</i> = { <br/> ptyp_desc : <b>core_type_desc</b> ; <br/> ptyp_loc : <b>Location.t</b> ; <br/> ptyp_loc_stack : <b>location_stack</b> ; <br/> ptyp_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type core_type_desc</i> = <br/> | Ptyp_any (* <b>_</b></p>
<p> <br/> *) <br/> | Ptyp_var <b>of</b> <b>string</b> <i> </i> <br/> (* A type variable such as <b>'a</b></p>
<p> <br/> *) <br/> | Ptyp_arrow <b>of</b> <b>Asttypes.arg_label * core_type * core_type</b> <i> </i> <br/> (* <b>Ptyp_arrow(lbl, T1, T2)</b> represents:</p>
<p>- <b>T1 -&gt; T2</b> when <b>lbl</b> is <b>Asttypes.arg_label.Nolabel</b> ,</p>
<p>- <b>~l:T1 -&gt; T2</b> when <b>lbl</b> is <b>Asttypes.arg_label.Labelled</b> ,</p>
<p>- <b>?l:T1 -&gt; T2</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> .</p>
<p> <br/> *) <br/> | Ptyp_tuple <b>of</b> <b>(string option * core_type) list</b> <i> </i> <br/> (* <b>Ptyp_tuple(tl)</b> represents a product type:</p>
<p>- <b>T1 * ... * Tn</b> when <b>tl</b> is <b>(None, T1); ...; (None, Tn)</b></p>

<p>- <b>L1:T1 * ... * Ln:Tn</b> when <b>tl</b> is <b>(Some L1, T1); ...; (Some Ln, Tn)</b></p>

<p>-A mix, e.g., <b>L1:T1 * T2</b> when <b>tl</b> is <b>(Some L1, T1); (None, T2)</b></p>
<p>Invariant: <b>n &gt;= 2</b> . <br/> *) <br/> | Ptyp_constr <b>of</b> <b>Longident.t Asttypes.loc * core_type list</b> <i> </i> <br/> (* <b>Ptyp_constr(lident, l)</b> represents:</p>
<p>- <b>tconstr</b> when <b>l=[]</b> ,</p>
<p>- <b>T tconstr</b> when <b>l=[T]</b> ,</p>
<p>- <b>(T1, ..., Tn) tconstr</b> when <b>l=[T1 ; ... ; Tn]</b> .</p>
<p> <br/> *) <br/> | Ptyp_object <b>of</b> <b>object_field list * Asttypes.closed_flag</b> <i> </i> <br/> (* <b>Ptyp_object([ l1:T1; ...; ln:Tn ], flag)</b> represents:</p>
<p>- <b>&lt; l1:T1; ...; ln:Tn &gt;</b> when <b>flag</b> is <b>Asttypes.closed_flag.Closed</b> ,</p>
<p>- <b>&lt; l1:T1; ...; ln:Tn; .. &gt;</b> when <b>flag</b> is <b>Asttypes.closed_flag.Open</b> .</p>
<p> <br/> *) <br/> | Ptyp_class <b>of</b> <b>Longident.t Asttypes.loc * core_type list</b> <i> </i> <br/> (* <b>Ptyp_class(tconstr, l)</b> represents:</p>
<p>- <b>#tconstr</b> when <b>l=[]</b> ,</p>
<p>- <b>T #tconstr</b> when <b>l=[T]</b> ,</p>
<p>- <b>(T1, ..., Tn) #tconstr</b> when <b>l=[T1 ; ... ; Tn]</b> .</p>
<p> <br/> *) <br/> | Ptyp_alias <b>of</b> <b>core_type * string Asttypes.loc</b> <i> </i> <br/> (* <b>T as 'a</b> . <br/> *) <br/> | Ptyp_variant <b>of</b> <b>row_field list * Asttypes.closed_flag * Asttypes.label list option</b> <i> </i> <br/> (* <b>Ptyp_variant([`A;`B], flag, labels)</b> represents:</p>
<p>- <b>[ `A|`B ]</b> when <b>flag</b> is <b>Asttypes.closed_flag.Closed</b> , and <b>labels</b> is <b>None</b> ,</p>
<p>- <b>[&gt; `A|`B ]</b> when <b>flag</b> is <b>Asttypes.closed_flag.Open</b> , and <b>labels</b> is <b>None</b> ,</p>
<p>- <b>[&lt; `A|`B ]</b> when <b>flag</b> is <b>Asttypes.closed_flag.Closed</b> , and <b>labels</b> is <b>Some []</b> ,</p>
<p>- <b>[&lt; `A|`B &gt; `X `Y ]</b> when <b>flag</b> is <b>Asttypes.closed_flag.Closed</b> , and <b>labels</b> is <b>Some [&quot;X&quot;;&quot;Y&quot;]</b> .</p>
<p> <br/> *) <br/> | Ptyp_poly <b>of</b> <b>string Asttypes.loc list * core_type</b> <i> </i> <br/> (* <b>'a1 ... 'an. T</b></p>
<p>Can only appear in the following context:</p>

<p>-As the <b>Parsetree.core_type</b> of a <b>Parsetree.pattern_desc.Ppat_constraint</b> node corresponding to a constraint on a let-binding:</p>
<pre><b>let x : 'a1 ... 'an. T = e ...</b>
</pre>

<p>-Under <b>Parsetree.class_field_kind.Cfk_virtual</b> for methods (not values).</p>

<p>-As the <b>Parsetree.core_type</b> of a <b>Parsetree.class_type_field_desc.Pctf_method</b> node.</p>

<p>-As the <b>Parsetree.core_type</b> of a <b>Parsetree.expression_desc.Pexp_poly</b> node.</p>

<p>-As the <b>Parsetree.label_declaration.pld_type</b> field of a <b>Parsetree.label_declaration</b> .</p>

<p>-As a <b>Parsetree.core_type</b> of a <b>Parsetree.core_type_desc.Ptyp_object</b> node.</p>

<p>-As the <b>Parsetree.value_description.pval_type</b> field of a <b>Parsetree.value_description</b> .</p>
<p> <br/> *) <br/> | Ptyp_package <b>of</b> <b>package_type</b> <i> </i> <br/> (* <b>(module S)</b> . <br/> *) <br/> | Ptyp_open <b>of</b> <b>Longident.t Asttypes.loc * core_type</b> <i> </i> <br/> (* <b>M.(T)</b></p>
<p> <br/> *) <br/> | Ptyp_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%id]</b> . <br/> *)</p>

<p><i>type package_type</i> = { <br/> ppt_path : <b>Longident.t Asttypes.loc</b> ; <br/> ppt_cstrs : <b>(Longident.t Asttypes.loc * core_type) list</b> ; <br/> ppt_loc : <b>Location.t</b> ; <br/> ppt_attrs : <b>attributes</b> ; <br/> }</p>

<p>As <b>Parsetree.package_type</b> typed values:</p>
<p>- <b>{ppt_path: S; ppt_cstrs: []}</b> represents <b>(module S)</b> ,</p>
<p>- <b>{ppt_path: S; ppt_cstrs: [(t1, T1) ; ... ; (tn, Tn)]}</b> represents <b>(module S with type t1 = T1 and ... and tn = Tn)</b> .</p>

<p><i>type row_field</i> = { <br/> prf_desc : <b>row_field_desc</b> ; <br/> prf_loc : <b>Location.t</b> ; <br/> prf_attributes : <b>attributes</b> ; <br/> }</p>

<p><i>type row_field_desc</i> = <br/> | Rtag <b>of</b> <b>Asttypes.label Asttypes.loc * bool * core_type list</b> <i> </i> <br/> (* <b>Rtag(`A, b, l)</b> represents:</p>
<p>- <b>`A</b> when <b>b</b> is <b>true</b> and <b>l</b> is <b>[]</b> ,</p>
<p>- <b>`A of T</b> when <b>b</b> is <b>false</b> and <b>l</b> is <b>[T]</b> ,</p>
<p>- <b>`A of T1 &amp; .. &amp; Tn</b> when <b>b</b> is <b>false</b> and <b>l</b> is <b>[T1;...Tn]</b> ,</p>
<p>- <b>`A of &amp; T1 &amp; .. &amp; Tn</b> when <b>b</b> is <b>true</b> and <b>l</b> is <b>[T1;...Tn]</b> .</p>

<p>-The <b>bool</b> field is true if the tag contains a constant (empty) constructor.</p>
<p>- <b>&amp;</b> occurs when several types are used for the same constructor (see 4.2 in the manual)</p>
<p> <br/> *) <br/> | Rinherit <b>of</b> <b>core_type</b> <i> </i> <br/> (* <b>[ | t ]</b></p>
<p> <br/> *)</p>

<p><i>type object_field</i> = { <br/> pof_desc : <b>object_field_desc</b> ; <br/> pof_loc : <b>Location.t</b> ; <br/> pof_attributes : <b>attributes</b> ; <br/> }</p>

<p><i>type object_field_desc</i> = <br/> | Otag <b>of</b> <b>Asttypes.label Asttypes.loc * core_type</b> <br/> | Oinherit <b>of</b> <b>core_type</b></p>

 <h3>Patterns</h3>
<p><i>type pattern</i> = { <br/> ppat_desc : <b>pattern_desc</b> ; <br/> ppat_loc : <b>Location.t</b> ; <br/> ppat_loc_stack : <b>location_stack</b> ; <br/> ppat_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type pattern_desc</i> = <br/> | Ppat_any (* The pattern <b>_</b> . <br/> *) <br/> | Ppat_var <b>of</b> <b>string Asttypes.loc</b> <i> </i> <br/> (* A variable pattern such as <b>x</b></p>
<p> <br/> *) <br/> | Ppat_alias <b>of</b> <b>pattern * string Asttypes.loc</b> <i> </i> <br/> (* An alias pattern such as <b>P as 'a</b></p>
<p> <br/> *) <br/> | Ppat_constant <b>of</b> <b>constant</b> <i> </i> <br/> (* Patterns such as <b>1</b> , <b>'a'</b> , <b>&quot;true&quot;</b> , <b>1.0</b> , <b>1l</b> , <b>1L</b> , <b>1n</b></p>
<p> <br/> *) <br/> | Ppat_interval <b>of</b> <b>constant * constant</b> <i> </i> <br/> (* Patterns such as <b>'a'..'z'</b> .</p>
<p>Other forms of interval are recognized by the parser but rejected by the type-checker. <br/> *) <br/> | Ppat_tuple <b>of</b> <b>(string option * pattern) list * Asttypes.closed_flag</b> <i> </i> <br/> (* <b>Ppat_tuple(pl, Closed)</b> represents</p>
<p>- <b>(P1, ..., Pn)</b> when <b>pl</b> is <b>(None, P1); ...; (None, Pn)</b></p>

<p>- <b>(~L1:P1, ..., ~Ln:Pn)</b> when <b>pl</b> is <b>(Some L1, P1); ...; (Some Ln, Pn)</b></p>

<p>-A mix, e.g. <b>(~L1:P1, P2)</b> when <b>pl</b> is <b>(Some L1, P1); (None, P2)</b></p>

<p><b>Ppat_tuple(pl, Open)</b> is similar, but indicates the pattern additionally ends in a <b>..</b> .</p>
<p>Invariant:</p>
<p>-If Closed, <b>n &gt;= 2</b> .</p>
<p>-If Open, <b>n &gt;= 1</b> .</p>
<p> <br/> *) <br/> | Ppat_construct <b>of</b> <b>Longident.t Asttypes.loc</b> <b>* (string Asttypes.loc list * pattern) option</b> <i> </i> <br/> (* <b>Ppat_construct(C, args)</b> represents:</p>
<p>- <b>C</b> when <b>args</b> is <b>None</b> ,</p>
<p>- <b>C P</b> when <b>args</b> is <b>Some ([], P)</b></p>

<p>- <b>C (P1, ..., Pn)</b> when <b>args</b> is <b>Some ([], Ppat_tuple [P1; ...; Pn])</b></p>

<p>- <b>C (type a b) P</b> when <b>args</b> is <b>Some ([a; b], P)</b></p>

<p> <br/> *) <br/> | Ppat_variant <b>of</b> <b>Asttypes.label * pattern option</b> <i> </i> <br/> (* <b>Ppat_variant(`A, pat)</b> represents:</p>
<p>- <b>`A</b> when <b>pat</b> is <b>None</b> ,</p>
<p>- <b>`A P</b> when <b>pat</b> is <b>Some P</b></p>

<p> <br/> *) <br/> | Ppat_record <b>of</b> <b>(Longident.t Asttypes.loc * pattern) list * Asttypes.closed_flag</b> <i> </i> <br/> (* <b>Ppat_record([(l1, P1) ; ... ; (ln, Pn)], flag)</b> represents:</p>
<p>- <b>{ l1=P1; ...; ln=Pn }</b> when <b>flag</b> is <b>Asttypes.closed_flag.Closed</b></p>

<p>- <b>{ l1=P1; ...; ln=Pn; _}</b> when <b>flag</b> is <b>Asttypes.closed_flag.Open</b></p>
<p>Invariant: <b>n &gt; 0</b></p>
<p> <br/> *) <br/> | Ppat_array <b>of</b> <b>pattern list</b> <i> </i> <br/> (* Pattern <b>[| P1; ...; Pn |]</b></p>
<p> <br/> *) <br/> | Ppat_or <b>of</b> <b>pattern * pattern</b> <i> </i> <br/> (* Pattern <b>P1 | P2</b></p>
<p> <br/> *) <br/> | Ppat_constraint <b>of</b> <b>pattern * core_type</b> <i> </i> <br/> (* Pattern <b>(P : T)</b></p>
<p> <br/> *) <br/> | Ppat_type <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* Pattern <b>#tconst</b></p>
<p> <br/> *) <br/> | Ppat_lazy <b>of</b> <b>pattern</b> <i> </i> <br/> (* Pattern <b>lazy P</b></p>
<p> <br/> *) <br/> | Ppat_unpack <b>of</b> <b>string option Asttypes.loc</b> <i> </i> <br/> (* <b>Ppat_unpack(s)</b> represents:</p>
<p>- <b>(module P)</b> when <b>s</b> is <b>Some &quot;P&quot;</b></p>

<p>- <b>(module _)</b> when <b>s</b> is <b>None</b></p>
<p>Note: <b>(module P : S)</b> is represented as <b>Ppat_constraint(Ppat_unpack(Some &quot;P&quot;), Ptyp_package S)</b></p>
<p> <br/> *) <br/> | Ppat_exception <b>of</b> <b>pattern</b> <i> </i> <br/> (* Pattern <b>exception P</b></p>
<p> <br/> *) <br/> | Ppat_effect <b>of</b> <b>pattern * pattern</b> <br/> | Ppat_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* Pattern <b>[%id]</b></p>
<p> <br/> *) <br/> | Ppat_open <b>of</b> <b>Longident.t Asttypes.loc * pattern</b> <i> </i> <br/> (* Pattern <b>M.(P)</b></p>
<p> <br/> *)</p>

 <h3>Value expressions</h3>
<p><i>type expression</i> = { <br/> pexp_desc : <b>expression_desc</b> ; <br/> pexp_loc : <b>Location.t</b> ; <br/> pexp_loc_stack : <b>location_stack</b> ; <br/> pexp_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type expression_desc</i> = <br/> | Pexp_ident <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* Identifiers such as <b>x</b> and <b>M.x</b></p>
<p> <br/> *) <br/> | Pexp_constant <b>of</b> <b>constant</b> <i> </i> <br/> (* Expressions constant such as <b>1</b> , <b>'a'</b> , <b>&quot;true&quot;</b> , <b>1.0</b> , <b>1l</b> , <b>1L</b> , <b>1n</b></p>
<p> <br/> *) <br/> | Pexp_let <b>of</b> <b>Asttypes.rec_flag * value_binding list * expression</b> <i> </i> <br/> (* <b>Pexp_let(flag, [(P1,E1) ; ... ; (Pn,En)], E)</b> represents:</p>
<p>- <b>let P1 = E1 and ... and Pn = EN in E</b> when <b>flag</b> is <b>Asttypes.rec_flag.Nonrecursive</b> ,</p>
<p>- <b>let rec P1 = E1 and ... and Pn = EN in E</b> when <b>flag</b> is <b>Asttypes.rec_flag.Recursive</b> .</p>
<p> <br/> *) <br/> | Pexp_function <b>of</b> <b>function_param list * type_constraint option</b> <b>* function_body</b> <i> </i> <br/> (* <b>Pexp_function ([P1; ...; Pn], C, body)</b> represents any construct involving <b>fun</b> or <b>function</b> , including:</p>
<p>- <b>fun P1 ... Pn -&gt; E</b> when <b>body = Pfunction_body E</b></p>

<p>- <b>fun P1 ... Pn -&gt; function p1 -&gt; e1 | ... | pm -&gt; em</b> when <b>body = Pfunction_cases [ p1 -&gt; e1; ...; pm -&gt; em ]</b></p>

<p><b>C</b> represents a type constraint or coercion placed immediately before the arrow, e.g. <b>fun P1 ... Pn : ty -&gt; ...</b> when <b>C = Some (Pconstraint ty)</b> .</p>
<p>A function must have parameters: in <b>Pexp_function (params, _, body)</b> , if <b>params</b> does not contain a <b>Pparam_val _</b> , <b>body</b> must be <b>Pfunction_cases _</b> . <br/> *) <br/> | Pexp_apply <b>of</b> <b>expression * (Asttypes.arg_label * expression) list</b> <i> </i> <br/> (* <b>Pexp_apply(E0, [(l1, E1) ; ... ; (ln, En)])</b> represents <b>E0 ~l1:E1 ... ~ln:En</b></p>

<p><b>li</b> can be <b>Asttypes.arg_label.Nolabel</b> (non labeled argument), <b>Asttypes.arg_label.Labelled</b> (labelled arguments) or <b>Asttypes.arg_label.Optional</b> (optional argument).</p>
<p>Invariant: <b>n &gt; 0</b></p>
<p> <br/> *) <br/> | Pexp_match <b>of</b> <b>expression * case list</b> <i> </i> <br/> (* <b>match E0 with P1 -&gt; E1 | ... | Pn -&gt; En</b></p>
<p> <br/> *) <br/> | Pexp_try <b>of</b> <b>expression * case list</b> <i> </i> <br/> (* <b>try E0 with P1 -&gt; E1 | ... | Pn -&gt; En</b></p>
<p> <br/> *) <br/> | Pexp_tuple <b>of</b> <b>(string option * expression) list</b> <i> </i> <br/> (* <b>Pexp_tuple(el)</b> represents</p>
<p>- <b>(E1, ..., En)</b> when <b>el</b> is <b>(None, E1); ...; (None, En)</b></p>

<p>- <b>(~L1:E1, ..., ~Ln:En)</b> when <b>el</b> is <b>(Some L1, E1); ...; (Some Ln, En)</b></p>

<p>-A mix, e.g., <b>(~L1:E1, E2)</b> when <b>el</b> is <b>(Some L1, E1); (None, E2)</b></p>
<p>Invariant: <b>n &gt;= 2</b></p>
<p> <br/> *) <br/> | Pexp_construct <b>of</b> <b>Longident.t Asttypes.loc * expression option</b> <i> </i> <br/> (* <b>Pexp_construct(C, exp)</b> represents:</p>
<p>- <b>C</b> when <b>exp</b> is <b>None</b> ,</p>
<p>- <b>C E</b> when <b>exp</b> is <b>Some E</b> ,</p>
<p>- <b>C (E1, ..., En)</b> when <b>exp</b> is <b>Some (Pexp_tuple[E1;...;En])</b></p>

<p> <br/> *) <br/> | Pexp_variant <b>of</b> <b>Asttypes.label * expression option</b> <i> </i> <br/> (* <b>Pexp_variant(`A, exp)</b> represents</p>
<p>- <b>`A</b> when <b>exp</b> is <b>None</b></p>

<p>- <b>`A E</b> when <b>exp</b> is <b>Some E</b></p>

<p> <br/> *) <br/> | Pexp_record <b>of</b> <b>(Longident.t Asttypes.loc * expression) list</b> <b>* expression option</b> <i> </i> <br/> (* <b>Pexp_record([(l1,P1) ; ... ; (ln,Pn)], exp0)</b> represents</p>
<p>- <b>{ l1=P1; ...; ln=Pn }</b> when <b>exp0</b> is <b>None</b></p>

<p>- <b>{ E0 with l1=P1; ...; ln=Pn }</b> when <b>exp0</b> is <b>Some E0</b></p>
<p>Invariant: <b>n &gt; 0</b></p>
<p> <br/> *) <br/> | Pexp_field <b>of</b> <b>expression * Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>E.l</b></p>
<p> <br/> *) <br/> | Pexp_setfield <b>of</b> <b>expression * Longident.t Asttypes.loc * expression</b> <i> </i> <br/> (* <b>E1.l &lt;- E2</b></p>
<p> <br/> *) <br/> | Pexp_array <b>of</b> <b>expression list</b> <i> </i> <br/> (* <b>[| E1; ...; En |]</b></p>
<p> <br/> *) <br/> | Pexp_ifthenelse <b>of</b> <b>expression * expression * expression option</b> <i> </i> <br/> (* <b>if E1 then E2 else E3</b></p>
<p> <br/> *) <br/> | Pexp_sequence <b>of</b> <b>expression * expression</b> <i> </i> <br/> (* <b>E1; E2</b></p>
<p> <br/> *) <br/> | Pexp_while <b>of</b> <b>expression * expression</b> <i> </i> <br/> (* <b>while E1 do E2 done</b></p>
<p> <br/> *) <br/> | Pexp_for <b>of</b> <b>pattern * expression * expression</b> <b>* Asttypes.direction_flag * expression</b> <i> </i> <br/> (* <b>Pexp_for(i, E1, E2, direction, E3)</b> represents:</p>
<p>- <b>for i = E1 to E2 do E3 done</b> when <b>direction</b> is <b>Asttypes.direction_flag.Upto</b></p>

<p>- <b>for i = E1 downto E2 do E3 done</b> when <b>direction</b> is <b>Asttypes.direction_flag.Downto</b></p>

<p> <br/> *) <br/> | Pexp_constraint <b>of</b> <b>expression * core_type</b> <i> </i> <br/> (* <b>(E : T)</b></p>
<p> <br/> *) <br/> | Pexp_coerce <b>of</b> <b>expression * core_type option * core_type</b> <i> </i> <br/> (* <b>Pexp_coerce(E, from, T)</b> represents</p>
<p>- <b>(E :&gt; T)</b> when <b>from</b> is <b>None</b> ,</p>
<p>- <b>(E : T0 :&gt; T)</b> when <b>from</b> is <b>Some T0</b> .</p>
<p> <br/> *) <br/> | Pexp_send <b>of</b> <b>expression * Asttypes.label Asttypes.loc</b> <i> </i> <br/> (* <b>E # m</b></p>
<p> <br/> *) <br/> | Pexp_new <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>new M.c</b></p>
<p> <br/> *) <br/> | Pexp_setinstvar <b>of</b> <b>Asttypes.label Asttypes.loc * expression</b> <i> </i> <br/> (* <b>x &lt;- 2</b></p>
<p> <br/> *) <br/> | Pexp_override <b>of</b> <b>(Asttypes.label Asttypes.loc * expression) list</b> <i> </i> <br/> (* <b>{&lt; x1 = E1; ...; xn = En &gt;}</b></p>
<p> <br/> *) <br/> | Pexp_letmodule <b>of</b> <b>string option Asttypes.loc * module_expr * expression</b> <i> </i> <br/> (* <b>let module M = ME in E</b></p>
<p> <br/> *) <br/> | Pexp_letexception <b>of</b> <b>extension_constructor * expression</b> <i> </i> <br/> (* <b>let exception C in E</b></p>
<p> <br/> *) <br/> | Pexp_assert <b>of</b> <b>expression</b> <i> </i> <br/> (* <b>assert E</b> .</p>
<p>Note: <b>assert false</b> is treated in a special way by the type-checker. <br/> *) <br/> | Pexp_lazy <b>of</b> <b>expression</b> <i> </i> <br/> (* <b>lazy E</b></p>
<p> <br/> *) <br/> | Pexp_poly <b>of</b> <b>expression * core_type option</b> <i> </i> <br/> (* Used for method bodies.</p>
<p>Can only be used as the expression under <b>Parsetree.class_field_kind.Cfk_concrete</b> for methods (not values). <br/> *) <br/> | Pexp_object <b>of</b> <b>class_structure</b> <i> </i> <br/> (* <b>object ... end</b></p>
<p> <br/> *) <br/> | Pexp_newtype <b>of</b> <b>string Asttypes.loc * expression</b> <i> </i> <br/> (* <b>fun (type t) -&gt; E</b></p>
<p> <br/> *) <br/> | Pexp_pack <b>of</b> <b>module_expr * package_type option</b> <i> </i> <br/> (* <b>(module ME)</b> or <b>(module ME : S)</b> . <br/> *) <br/> | Pexp_open <b>of</b> <b>open_declaration * expression</b> <i> </i> <br/> (* - <b>M.(E)</b></p>
<p>- <b>let open M in E</b></p>

<p>- <b>let open! M in E</b></p>

<p> <br/> *) <br/> | Pexp_letop <b>of</b> <b>letop</b> <i> </i> <br/> (* - <b>let* P = E0 in E1</b></p>
<p>- <b>let* P0 = E00 and* P1 = E01 in E1</b></p>

<p> <br/> *) <br/> | Pexp_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%id]</b></p>
<p> <br/> *) <br/> | Pexp_unreachable (* <b>.</b></p>
<p> <br/> *)</p>

<p><i>type case</i> = { <br/> pc_lhs : <b>pattern</b> ; <br/> pc_guard : <b>expression option</b> ; <br/> pc_rhs : <b>expression</b> ; <br/> }</p>

<p>Values of type <b>Parsetree.case</b> represents <b>(P -&gt; E)</b> or <b>(P when E0 -&gt; E)</b></p>

<p><i>type letop</i> = { <br/> let_ : <b>binding_op</b> ; <br/> ands : <b>binding_op list</b> ; <br/> body : <b>expression</b> ; <br/> }</p>

<p><i>type binding_op</i> = { <br/> pbop_op : <b>string Asttypes.loc</b> ; <br/> pbop_pat : <b>pattern</b> ; <br/> pbop_exp : <b>expression</b> ; <br/> pbop_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type function_param_desc</i> = <br/> | Pparam_val <b>of</b> <b>Asttypes.arg_label * expression option * pattern</b> <i> </i> <br/> (* <b>Pparam_val (lbl, exp0, P)</b> represents the parameter:</p>
<p>- <b>P</b> when <b>lbl</b> is <b>Asttypes.arg_label.Nolabel</b> and <b>exp0</b> is <b>None</b></p>

<p>- <b>~l:P</b> when <b>lbl</b> is <b>Asttypes.arg_label.Labelled</b> and <b>exp0</b> is <b>None</b></p>

<p>- <b>?l:P</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> and <b>exp0</b> is <b>None</b></p>

<p>- <b>?l:(P = E0)</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> and <b>exp0</b> is <b>Some E0</b></p>
<p>Note: If <b>E0</b> is provided, only <b>Asttypes.arg_label.Optional</b> is allowed. <br/> *) <br/> | Pparam_newtype <b>of</b> <b>string Asttypes.loc</b> <i> </i> <br/> (* <b>Pparam_newtype x</b> represents the parameter <b>(type x)</b> . <b>x</b> carries the location of the identifier, whereas the <b>pparam_loc</b> on the enclosing <b>function_param</b> node is the location of the <b>(type x)</b> as a whole.</p>
<p>Multiple parameters <b>(type a b c)</b> are represented as multiple <b>Pparam_newtype</b> nodes, let's say:</p>

<pre><b>[ { pparam_kind = Pparam_newtype a; pparam_loc = loc1 };</b>
           { pparam_kind = Pparam_newtype b; pparam_loc = loc2 };
           { pparam_kind = Pparam_newtype c; pparam_loc = loc3 };
         ]
      
</pre>
<p>Here, the first loc <b>loc1</b> is the location of <b>(type a b c)</b> , and the subsequent locs <b>loc2</b> and <b>loc3</b> are the same as <b>loc1</b> , except marked as ghost locations. The locations on <b>a</b> , <b>b</b> , <b>c</b> , correspond to the variables <b>a</b> , <b>b</b> , and <b>c</b> in the source code. <br/> *)</p>

<p><i>type function_param</i> = { <br/> pparam_loc : <b>Location.t</b> ; <br/> pparam_desc : <b>function_param_desc</b> ; <br/> }</p>

<p><i>type function_body</i> = <br/> | Pfunction_body <b>of</b> <b>expression</b> <br/> | Pfunction_cases <b>of</b> <b>case list * Location.t * attributes</b> <i> </i> <br/> (* In <b>Pfunction_cases (_, loc, attrs)</b> , the location extends from the start of the <b>function</b> keyword to the end of the last case. The compiler will only use typechecking-related attributes from <b>attrs</b> , e.g. enabling or disabling a warning. <br/> *)</p>

<p>See the comment on <b>Parsetree.expression_desc.Pexp_function</b> .</p>

<p><i>type type_constraint</i> = <br/> | Pconstraint <b>of</b> <b>core_type</b> <br/> | Pcoerce <b>of</b> <b>core_type option * core_type</b> <i> </i> <br/> (* See the comment on <b>Parsetree.expression_desc.Pexp_function</b> . <br/> *)</p>

 <h3>Value descriptions</h3>
<p><i>type value_description</i> = { <br/> pval_name : <b>string Asttypes.loc</b> ; <br/> pval_type : <b>core_type</b> ; <br/> pval_prim : <b>string list</b> ; <br/> pval_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> pval_loc : <b>Location.t</b> ; <br/> }</p>

<p>Values of type <b>Parsetree.value_description</b> represents:</p>
<p>- <b>val x: T</b> , when <b>Parsetree.value_description.pval_prim</b> is <b>[]</b></p>

<p>- <b>external x: T = &quot;s1&quot; ... &quot;sn&quot;</b> when <b>Parsetree.value_description.pval_prim</b> is <b>[&quot;s1&quot;;...&quot;sn&quot;]</b></p>

 <h3>Type declarations</h3>
<p><i>type type_declaration</i> = { <br/> ptype_name : <b>string Asttypes.loc</b> ; <br/> ptype_params : <b>(core_type * (Asttypes.variance * Asttypes.injectivity)) list</b> ; (* <b>('a1,...'an) t</b></p>
<p> <br/> *) <br/> ptype_cstrs : <b>(core_type * core_type * Location.t) list</b> ; (* <b>... constraint T1=T1' ... constraint Tn=Tn'</b></p>
<p> <br/> *) <br/> ptype_kind : <b>type_kind</b> ; <br/> ptype_private : <b>Asttypes.private_flag</b> ; (* for <b>= private ...</b></p>
<p> <br/> *) <br/> ptype_manifest : <b>core_type option</b> ; (* represents <b>= T</b></p>
<p> <br/> *) <br/> ptype_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> ptype_loc : <b>Location.t</b> ; <br/> }</p>

<p>Here are type declarations and their representation, for various <b>Parsetree.type_declaration.ptype_kind</b> and <b>Parsetree.type_declaration.ptype_manifest</b> values:</p>
<p>- <b>type t</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_abstract</b> , and <b>manifest</b> is <b>None</b> ,</p>
<p>- <b>type t = T0</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_abstract</b> , and <b>manifest</b> is <b>Some T0</b> ,</p>
<p>- <b>type t = C of T | ...</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_variant</b> , and <b>manifest</b> is <b>None</b> ,</p>
<p>- <b>type t = T0 = C of T | ...</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_variant</b> , and <b>manifest</b> is <b>Some T0</b> ,</p>
<p>- <b>type t = {l: T; ...}</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_record</b> , and <b>manifest</b> is <b>None</b> ,</p>
<p>- <b>type t = T0 = {l : T; ...}</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_record</b> , and <b>manifest</b> is <b>Some T0</b> ,</p>
<p>- <b>type t = ..</b> when <b>type_kind</b> is <b>Parsetree.type_kind.Ptype_open</b> , and <b>manifest</b> is <b>None</b> .</p>

<p><i>type type_kind</i> = <br/> | Ptype_abstract <br/> | Ptype_variant <b>of</b> <b>constructor_declaration list</b> <br/> | Ptype_record <b>of</b> <b>label_declaration list</b> <i> </i> <br/> (* Invariant: non-empty list <br/> *) <br/> | Ptype_open</p>

<p><i>type label_declaration</i> = { <br/> pld_name : <b>string Asttypes.loc</b> ; <br/> pld_mutable : <b>Asttypes.mutable_flag</b> ; <br/> pld_type : <b>core_type</b> ; <br/> pld_loc : <b>Location.t</b> ; <br/> pld_attributes : <b>attributes</b> ; (* <b>l : T [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p>- <b>{ ...; l: T; ... }</b> when <b>Parsetree.label_declaration.pld_mutable</b> is <b>Asttypes.mutable_flag.Immutable</b> ,</p>
<p>- <b>{ ...; mutable l: T; ... }</b> when <b>Parsetree.label_declaration.pld_mutable</b> is <b>Asttypes.mutable_flag.Mutable</b> .</p>
<p>Note: <b>T</b> can be a <b>Parsetree.core_type_desc.Ptyp_poly</b> .</p>

<p><i>type constructor_declaration</i> = { <br/> pcd_name : <b>string Asttypes.loc</b> ; <br/> pcd_vars : <b>string Asttypes.loc list</b> ; <br/> pcd_args : <b>constructor_arguments</b> ; <br/> pcd_res : <b>core_type option</b> ; <br/> pcd_loc : <b>Location.t</b> ; <br/> pcd_attributes : <b>attributes</b> ; (* <b>C of ... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type constructor_arguments</i> = <br/> | Pcstr_tuple <b>of</b> <b>core_type list</b> <br/> | Pcstr_record <b>of</b> <b>label_declaration list</b> <i> </i> <br/> (* Values of type <b>Parsetree.constructor_declaration</b> represents the constructor arguments of:</p>
<p>- <b>C of T1 * ... * Tn</b> when <b>res = None</b> , and <b>args = Pcstr_tuple [T1; ... ; Tn]</b> ,</p>
<p>- <b>C: T0</b> when <b>res = Some T0</b> , and <b>args = Pcstr_tuple []</b> ,</p>
<p>- <b>C: T1 * ... * Tn -&gt; T0</b> when <b>res = Some T0</b> , and <b>args = Pcstr_tuple [T1; ... ; Tn]</b> ,</p>
<p>- <b>C of {...}</b> when <b>res = None</b> , and <b>args = Pcstr_record [...]</b> ,</p>
<p>- <b>C: {...} -&gt; T0</b> when <b>res = Some T0</b> , and <b>args = Pcstr_record [...]</b> .</p>
<p> <br/> *)</p>

<p><i>type type_extension</i> = { <br/> ptyext_path : <b>Longident.t Asttypes.loc</b> ; <br/> ptyext_params : <b>(core_type * (Asttypes.variance * Asttypes.injectivity)) list</b> ; <br/> ptyext_constructors : <b>extension_constructor list</b> ; <br/> ptyext_private : <b>Asttypes.private_flag</b> ; <br/> ptyext_loc : <b>Location.t</b> ; <br/> ptyext_attributes : <b>attributes</b> ; (* ... <b>@@id1</b> <b>@@id2</b></p>
<p> <br/> *) <br/> }</p>

<p>Definition of new extensions constructors for the extensive sum type <b>t</b> ( <b>type t += ...</b> ).</p>

<p><i>type extension_constructor</i> = { <br/> pext_name : <b>string Asttypes.loc</b> ; <br/> pext_kind : <b>extension_constructor_kind</b> ; <br/> pext_loc : <b>Location.t</b> ; <br/> pext_attributes : <b>attributes</b> ; (* <b>C of ... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type type_exception</i> = { <br/> ptyexn_constructor : <b>extension_constructor</b> ; <br/> ptyexn_loc : <b>Location.t</b> ; <br/> ptyexn_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p>Definition of a new exception ( <b>exception E</b> ).</p>

<p><i>type extension_constructor_kind</i> = <br/> | Pext_decl <b>of</b> <b>string Asttypes.loc list * constructor_arguments</b> <b>* core_type option</b> <i> </i> <br/> (* <b>Pext_decl(existentials, c_args, t_opt)</b> describes a new extension constructor. It can be:</p>
<p>- <b>C of T1 * ... * Tn</b> when:</p>
<p>- <b>existentials</b> is <b>[]</b> ,</p>
<p>- <b>c_args</b> is <b>[T1; ...; Tn]</b> ,</p>
<p>- <b>t_opt</b> is <b>None</b></p>

<p>- <b>C: T0</b> when</p>
<p>- <b>existentials</b> is <b>[]</b> ,</p>
<p>- <b>c_args</b> is <b>[]</b> ,</p>
<p>- <b>t_opt</b> is <b>Some T0</b> .</p>

<p>- <b>C: T1 * ... * Tn -&gt; T0</b> when</p>
<p>- <b>existentials</b> is <b>[]</b> ,</p>
<p>- <b>c_args</b> is <b>[T1; ...; Tn]</b> ,</p>
<p>- <b>t_opt</b> is <b>Some T0</b> .</p>

<p>- <b>C: 'a... . T1 * ... * Tn -&gt; T0</b> when</p>
<p>- <b>existentials</b> is <b>['a;...]</b> ,</p>
<p>- <b>c_args</b> is <b>[T1; ... ; Tn]</b> ,</p>
<p>- <b>t_opt</b> is <b>Some T0</b> .</p>

<p> <br/> *) <br/> | Pext_rebind <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>Pext_rebind(D)</b> re-export the constructor <b>D</b> with the new name <b>C</b></p>
<p> <br/> *)</p>

 <h3>Class language</h3> <h3>Type expressions for the class language</h3>
<p><i>type class_type</i> = { <br/> pcty_desc : <b>class_type_desc</b> ; <br/> pcty_loc : <b>Location.t</b> ; <br/> pcty_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type class_type_desc</i> = <br/> | Pcty_constr <b>of</b> <b>Longident.t Asttypes.loc * core_type list</b> <i> </i> <br/> (* - <b>c</b></p>
<p>- <b>['a1, ..., 'an] c</b></p>

<p> <br/> *) <br/> | Pcty_signature <b>of</b> <b>class_signature</b> <i> </i> <br/> (* <b>object ... end</b></p>
<p> <br/> *) <br/> | Pcty_arrow <b>of</b> <b>Asttypes.arg_label * core_type * class_type</b> <i> </i> <br/> (* <b>Pcty_arrow(lbl, T, CT)</b> represents:</p>
<p>- <b>T -&gt; CT</b> when <b>lbl</b> is <b>Asttypes.arg_label.Nolabel</b> ,</p>
<p>- <b>~l:T -&gt; CT</b> when <b>lbl</b> is <b>Asttypes.arg_label.Labelled</b> ,</p>
<p>- <b>?l:T -&gt; CT</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> .</p>
<p> <br/> *) <br/> | Pcty_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>%id</b></p>
<p> <br/> *) <br/> | Pcty_open <b>of</b> <b>open_description * class_type</b> <i> </i> <br/> (* <b>let open M in CT</b></p>
<p> <br/> *)</p>

<p><i>type class_signature</i> = { <br/> pcsig_self : <b>core_type</b> ; <br/> pcsig_fields : <b>class_type_field list</b> ; <br/> }</p>

<p>Values of type <b>class_signature</b> represents:</p>
<p>- <b>object('selfpat) ... end</b></p>

<p>- <b>object ... end</b> when <b>Parsetree.class_signature.pcsig_self</b> is <b>Parsetree.core_type_desc.Ptyp_any</b></p>

<p><i>type class_type_field</i> = { <br/> pctf_desc : <b>class_type_field_desc</b> ; <br/> pctf_loc : <b>Location.t</b> ; <br/> pctf_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type class_type_field_desc</i> = <br/> | Pctf_inherit <b>of</b> <b>class_type</b> <i> </i> <br/> (* <b>inherit CT</b></p>
<p> <br/> *) <br/> | Pctf_val <b>of</b> <b>(Asttypes.label Asttypes.loc * Asttypes.mutable_flag *</b> <b>Asttypes.virtual_flag * core_type)</b> <i> </i> <br/> (* <b>val x: T</b></p>
<p> <br/> *) <br/> | Pctf_method <b>of</b> <b>(Asttypes.label Asttypes.loc * Asttypes.private_flag *</b> <b>Asttypes.virtual_flag * core_type)</b> <i> </i> <br/> (* <b>method x: T</b></p>
<p>Note: <b>T</b> can be a <b>Parsetree.core_type_desc.Ptyp_poly</b> . <br/> *) <br/> | Pctf_constraint <b>of</b> <b>(core_type * core_type)</b> <i> </i> <br/> (* <b>constraint T1 = T2</b></p>
<p> <br/> *) <br/> | Pctf_attribute <b>of</b> <b>attribute</b> <i> </i> <br/> (* <b>[@@@id]</b></p>
<p> <br/> *) <br/> | Pctf_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%%id]</b></p>
<p> <br/> *)</p>

<p><i>type</i> <b>'a</b> <i>class_infos</i> = { <br/> pci_virt : <b>Asttypes.virtual_flag</b> ; <br/> pci_params : <b>(core_type * (Asttypes.variance * Asttypes.injectivity)) list</b> ; <br/> pci_name : <b>string Asttypes.loc</b> ; <br/> pci_expr : <b>'a</b> ; <br/> pci_loc : <b>Location.t</b> ; <br/> pci_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p>Values of type <b>class_expr class_infos</b> represents:</p>
<p>- <b>class c = ...</b></p>

<p>- <b>class ['a1,...,'an] c = ...</b></p>

<p>- <b>class virtual c = ...</b></p>
<p>They are also used for &quot;class type&quot; declaration.</p>

<p><i>type class_description</i> = <b>class_type class_infos</b></p>

<p><i>type class_type_declaration</i> = <b>class_type class_infos</b></p>

 <h3>Value expressions for the class language</h3>
<p><i>type class_expr</i> = { <br/> pcl_desc : <b>class_expr_desc</b> ; <br/> pcl_loc : <b>Location.t</b> ; <br/> pcl_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type class_expr_desc</i> = <br/> | Pcl_constr <b>of</b> <b>Longident.t Asttypes.loc * core_type list</b> <i> </i> <br/> (* <b>c</b> and <b>['a1, ..., 'an] c</b></p>
<p> <br/> *) <br/> | Pcl_structure <b>of</b> <b>class_structure</b> <i> </i> <br/> (* <b>object ... end</b></p>
<p> <br/> *) <br/> | Pcl_fun <b>of</b> <b>Asttypes.arg_label * expression option * pattern</b> <b>* class_expr</b> <i> </i> <br/> (* <b>Pcl_fun(lbl, exp0, P, CE)</b> represents:</p>
<p>- <b>fun P -&gt; CE</b> when <b>lbl</b> is <b>Asttypes.arg_label.Nolabel</b> and <b>exp0</b> is <b>None</b> ,</p>
<p>- <b>fun ~l:P -&gt; CE</b> when <b>lbl</b> is <b>Asttypes.arg_label.Labelled</b> and <b>exp0</b> is <b>None</b> ,</p>
<p>- <b>fun ?l:P -&gt; CE</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> and <b>exp0</b> is <b>None</b> ,</p>
<p>- <b>fun ?l:(P = E0) -&gt; CE</b> when <b>lbl</b> is <b>Asttypes.arg_label.Optional</b> and <b>exp0</b> is <b>Some E0</b> .</p>
<p> <br/> *) <br/> | Pcl_apply <b>of</b> <b>class_expr * (Asttypes.arg_label * expression) list</b> <i> </i> <br/> (* <b>Pcl_apply(CE, [(l1,E1) ; ... ; (ln,En)])</b> represents <b>CE ~l1:E1 ... ~ln:En</b> . <b>li</b> can be empty (non labeled argument) or start with <b>?</b> (optional argument).</p>
<p>Invariant: <b>n &gt; 0</b></p>
<p> <br/> *) <br/> | Pcl_let <b>of</b> <b>Asttypes.rec_flag * value_binding list * class_expr</b> <i> </i> <br/> (* <b>Pcl_let(rec, [(P1, E1); ... ; (Pn, En)], CE)</b> represents:</p>
<p>- <b>let P1 = E1 and ... and Pn = EN in CE</b> when <b>rec</b> is <b>Asttypes.rec_flag.Nonrecursive</b> ,</p>
<p>- <b>let rec P1 = E1 and ... and Pn = EN in CE</b> when <b>rec</b> is <b>Asttypes.rec_flag.Recursive</b> .</p>
<p> <br/> *) <br/> | Pcl_constraint <b>of</b> <b>class_expr * class_type</b> <i> </i> <br/> (* <b>(CE : CT)</b></p>
<p> <br/> *) <br/> | Pcl_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%id]</b></p>
<p> <br/> *) <br/> | Pcl_open <b>of</b> <b>open_description * class_expr</b> <i> </i> <br/> (* <b>let open M in CE</b></p>
<p> <br/> *)</p>

<p><i>type class_structure</i> = { <br/> pcstr_self : <b>pattern</b> ; <br/> pcstr_fields : <b>class_field list</b> ; <br/> }</p>

<p>Values of type <b>Parsetree.class_structure</b> represents:</p>
<p>- <b>object(selfpat) ... end</b></p>

<p>- <b>object ... end</b> when <b>Parsetree.class_structure.pcstr_self</b> is <b>Parsetree.pattern_desc.Ppat_any</b></p>

<p><i>type class_field</i> = { <br/> pcf_desc : <b>class_field_desc</b> ; <br/> pcf_loc : <b>Location.t</b> ; <br/> pcf_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type class_field_desc</i> = <br/> | Pcf_inherit <b>of</b> <b>Asttypes.override_flag * class_expr * string Asttypes.loc option</b> <i> </i> <br/> (* <b>Pcf_inherit(flag, CE, s)</b> represents:</p>
<p>- <b>inherit CE</b> when <b>flag</b> is <b>Asttypes.override_flag.Fresh</b> and <b>s</b> is <b>None</b> ,</p>
<p>- <b>inherit CE as x</b> when <b>flag</b> is <b>Asttypes.override_flag.Fresh</b> and <b>s</b> is <b>Some x</b> ,</p>
<p>- <b>inherit! CE</b> when <b>flag</b> is <b>Asttypes.override_flag.Override</b> and <b>s</b> is <b>None</b> ,</p>
<p>- <b>inherit! CE as x</b> when <b>flag</b> is <b>Asttypes.override_flag.Override</b> and <b>s</b> is <b>Some x</b></p>

<p> <br/> *) <br/> | Pcf_val <b>of</b> <b>(Asttypes.label Asttypes.loc * Asttypes.mutable_flag *</b> <b>class_field_kind)</b> <i> </i> <br/> (* <b>Pcf_val(x,flag, kind)</b> represents:</p>
<p>- <b>val x = E</b> when <b>flag</b> is <b>Asttypes.mutable_flag.Immutable</b> and <b>kind</b> is <b>Parsetree.class_field_kind.Cfk_concrete</b></p>

<p>- <b>val virtual x: T</b> when <b>flag</b> is <b>Asttypes.mutable_flag.Immutable</b> and <b>kind</b> is <b>Parsetree.class_field_kind.Cfk_virtual</b></p>

<p>- <b>val mutable x = E</b> when <b>flag</b> is <b>Asttypes.mutable_flag.Mutable</b> and <b>kind</b> is <b>Parsetree.class_field_kind.Cfk_concrete</b></p>

<p>- <b>val mutable virtual x: T</b> when <b>flag</b> is <b>Asttypes.mutable_flag.Mutable</b> and <b>kind</b> is <b>Parsetree.class_field_kind.Cfk_virtual</b></p>

<p> <br/> *) <br/> | Pcf_method <b>of</b> <b>(Asttypes.label Asttypes.loc * Asttypes.private_flag *</b> <b>class_field_kind)</b> <i> </i> <br/> (* - <b>method x = E</b> ( <b>E</b> can be a <b>Parsetree.expression_desc.Pexp_poly</b> )</p>
<p>- <b>method virtual x: T</b> ( <b>T</b> can be a <b>Parsetree.core_type_desc.Ptyp_poly</b> )</p>
<p> <br/> *) <br/> | Pcf_constraint <b>of</b> <b>(core_type * core_type)</b> <i> </i> <br/> (* <b>constraint T1 = T2</b></p>
<p> <br/> *) <br/> | Pcf_initializer <b>of</b> <b>expression</b> <i> </i> <br/> (* <b>initializer E</b></p>
<p> <br/> *) <br/> | Pcf_attribute <b>of</b> <b>attribute</b> <i> </i> <br/> (* <b>[@@@id]</b></p>
<p> <br/> *) <br/> | Pcf_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%%id]</b></p>
<p> <br/> *)</p>

<p><i>type class_field_kind</i> = <br/> | Cfk_virtual <b>of</b> <b>core_type</b> <br/> | Cfk_concrete <b>of</b> <b>Asttypes.override_flag * expression</b></p>

<p><i>type class_declaration</i> = <b>class_expr class_infos</b></p>

 <h3>Module language</h3> <h3>Type expressions for the module language</h3>
<p><i>type module_type</i> = { <br/> pmty_desc : <b>module_type_desc</b> ; <br/> pmty_loc : <b>Location.t</b> ; <br/> pmty_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type module_type_desc</i> = <br/> | Pmty_ident <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>Pmty_ident(S)</b> represents <b>S</b></p>
<p> <br/> *) <br/> | Pmty_signature <b>of</b> <b>signature</b> <i> </i> <br/> (* <b>sig ... end</b></p>
<p> <br/> *) <br/> | Pmty_functor <b>of</b> <b>functor_parameter * module_type</b> <i> </i> <br/> (* <b>functor(X : MT1) -&gt; MT2</b></p>
<p> <br/> *) <br/> | Pmty_with <b>of</b> <b>module_type * with_constraint list</b> <i> </i> <br/> (* <b>MT with ...</b></p>
<p> <br/> *) <br/> | Pmty_typeof <b>of</b> <b>module_expr</b> <i> </i> <br/> (* <b>module type of ME</b></p>
<p> <br/> *) <br/> | Pmty_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%id]</b></p>
<p> <br/> *) <br/> | Pmty_alias <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>(module M)</b></p>
<p> <br/> *)</p>

<p><i>type functor_parameter</i> = <br/> | Unit (* <b>()</b></p>
<p> <br/> *) <br/> | Named <b>of</b> <b>string option Asttypes.loc * module_type</b> <i> </i> <br/> (* <b>Named(name, MT)</b> represents:</p>
<p>- <b>(X : MT)</b> when <b>name</b> is <b>Some X</b> ,</p>
<p>- <b>(_ : MT)</b> when <b>name</b> is <b>None</b></p>

<p> <br/> *)</p>

<p><i>type signature</i> = <b>signature_item list</b></p>

<p><i>type signature_item</i> = { <br/> psig_desc : <b>signature_item_desc</b> ; <br/> psig_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type signature_item_desc</i> = <br/> | Psig_value <b>of</b> <b>value_description</b> <i> </i> <br/> (* - <b>val x: T</b></p>
<p>- <b>external x: T = &quot;s1&quot; ... &quot;sn&quot;</b></p>

<p> <br/> *) <br/> | Psig_type <b>of</b> <b>Asttypes.rec_flag * type_declaration list</b> <i> </i> <br/> (* <b>type t1 = ... and ... and tn = ...</b></p>
<p> <br/> *) <br/> | Psig_typesubst <b>of</b> <b>type_declaration list</b> <i> </i> <br/> (* <b>type t1 := ... and ... and tn := ...</b></p>
<p> <br/> *) <br/> | Psig_typext <b>of</b> <b>type_extension</b> <i> </i> <br/> (* <b>type t1 += ...</b></p>
<p> <br/> *) <br/> | Psig_exception <b>of</b> <b>type_exception</b> <i> </i> <br/> (* <b>exception C of T</b></p>
<p> <br/> *) <br/> | Psig_module <b>of</b> <b>module_declaration</b> <i> </i> <br/> (* <b>module X = M</b> and <b>module X : MT</b></p>
<p> <br/> *) <br/> | Psig_modsubst <b>of</b> <b>module_substitution</b> <i> </i> <br/> (* <b>module X := M</b></p>
<p> <br/> *) <br/> | Psig_recmodule <b>of</b> <b>module_declaration list</b> <i> </i> <br/> (* <b>module rec X1 : MT1 and ... and Xn : MTn</b></p>
<p> <br/> *) <br/> | Psig_modtype <b>of</b> <b>module_type_declaration</b> <i> </i> <br/> (* <b>module type S = MT</b> and <b>module type S</b></p>
<p> <br/> *) <br/> | Psig_modtypesubst <b>of</b> <b>module_type_declaration</b> <i> </i> <br/> (* <b>module type S := ...</b></p>
<p> <br/> *) <br/> | Psig_open <b>of</b> <b>open_description</b> <i> </i> <br/> (* <b>open X</b></p>
<p> <br/> *) <br/> | Psig_include <b>of</b> <b>include_description</b> <i> </i> <br/> (* <b>include MT</b></p>
<p> <br/> *) <br/> | Psig_class <b>of</b> <b>class_description list</b> <i> </i> <br/> (* <b>class c1 : ... and ... and cn : ...</b></p>
<p> <br/> *) <br/> | Psig_class_type <b>of</b> <b>class_type_declaration list</b> <i> </i> <br/> (* <b>class type ct1 = ... and ... and ctn = ...</b></p>
<p> <br/> *) <br/> | Psig_attribute <b>of</b> <b>attribute</b> <i> </i> <br/> (* <b>[@@@id]</b></p>
<p> <br/> *) <br/> | Psig_extension <b>of</b> <b>extension * attributes</b> <i> </i> <br/> (* <b>[%%id]</b></p>
<p> <br/> *)</p>

<p><i>type module_declaration</i> = { <br/> pmd_name : <b>string option Asttypes.loc</b> ; <br/> pmd_type : <b>module_type</b> ; <br/> pmd_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> pmd_loc : <b>Location.t</b> ; <br/> }</p>

<p>Values of type <b>module_declaration</b> represents <b>S : MT</b></p>

<p><i>type module_substitution</i> = { <br/> pms_name : <b>string Asttypes.loc</b> ; <br/> pms_manifest : <b>Longident.t Asttypes.loc</b> ; <br/> pms_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> pms_loc : <b>Location.t</b> ; <br/> }</p>

<p>Values of type <b>module_substitution</b> represents <b>S := M</b></p>

<p><i>type module_type_declaration</i> = { <br/> pmtd_name : <b>string Asttypes.loc</b> ; <br/> pmtd_type : <b>module_type option</b> ; <br/> pmtd_attributes : <b>attributes</b> ; (* <b>... [@@id1] [@@id2]</b></p>
<p> <br/> *) <br/> pmtd_loc : <b>Location.t</b> ; <br/> }</p>

<p>Values of type <b>module_type_declaration</b> represents:</p>
<p>- <b>S = MT</b> ,</p>
<p>- <b>S</b> for abstract module type declaration, when <b>Parsetree.module_type_declaration.pmtd_type</b> is <b>None</b> .</p>

<p><i>type</i> <b>'a</b> <i>open_infos</i> = { <br/> popen_expr : <b>'a</b> ; <br/> popen_override : <b>Asttypes.override_flag</b> ; <br/> popen_loc : <b>Location.t</b> ; <br/> popen_attributes : <b>attributes</b> ; <br/> }</p>

<p>Values of type <b>'a open_infos</b> represents:</p>
<p>- <b>open! X</b> when <b>Parsetree.open_infos.popen_override</b> is <b>Asttypes.override_flag.Override</b> (silences the &quot;used identifier shadowing&quot; warning)</p>
<p>- <b>open X</b> when <b>Parsetree.open_infos.popen_override</b> is <b>Asttypes.override_flag.Fresh</b></p>

<p><i>type open_description</i> = <b>Longident.t Asttypes.loc open_infos</b></p>

<p>Values of type <b>open_description</b> represents:</p>
<p>- <b>open M.N</b></p>

<p>- <b>open M(N).O</b></p>

<p><i>type open_declaration</i> = <b>module_expr open_infos</b></p>

<p>Values of type <b>open_declaration</b> represents:</p>
<p>- <b>open M.N</b></p>

<p>- <b>open M(N).O</b></p>

<p>- <b>open struct ... end</b></p>

<p><i>type</i> <b>'a</b> <i>include_infos</i> = { <br/> pincl_mod : <b>'a</b> ; <br/> pincl_loc : <b>Location.t</b> ; <br/> pincl_attributes : <b>attributes</b> ; <br/> }</p>

<p><i>type include_description</i> = <b>module_type include_infos</b></p>

<p>Values of type <b>include_description</b> represents <b>include MT</b></p>

<p><i>type include_declaration</i> = <b>module_expr include_infos</b></p>

<p>Values of type <b>include_declaration</b> represents <b>include ME</b></p>

<p><i>type with_constraint</i> = <br/> | Pwith_type <b>of</b> <b>Longident.t Asttypes.loc * type_declaration</b> <i> </i> <br/> (* <b>with type X.t = ...</b></p>
<p>Note: the last component of the longident must match the name of the type_declaration. <br/> *) <br/> | Pwith_module <b>of</b> <b>Longident.t Asttypes.loc * Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>with module X.Y = Z</b></p>
<p> <br/> *) <br/> | Pwith_modtype <b>of</b> <b>Longident.t Asttypes.loc * module_type</b> <i> </i> <br/> (* <b>with module type X.Y = Z</b></p>
<p> <br/> *) <br/> | Pwith_modtypesubst <b>of</b> <b>Longident.t Asttypes.loc * module_type</b> <i> </i> <br/> (* <b>with module type X.Y := sig end</b></p>
<p> <br/> *) <br/> | Pwith_typesubst <b>of</b> <b>Longident.t Asttypes.loc * type_declaration</b> <i> </i> <br/> (* <b>with type X.t := ..., same format as [Pwith_type]</b></p>
<p> <br/> *) <br/> | Pwith_modsubst <b>of</b> <b>Longident.t Asttypes.loc * Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>with module X.Y := Z</b></p>
<p> <br/> *)</p>

 <h3>Value expressions for the module language</h3>
<p><i>type module_expr</i> = { <br/> pmod_desc : <b>module_expr_desc</b> ; <br/> pmod_loc : <b>Location.t</b> ; <br/> pmod_attributes : <b>attributes</b> ; (* <b>... [@id1] [@id2]</b></p>
<p> <br/> *) <br/> }</p>

<p><i>type module_expr_desc</i> = <br/> | Pmod_ident <b>of</b> <b>Longident.t Asttypes.loc</b> <i> </i> <br/> (* <b>X</b></p>
<p> <br/> *) <br/> | Pmod_structure <b>of</b> <b>structure</b> <i> </i> <br/> (* <b>struct ... end</b></p>
<p> <br/> *) <br/> | Pmod_functor <b>of</b> <b>functor_parameter * module_expr</b> <i> </i> <br/> (* <b>functor(X : MT1) -&gt; ME</b></p>
<p> <br/> *) <br/> | Pmod_apply <b>of</b> <b>module_expr * module_expr</b> <i> </i> <br/> (* <b>ME1(ME2)</b></p>
<p> <br/> *) <br/> | Pmod_apply_unit <b>of</b> <b>module_expr</b> <i> </i> <br/> (* <b>ME1()</b></p>
<p> <br/> *) <br/> | Pmod_constraint <b>of</b> <b>module_expr * module_type</b> <i> </i> <br/> (* <b>(ME : MT)</b></p>
<p> <br/> *) <br/> | Pmod_unpack <b>of</b> <b>expression</b> <i> </i> <br/> (* <b>(val E)</b></p>
<p> <br/> *) <br/> | Pmod_extension <b>of</b> <b>extension</b> <i> </i> <br/> (* <b>[%id]</b></p>
<p> <br/> *)</p>

<p><i>type structure</i> = <b>structure_item list</b></p>

<p><i>type structure_item</i> = { <br/> pstr_desc : <b>structure_item_desc</b> ; <br/> pstr_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type structure_item_desc</i> = <br/> | Pstr_eval <b>of</b> <b>expression * attributes</b> <i> </i> <br/> (* <b>E</b></p>
<p> <br/> *) <br/> | Pstr_value <b>of</b> <b>Asttypes.rec_flag * value_binding list</b> <i> </i> <br/> (* <b>Pstr_value(rec, [(P1, E1 ; ... ; (Pn, En))])</b> represents:</p>
<p>- <b>let P1 = E1 and ... and Pn = EN</b> when <b>rec</b> is <b>Asttypes.rec_flag.Nonrecursive</b> ,</p>
<p>- <b>let rec P1 = E1 and ... and Pn = EN</b> when <b>rec</b> is <b>Asttypes.rec_flag.Recursive</b> .</p>
<p> <br/> *) <br/> | Pstr_primitive <b>of</b> <b>value_description</b> <i> </i> <br/> (* - <b>val x: T</b></p>
<p>- <b>external x: T = &quot;s1&quot; ... &quot;sn&quot;</b></p>

<p> <br/> *) <br/> | Pstr_type <b>of</b> <b>Asttypes.rec_flag * type_declaration list</b> <i> </i> <br/> (* <b>type t1 = ... and ... and tn = ...</b></p>
<p> <br/> *) <br/> | Pstr_typext <b>of</b> <b>type_extension</b> <i> </i> <br/> (* <b>type t1 += ...</b></p>
<p> <br/> *) <br/> | Pstr_exception <b>of</b> <b>type_exception</b> <i> </i> <br/> (* - <b>exception C of T</b></p>
<p>- <b>exception C = M.X</b></p>

<p> <br/> *) <br/> | Pstr_module <b>of</b> <b>module_binding</b> <i> </i> <br/> (* <b>module X = ME</b></p>
<p> <br/> *) <br/> | Pstr_recmodule <b>of</b> <b>module_binding list</b> <i> </i> <br/> (* <b>module rec X1 = ME1 and ... and Xn = MEn</b></p>
<p> <br/> *) <br/> | Pstr_modtype <b>of</b> <b>module_type_declaration</b> <i> </i> <br/> (* <b>module type S = MT</b></p>
<p> <br/> *) <br/> | Pstr_open <b>of</b> <b>open_declaration</b> <i> </i> <br/> (* <b>open X</b></p>
<p> <br/> *) <br/> | Pstr_class <b>of</b> <b>class_declaration list</b> <i> </i> <br/> (* <b>class c1 = ... and ... and cn = ...</b></p>
<p> <br/> *) <br/> | Pstr_class_type <b>of</b> <b>class_type_declaration list</b> <i> </i> <br/> (* <b>class type ct1 = ... and ... and ctn = ...</b></p>
<p> <br/> *) <br/> | Pstr_include <b>of</b> <b>include_declaration</b> <i> </i> <br/> (* <b>include ME</b></p>
<p> <br/> *) <br/> | Pstr_attribute <b>of</b> <b>attribute</b> <i> </i> <br/> (* <b>[@@@id]</b></p>
<p> <br/> *) <br/> | Pstr_extension <b>of</b> <b>extension * attributes</b> <i> </i> <br/> (* <b>[%%id]</b></p>
<p> <br/> *)</p>

<p><i>type value_constraint</i> = <br/> | Pvc_constraint <b>of {</b> <br/> locally_abstract_univars : <b>string Asttypes.loc list</b> ; <br/> typ : <b>core_type</b> ; <br/> } <br/> | Pvc_coercion <b>of {</b> <br/> ground : <b>core_type option</b> ; <br/> coercion : <b>core_type</b> ; <br/> } <i> </i> <br/> (* - <b>Pvc_constraint { locally_abstract_univars=[]; typ}</b> is a simple type constraint on a value binding: <b>let x : typ</b></p>
<p>-More generally, in <b>Pvc_constraint { locally_abstract_univars; typ}</b></p>
<p><b>locally_abstract_univars</b> is the list of locally abstract type variables in <b>let x: type a ... . typ</b></p>

<p>- <b>Pvc_coercion { ground=None; coercion }</b> represents <b>let x :&gt; typ</b></p>

<p>- <b>Pvc_coercion { ground=Some g; coercion }</b> represents <b>let x : g :&gt; typ</b></p>

<p> <br/> *)</p>

<p><i>type value_binding</i> = { <br/> pvb_pat : <b>pattern</b> ; <br/> pvb_expr : <b>expression</b> ; <br/> pvb_constraint : <b>value_constraint option</b> ; <br/> pvb_attributes : <b>attributes</b> ; <br/> pvb_loc : <b>Location.t</b> ; <br/> }</p>

<p><b>let pat : type_constraint = exp</b></p>

<p><i>type module_binding</i> = { <br/> pmb_name : <b>string option Asttypes.loc</b> ; <br/> pmb_expr : <b>module_expr</b> ; <br/> pmb_attributes : <b>attributes</b> ; <br/> pmb_loc : <b>Location.t</b> ; <br/> }</p>

<p>Values of type <b>module_binding</b> represents <b>module X = ME</b></p>

 <h3>Toplevel</h3> <h3>Toplevel phrases</h3>
<p><i>type toplevel_phrase</i> = <br/> | Ptop_def <b>of</b> <b>structure</b> <br/> | Ptop_dir <b>of</b> <b>toplevel_directive</b> <i> </i> <br/> (* <b>#use</b> , <b>#load</b> ... <br/> *)</p>

<p><i>type toplevel_directive</i> = { <br/> pdir_name : <b>string Asttypes.loc</b> ; <br/> pdir_arg : <b>directive_argument option</b> ; <br/> pdir_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type directive_argument</i> = { <br/> pdira_desc : <b>directive_argument_desc</b> ; <br/> pdira_loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type directive_argument_desc</i> = <br/> | Pdir_string <b>of</b> <b>string</b> <br/> | Pdir_int <b>of</b> <b>string * char option</b> <br/> | Pdir_ident <b>of</b> <b>Longident.t</b> <br/> | Pdir_bool <b>of</b> <b>bool</b></p>
