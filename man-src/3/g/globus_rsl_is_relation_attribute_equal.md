---

title: "globus_rsl_is_relation_attribute_equal(3)"
name: "globus_rsl_is_relation_attribute_equal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rsl_is_relation_attribute_equal/"
description: "globus_rsl_predicates – RSL Predicates"
---

<p>globus_rsl_predicates – RSL Predicates</p>
<p> <br/> - RSL Predicates.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_rsl_is_relation (globus_rsl_t *ast) RSL relation test. int globus_rsl_is_boolean (globus_rsl_t *ast) RSL boolean test. int globus_rsl_is_relation_eq (globus_rsl_t *ast) RSL equality operation test. int globus_rsl_is_relation_lessthan (globus_rsl_t *ast) RSL less than operation test. int globus_rsl_is_relation_attribute_equal (globus_rsl_t *ast, char *attribute) RSL attribute name test. int globus_rsl_is_boolean_and (globus_rsl_t *ast) RSL boolean and test. int globus_rsl_is_boolean_or (globus_rsl_t *ast) RSL boolean or test. int globus_rsl_is_boolean_multi (globus_rsl_t *ast) RSL boolean multi test. int globus_rsl_value_is_literal (globus_rsl_value_t *ast) RSL literal string test. int globus_rsl_value_is_sequence (globus_rsl_value_t *ast) RSL value sequence test. int globus_rsl_value_is_variable (globus_rsl_value_t *ast) RSL value variable test. int globus_rsl_value_is_concatenation (globus_rsl_value_t *ast) RSL value concatenation test.</p><h2>Detailed Description</h2>
<p>RSL Predicates.</p>
<p>The functions in this group return boolean values indicating whether an RSL syntax tree is of a particular type.</p> <h2>Function Documentation</h2> <h3>int globus_rsl_is_boolean (globus_rsl_t * ast)</h3>
<p>RSL boolean test. The <b>globus_rsl_is_boolean()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a boolean composition of other RSL parse trees. The syntactically understood boolean compositions are &quot;&amp;&quot; (conjunction), &quot;|&quot; (disjunction), and &quot;+&quot; (multi-request). Some bexamples of RSL booleans are</p>

