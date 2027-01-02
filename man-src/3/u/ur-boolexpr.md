---
title: "UR::BoolExpr(3)"
name: "ur-boolexpr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-boolexpr/"
description: "UR::BoolExpr – a \"where clause\" for objects"
---

<p>UR::BoolExpr – a &quot;where clause&quot; for objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $o = Acme::Employee-&gt;create(
        ssn =&gt; '123-45-6789',
        name =&gt; 'Pat Jones',
        status =&gt; 'active',
        start_date =&gt; UR::Context-&gt;current-&gt;now,
        payroll_category =&gt; 'hourly',
        boss =&gt; $other_employee,
    );
    my $bx = Acme::Employee-&gt;define_boolexpr(
        'payroll_category'                  =&gt; 'hourly',
        'status'                            =&gt; ['active','terminated'],
        'name like'                         =&gt; '%Jones',
        'ssn matches'                       =&gt; '\d{3}-\d{2}-\d{4}',
        'start_date between'                =&gt; ['2009-01-01','2009-02-01'],
        'boss.name in'                      =&gt; ['Cletus Titus', 'Mitzy Mayhem'],
    );
    $bx-&gt;evaluate($o); # true
    $bx-&gt;specifies_value_for('payroll_category') # true
    $bx-&gt;value_for('payroll_cagtegory') # 'hourly'
    $o-&gt;payroll_category('salary');
    $bx-&gt;evaluate($o); # false
    # these could take either a boolean expression, or a list of params
    # from which it will generate one on-the-fly
    my $set     = Acme::Employee-&gt;define_set($bx);  # same as listing all of the params
    my @matches = Acme::Employee-&gt;get($bx);         # same as above, but returns the members
    my $bx2 = $bx-&gt;reframe('boss');
    #'employees.payroll_category'            =&gt; 'hourly',
    #'employees.status'                      =&gt; ['active','terminated'],
    #'employees.name like'                   =&gt; '%Jones',
    #'employees.ssn matches'                 =&gt; '\d{3}-\d{2}-\d{4}',
    #'employees.start_date between'          =&gt; ['2009-01-01','2009-02-01'],
    #'name in'                               =&gt; ['Cletus Titus', 'Mitzy Mayhem'],
    my $bx3 = $bx-&gt;flatten();
    # any indirection in the params takes the form a.b.c at the lowest level
    # also 'payroll_category' might become 'pay_history.category', and 'pay_history.is_current' =&gt; 1 is added to the list
    # if this parameter has that as a custom filter</code></pre><h2>DESCRIPTION</h2>
<p>A UR::BoolExpr object captures a set of match criteria for some class of object.</p>
<p>Calls to <b>get()</b>, <b>create()</b>, and <b>define_set()</b> all use this internally to objectify their parameters. If given a boolean expression object directly they will use it. Otherwise they will construct one from the parameters given.</p>
<p>They have a 1:1 correspondence within the WHERE clause in an SQL statement where RDBMS persistence is used. They also imply the FROM clause in these cases, since the query properties control which joins must be included to return the matching object set.</p> <h2>REFLECTION</h2>
<p>The data used to create the boolean expression can be re-extracted:</p>

<pre>    my $c = $r-&gt;subject_class_name;
    # $c eq &quot;GSC::Clone&quot;
    my @p = $r-&gt;params_list;
    # @p = four items
    my %p = $r-&gt;params_list;
    # %p = two key value pairs
</pre> <h2>TEMPLATE SUBCLASSES</h2>
<p>The template behind the expression can be of type ::Or, ::And or ::PropertyComparison. These classes handle all of the operating logic for the expressions.</p>
<p>Each of those classes incapsulates 0..n of the next type in the list. All templates simplify to this level. See UR::BoolExpr::Template for details.</p> <h2>CONSTRUCTOR</h2>
<pre>  my $bx = UR::BoolExpr-&gt;resolve('Some::Class', property_1 =&gt; 'value_1', ... property_n =&gt; 'value_n');
  my $bx1 = Some::Class-&gt;define_boolexpr(property_1 =&gt; value_1, ... property_n =&gt; 'value_n');
  my $bx2 = Some::Class-&gt;define_boolexpr('property_1 &gt;' =&gt; 12345);
  my $bx3 = UR::BoolExpr-&gt;resolve_for_string(
                'Some::Class',
                'property_1 = value_1 and ( property_2 &lt; value_2 or property_3 = value_3 )',
            );
</pre>

