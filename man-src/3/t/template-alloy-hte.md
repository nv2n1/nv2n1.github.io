---
title: "Template::Alloy::HTE(3)"
name: "template-alloy-hte"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-hte/"
description: "Template::Alloy::HTE – HTML::Template and HTML::Template::Expr roles."
---

<p>Template::Alloy::HTE – HTML::Template and HTML::Template::Expr roles.</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::HTE role provides syntax and interface support for the HTML::Template and HTML::Template::Expr modules.</p>
<p>Provides for extra or extended features that may not be as commonly used. This module should not normally be used by itself.</p>
<p>See the Template::Alloy documentation for configuration and other parameters.</p> <h2>HOW IS Template::Alloy DIFFERENT FROM HTML::Template</h2>
<p>Alloy can use the same base template syntax and configuration items as HTE and HT. The internals of Alloy were written to support TT3, but were general enough to be extended to support HTML::Template as well. The result is HTML::Template::Expr compatible syntax, with Alloy speed and a wide range of additional features.</p>
<p>The TMPL_VAR, TMPL_IF, TMPL_ELSE, TMPL_UNLESS, TMPL_LOOP, and TMPL_INCLUDE all work identically to HTML::Template.</p>
<ul> <li>Added support for other TT3 directives and for TT style &quot;dot notation.&quot;  <pre>    &lt;TMPL_SET a = &quot;bar&quot;&gt;
    &lt;TMPL_SET b = [1 .. 25]&gt;
    &lt;TMPL_SET foo = PROCESS 'filename.tt'&gt;
    &lt;TMPL_GET foo&gt;  # similar to &lt;TMPL_VAR NAME=&quot;foo&quot;&gt;
    &lt;TMPL_GET b.3&gt;
    &lt;TMPL_GET my.nested.chained.variable.1&gt;
    &lt;TMPL_GET my_var | html&gt;
    &lt;TMPL_USE foo = DBI(db =&gt; ...)&gt;
    &lt;TMPL_CALL foo.connect&gt;
    </pre> <p>Any of the TT directives can be used in HTML::Template documents.</p> <p>For many die-hard HTML::Template fans, it is probably quite scary to be providing all of the TT functionality. All of the extended TT functionality can be disabled by setting the NO_TT configuration item. The NO_TT configuration is automatically set if the SYNTAX is set to &quot;ht&quot; and the output method is called.</p> </li> <li>There is an ELSIF!!!  <pre>    &lt;TMPL_IF foo&gt;
      FOO
    &lt;TMPL_ELSIF bar&gt;
      BAR
    &lt;TMPL_ELSE&gt;
      Done then
    &lt;/TMPL_IF&gt;
    </pre> </li> <li>Added CHOMP capabilities (PRE_CHOMP and POST_CHOMP)  <pre>    Foo
    &lt;~TMPL_VAR EXPR=&quot;1+2&quot;~&gt;
    Bar
    Prints Foo3Bar
    </pre> </li> <li>Added INTERPOLATE capability  <pre>    &lt;TMPL_SET foo = 'FOO'&gt;
    &lt;TMPL_CONFIG INTERPOLATE =&gt; 1&gt;
    $foo &lt;TMPL_GET foo&gt; ${ 1 + 2 }
    Prints
    FOO FOO 3
    </pre> </li> <li>Allow for HTML::Template templates to include TT style templates.  <pre>    &lt;TMPL_CONFIG SYNTAX =&gt; 'tt3'&gt;
    &lt;TMPL_INCLUDE &quot;filename.tt&quot;&gt;
    </pre> </li> <li>Allow for Expr parsing to follow proper precedence rules.  <pre>   &lt;TMPL_VAR EXPR=&quot;1 + 2 * 3&quot;&gt;
   Properly prints 7.
    </pre> </li> <li>Uses all of the caching and opcode tree optimizations provided by Template::Alloy and Template::Alloy::XS.</li> <li>Alloy does not provide the query method from HTML::Template. This is because parsing of the document is delayed until the output method is called, and because Alloy supports TT style chained variables which often are not resolvable until run time.</li>
</ul> <h2>UNSUPPORTED HT CONFIGURATION</h2>
<dl> 
<dt>die_on_bad_params</dt> 
<dd>Alloy does not resolve variables until the template is output.</dd> 
<dt>force_untaint</dt> 
 
<dt>strict</dt> 
<dd>Alloy is strict on parsing HT documents.</dd> 
<dt>shared_cache, double_cache</dt> 
<dd>Alloy doesn't have shared caching. Yet.</dd> 
<dt>search_path_on_include</dt> 
<dd>Alloy will check the full path array on each include.</dd> 
<dt>debug items</dt> 
<dd>The HTML::Template style options are included here, but you can use the TT style DEBUG and DUMP directives to do introspection.</dd> 
<dt>max_includes</dt> 
<dd>Alloy uses TT's recursion protection.</dd> 
<dt>filter</dt> 
<dd>Alloy doesn't offer these.</dd>
</dl> <h2>ROLE METHODS</h2>
<dl> 
<dt>&quot;register_function&quot;</dt> 
<dd>Defines a new function for later use as text vmethod or top level function.</dd> 
<dt>&quot;clear_param&quot;</dt> 
<dd>Empties the parameter list.</dd> 
<dt>&quot;query&quot;</dt> 
<dd>Not supported.</dd> 
<dt>&quot;new_file&quot;</dt> 
<dd>Creates a new object that will process the passed file.  <pre>    $obj = Template::Alloy-&gt;new_file(&quot;my/file.hte&quot;);
    </pre> </dd> 
<dt>&quot;new_scalar_ref&quot;</dt> 
<dd>Creates a new object that will process the passed scalar ref.  <pre>    $obj = Template::Alloy-&gt;new_scalar_ref(\&quot;some template text&quot;);
    </pre> </dd> 
<dt>&quot;new_array_ref&quot;</dt> 
<dd>New object that will process the passed array (each item represents a line).  <pre>    $obj = Template::Alloy-&gt;new_array_ref(\@array);
    </pre> </dd> 
<dt>&quot;new_filehandle&quot;</dt> 
<dd> <pre>    $obj = Template::Alloy-&gt;new_filehandle(\*FH);
    </pre> </dd> 
<dt>&quot;parse_tree_hte&quot;</dt> 
<dd>Called by parse_tree when syntax is set to ht or hte. Parses for tags HTML::Template style.</dd> 
<dt>&quot;param&quot;</dt> 
<dd>See Template::Alloy.</dd> 
<dt>&quot;output&quot;</dt> 
<dd>See Template::Alloy.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