<pre>&amp; ( &quot;queue&quot; = &quot;debug&quot;) ( &quot;max_time&quot; = &quot;10000&quot;)
| (&quot;count&quot; = &quot;1&quot;)(&quot;count&quot; = &quot;10&quot;)
+ ( &amp;(&quot;executable&quot; = &quot;1.exe&quot;) ) ( &amp; (&quot;executable&quot; = &quot;2.exe&quot; )</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_boolean()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a boolean composition; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_boolean_and (globus_rsl_t * ast)</h3>
<p>RSL boolean and test. The <b>globus_rsl_is_boolean_and()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a boolean &quot;and&quot; composition of RSL trees.</p>

<p>An example of a boolean and relation is</p>

<pre>&amp; ( &quot;queue&quot; = &quot;debug&quot; ) ( &quot;executable&quot; = &quot;a.out&quot; )
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_boolean_and()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a boolean and of RSL parse trees; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_boolean_multi (globus_rsl_t * ast)</h3>
<p>RSL boolean multi test. The <b>globus_rsl_is_boolean_multi()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a boolean &quot;multi-request&quot; composition of RSL trees.</p>

<p>An example of a boolean multie-request relation is</p>

<pre>+ ( &amp;( &quot;executable&quot; = &quot;exe.1&quot;) ( &quot;count&quot; = &quot;2&quot; ) )
  ( &amp;( &quot;executable&quot; =&quot; exe.2&quot;) ( &quot;count&quot; = &quot;2&quot; ) )
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_boolean_multi()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a boolean multi-request of RSL parse trees; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_boolean_or (globus_rsl_t * ast)</h3>
<p>RSL boolean or test. The <b>globus_rsl_is_boolean_or()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a boolean &quot;or&quot; composition of RSL trees.</p>

<p>An example of a boolean or relation is</p>

<pre>| ( &quot;count&quot; = &quot;2&quot; ) ( &quot;count&quot; = &quot;4&quot; )
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_boolean_or()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a boolean and of RSL parse trees; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_relation (globus_rsl_t * ast)</h3>
<p>RSL relation test. The <b>globus_rsl_is_relation()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a relation. The RSL syntax supports the following relation operations:</p>

<dl> 
<dt><b>= </b></dt> 
 
 
<dd>Equal  </dd> 
<dt><b>!= </b></dt> 
 
 
<dd>Not Equal  </dd> 
<dt><b>&gt; </b></dt> 
 
 
<dd>Greater Than  </dd> 
<dt><b>&gt;= </b></dt> 
 
 
<dd>Greater Than or Equal  </dd> 
<dt><b>&lt; </b></dt> 
 
 
<dd>Less Than  </dd> 
<dt><b>&lt;= </b></dt> 
 
 
<dd>Less Than or Equal  </dd> 
<dt><b>&lt;= </b></dt> 
 
 
<dd>Less Than or Equal  </dd>
</dl>
<p>Some examples of RSL relations are</p>

<pre>&quot;queue&quot; = &quot;debug&quot;
&quot;queue&quot; != &quot;slow&quot;
&quot;min_memory&quot; &gt; &quot;1000&quot;
&quot;max_wall_time&quot; &gt;= &quot;60&quot;
&quot;count &lt; &quot;10&quot;
&quot;host_count&quot; &lt;= &quot;5&quot;
</pre>
<p><b>Note</b></p>
<p>GRAM only supports equality relations.</p>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_relation()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a relation; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_relation_attribute_equal (globus_rsl_t * ast, char * attribute)</h3>
<p>RSL attribute name test. The <b>globus_rsl_is_relation_attribute_equal()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a relation with the attribute name which matches the string pointed to by the <i>attribute</i> parameter. This attribute name comparison is case-insensitive.</p>

<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.
<br/>
<i>attribute</i> Name of the attribute to test</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_relation_attribute_equal()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a relation and its attribute name matches the <i>attribute</i> parameter; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_relation_eq (globus_rsl_t * ast)</h3>
<p>RSL equality operation test. The <b>globus_rsl_is_relation_eq()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is an equality relation. An example of an equality relation is</p>

<pre>&quot;queue&quot; = &quot;debug&quot;
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_relation_eq()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is an equality relation; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_is_relation_lessthan (globus_rsl_t * ast)</h3>
<p>RSL less than operation test. The <b>globus_rsl_is_relation_lessthan()</b> function tests whether the the RSL pointed to by the <i>ast</i> parameter is a less-than relation. An example of a less-than relation is</p>

<pre>&quot;count&quot; = &quot;10&quot;
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL parse tree structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_is_relation_lessthan()</b> function returns GLOBUS_TRUE if the RSL parse tree pointed to by <i>ast</i> is a less-than relation; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_value_is_concatenation (globus_rsl_value_t * ast)</h3>
<p>RSL value concatenation test. The <b>globus_rsl_value_is_concatenation()</b> function tests whether the the RSL value pointed to by the <i>ast</i> parameter is a concatenation of RSL values. An example of an RSL value concatenation is</p>

<pre>$( &quot;GLOBUSRUN_GASS_URL&quot; ) # &quot;/input&quot;
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL value structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_is_concatenation()</b> function returns GLOBUS_TRUE if the RSL value pointed to by <i>ast</i> is a value concatenation; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_value_is_literal (globus_rsl_value_t * ast)</h3>
<p>RSL literal string test. The <b>globus_rsl_value_is_literal()</b> function tests whether the the RSL value pointed to by the <i>ast</i> parameter is a literal string value.</p>

<p>An example of a literal string is</p>

<pre>&quot;count&quot;
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL value structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_is_literal()</b> function returns GLOBUS_TRUE if the RSL value pointed to by <i>ast</i> is a literal string value; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_value_is_sequence (globus_rsl_value_t * ast)</h3>
<p>RSL value sequence test. The <b>globus_rsl_value_is_sequence()</b> function tests whether the the RSL value pointed to by the <i>ast</i> parameter is a sequence of RSL values. An example of a sequence of values is</p>

<pre>&quot;1&quot; &quot;2&quot; &quot;3&quot;
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL value structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_is_sequence()</b> function returns GLOBUS_TRUE if the RSL value pointed to by <i>ast</i> is a value sequnce; otherwise, it returns GLOBUS_FALSE.</p> <h3>int globus_rsl_value_is_variable (globus_rsl_value_t * ast)</h3>
<p>RSL value variable test. The <b>globus_rsl_value_is_variable()</b> function tests whether the the RSL value pointed to by the <i>ast</i> parameter is a variable reference. RSL values. An example of a variable reference is</p>

<pre>$( &quot;GLOBUSRUN_GASS_URL&quot; )
</pre>
<p><b>Parameters</b></p>
<p><i>ast</i> Pointer to an RSL value structure.</p>
<p><b>Returns</b></p>
<p>The <b>globus_rsl_value_is_sequence()</b> function returns GLOBUS_TRUE if the RSL value pointed to by <i>ast</i> is a value sequnce; otherwise, it returns GLOBUS_FALSE.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