<p>Returns a UR::BoolExpr object that can be used to perform tests on the given class and properties. The default comparison for each property is equality. The third example shows using greater-than operator for property_1. The last example shows constructing a UR::BoolExpr from a string containing properties, operators and values joined with 'and' and 'or', with parentheses indicating precedence.</p>
<p>resolve_for_string() can parse simple and complicated expressions. A simple expression is a property name followed by an operator followed by a value. The property name can be a series of properties joined by dots (.) to indicate traversal of multiple layers of indirect properties. Values that include spaces, characters that look like operators, commas, or other special characters should be enclosed in quotes.</p>
<p>The parser understands all the same operators the underlying resolve() method understands: =, &lt;, &gt;, &lt;=, &gt;=, &quot;like&quot;, &quot;between&quot; and &quot;in&quot;. Operators may be prefixed by a bang (!) or the word &quot;not&quot; to negate the operator. The &quot;like&quot; operator understands the SQL wildcards % and _. Values for the &quot;between&quot; operator should be separated by a minus (-). Values for the &quot;in&quot; operator should begin with a left bracket, end with a right bracket, and have commas between them. For example: <br/> name_property in [Bob,Fred,Joe]</p>
<p>Simple expressions may be joined together with the words &quot;and&quot; and &quot;or&quot; to form a more complicated expression. &quot;and&quot; has higher precedence than &quot;or&quot;, and parentheses can surround sub-expressions to indicate the requested precedence. For example: <br/> ((prop1 = foo or prop2 = 1) and (prop2 &gt; 10 or prop3 like 'Yo%')) or prop4 in [1,2,3]</p>
<p>In general, whitespace is insignificant. The strings &quot;prop1 = 1&quot; is parsed the same as &quot;prop1=1&quot;. Spaces inside quoted value strings are preserved. For backward compatibility with the deprecated string parser, bare words that appear after the operators =,&lt;,&gt;,&lt;= and &gt;= which are separated by one or more spaces is treated as if it had quotes around the list of words starting with the first character of the first word and ending with the last character of the last word, meaning that spaces at the start and end of the list are trimmed.</p>
<p>Specific ordering may be requested by putting an &quot;order by&quot; clause at the end, and is the same as using a -order argument to <b>resolve()</b>: <br/> score &gt; 10 order by name,score.</p>
<p>Likewise, grouping and Set construction is indicated with a &quot;group by&quot; clause: <br/> score &gt; 10 group by color</p> <h2>METHODS</h2>
<dl> 
<dt>evaluate</dt> 
<dd> <pre>    $bx-&gt;evaluate($object)
    </pre> <p>Returns true if the given object satisfies the BoolExpr</p> </dd> 
<dt>template_and_values</dt> 
<dd> <pre>  ($template, @values) = $bx-&gt;template_and_values();
    </pre> <p>Returns the UR::BoolExpr::Template and list of the values for the given BoolExpr</p> </dd> 
<dt>is_subset_of</dt> 
<dd> <pre>  $bx-&gt;is_subset_of($other_bx)
    </pre> <p>Returns true if the set of objects that matches this BoolExpr is a subset of the set of objects that matches $other_bx. In practice this means:</p>  <pre>  * The subject class of $bx isa the subject class of $other_bx
  * all the properties from $bx also appear in $other_bx
  * the operators and values for $bx's properties match $other_bx
    </pre> </dd> 
<dt>values</dt> 
<dd> <pre>  @values = $bx-&gt;values
    </pre> <p>Return a list of the values from $bx. The values will be in the same order the BoolExpr was created from</p> </dd> 
<dt>value_for_id</dt> 
<dd> <pre>  $id = $bx-&gt;value_for_id
    </pre> <p>If $bx's properties include all the ID properties of its subject class, &quot;value_for_id&quot; returns that value. Otherwise, it returns the empty list. If the subject class has more than one ID property, this returns the value of the composite ID.</p> </dd> 
<dt>specifies_value_for</dt> 
<dd> <pre>  $bx-&gt;specifies_value_for('property_name');
    </pre> <p>Returns true if the filter list of $bx includes the given property name</p> </dd> 
<dt>value_for</dt> 
<dd> <pre>  my $value = $bx-&gt;value_for('property_name');
    </pre> <p>Return the value for the given property</p> </dd> 
<dt>operator_for</dt> 
<dd> <pre>  my $operator = $bx-&gt;operator_for('property_name');
    </pre> <p>Return a string for the operator of the given property. A value of '' (the empty string) means equality (&quot;=&quot;). Other possible values include '&lt;', '&gt;', '&lt;=', '&gt;=', 'between', 'true', 'false', 'in', 'not &lt;', 'not &gt;', etc.</p> </dd> 
<dt>normalize</dt> 
<dd> <pre>    $bx2 = $bx-&gt;normalize;
    </pre> <p>A boolean expression can be changed in incidental ways and still be equivalent. This method converts the expression into a normalized form so that it can be compared to other normalized expressions without incidental differences affecting the comparison.</p> </dd> 
<dt>flatten</dt> 
<dd> <pre>    $bx2 = $bx-&gt;flatten();
    </pre> <p>Transforms a boolean expression into a functional equivalent where indirect properties are turned into property chains.</p> <p>For instance, in a class with</p>  <pre>    a =&gt; { is =&gt; &quot;A&quot;, id_by =&gt; &quot;a_id&quot; },
    b =&gt; { via =&gt; &quot;a&quot;, to =&gt; &quot;bb&quot; },
    c =&gt; { via =&gt; &quot;b&quot;, to =&gt; &quot;cc&quot; },
    </pre> <p>An expression of:</p>  <pre>    c =&gt; 1234
    </pre> <p>Becomes:</p>  <pre>    a.bb.cc =&gt; 1234
    </pre> <p>In cases where one of the indirect properties includes a &quot;where&quot; clause, the flattened expression would have an additional value for each element:</p>  <pre>    a =&gt; { is =&gt; &quot;A&quot;, id_by =&gt; &quot;a_id&quot; },
    b =&gt; { via =&gt; &quot;a&quot;, to =&gt; &quot;bb&quot; },
    c =&gt; { via =&gt; &quot;b&quot;, where [&quot;xx&quot; =&gt; 5678], to =&gt; &quot;cc&quot; },
    </pre> <p>An expression of:</p>  <pre>    c =&gt; 1234
    </pre> <p>Becomes:</p>  <pre>    a.bb.cc =&gt; 1234
    a.bb.xx =&gt; 5678
    </pre> </dd> 
<dt>reframe</dt> 
<dd> <pre>    $bx  = Acme::Order-&gt;define_boolexpr(status =&gt; 'active');
    $bx2 = $bx-&gt;reframe('customer');
    </pre> <p>The above will turn a query for orders which are active into a query for customers with active orders, presuming an Acme::Order has a property called &quot;customer&quot; with a defined relationship to another class.</p> </dd>
</dl> <h2>INTERNAL STRUCTURE</h2>
<p>A boolean expression (or &quot;rule&quot;) has an &quot;id&quot;, which completely describes the rule in stringified form, and a method called evaluate($o) which tests the rule on a given object.</p>
<p>The id is composed of two parts: - A template_id. - A value_id.</p>
<p>Nearly all real work delegates to the template to avoid duplication of cached details.</p>
<p>The template_id embeds several other properties, for which the rule delegates to it: - subject_class_name, objects of which the rule can be applied-to - subclass_name, the subclass of rule (property comparison, and, or &quot;or&quot;) - the body of the rule either key-op-val, or a list of other rules</p>
<p>For example, the rule GSC::Clone name=x,chromosome&gt;y: - the template_id embeds: <br/> subject_class_name = GSC::Clone <br/> subclass_name = UR::BoolExpr::And <br/> and the key-op pairs in sorted order: &quot;chromosome&gt;,name=&quot; - the value_id embeds the x,y values in a special format</p> <h2>EXAMPLES</h2>
<p>my $bool = $x-&gt;evaluate($obj);</p>
<p>my $t = GSC::Clone-&gt;template_for_params( <br/> &quot;status =&quot;, <br/> &quot;chromosome []&quot;, <br/> &quot;clone_name like&quot;, <br/> &quot;clone_size between&quot; );</p>
<p>my @results = $t-&gt;get_matching_objects( <br/> &quot;active&quot;, <br/> [2,4,7], <br/> &quot;Foo%&quot;, <br/> [100000,200000] );</p>
<p>my $r = $t-&gt;get_rule($v1,$v2,$v3);</p>
<p>my $t = $r-&gt;template;</p>
<p>my @results = $t-&gt;get_matching_objects($v1,$v2,$v3); my @results = $r-&gt;<b>get_matching_objects()</b>;</p>
<p>@r = $r-&gt;<b>underlying_rules()</b>; for (@r) { <br/> print $r-&gt;evaluate($c1); }</p>
<p>my $rt = $r-&gt;<b>template()</b>; my @rt = $rt-&gt;<b>get_underlying_rule_templates()</b>;</p>
<p>$r = $rt-&gt;get_rule_for_values(@v);</p>
<p>$r = UR::BoolExpr-&gt;resolve_for_string( <br/> 'My::Class', <br/> 'name=Bob and (score=10 or score &lt; 5)', <br/> );</p> <h2>SEE ALSO</h2>
<p><b>UR</b>(3), <b>UR::Object</b>(3), <b>UR::Object::Set</b>(3), <b>UR::BoolExpr::Template</b>(3)</p>
