---
title: "overload(3)"
name: "overload"
section: "3"
letter: "o"
url: "/docs/linux/man/3-overload/"
description: "overload – Package for overloading Perl operations"
---

<p>overload – Package for overloading Perl operations</p> <h2>SYNOPSIS</h2>
<pre><code>    package SomeThing;
    use overload
        '+' =&gt; \&amp;myadd,
        '-' =&gt; \&amp;mysub;
        # etc
    ...
    package main;
    $a = SomeThing-&gt;new( 57 );
    $b = 5 + $a;
    ...
    if (overload::Overloaded $b) {...}
    ...
    $strval = overload::StrVal $b;</code></pre><h2>DESCRIPTION</h2>
<p>This pragma allows overloading of Perl's operators for a class. To overload built-in functions, see &quot;Overriding Built-in Functions&quot; in perlsub instead.</p> <h3>Fundamentals</h3>
<p><i>Declaration</i></p>
<p>Arguments of the &quot;use overload&quot; directive are (key, value) pairs. For the full set of legal keys, see &quot;Overloadable Operations&quot; below.</p>
<p>Operator implementations (the values) can be subroutines, references to subroutines, or anonymous subroutines - in other words, anything legal inside a &quot;&amp;{ ... }&quot; call. Values specified as strings are interpreted as method names. Thus</p>

<pre>    package Number;
    use overload
        &quot;-&quot; =&gt; &quot;minus&quot;,
        &quot;*=&quot; =&gt; \&amp;muas,
        '&quot;&quot;' =&gt; sub { ...; };
</pre>
<p>declares that subtraction is to be implemented by method minus() in the class &quot;Number&quot; (or one of its base classes), and that the function Number::muas() is to be used for the assignment form of multiplication, &quot;*=&quot;. It also defines an anonymous subroutine to implement stringification: this is called whenever an object blessed into the package &quot;Number&quot; is used in a string context (this subroutine might, for example, return the number as a Roman numeral).</p>
<p><i>Calling Conventions and Magic Autogeneration</i></p>
<p>The following sample implementation of minus() (which assumes that &quot;Number&quot; objects are simply blessed references to scalars) illustrates the calling conventions:</p>

<pre>    package Number;
    sub minus {
        my ($self, $other, $swap) = @_;
        my $result = $$self - $other;         # *
        $result = -$result if $swap;
        ref $result ? $result : bless \$result;
    }
    # * may recurse once - see table below
</pre>
<p>Three arguments are passed to all subroutines specified in the &quot;use overload&quot; directive (with exceptions - see below, particularly &quot;nomethod&quot;).</p>
<p>The first of these is the operand providing the overloaded operator implementation - in this case, the object whose minus() method is being called.</p>
<p>The second argument is the other operand, or &quot;undef&quot; in the case of a unary operator.</p>
<p>The third argument is set to TRUE if (and only if) the two operands have been swapped. Perl may do this to ensure that the first argument ($self) is an object implementing the overloaded operation, in line with general object calling conventions. For example, if $x and $y are &quot;Number&quot;s:</p>

<pre>    operation   |   generates a call to
    ============|======================
    $x - $y     |   minus($x, $y, '')
    $x - 7      |   minus($x, 7, '')
    7 - $x      |   minus($x, 7, 1)
</pre>
<p>Perl may also use minus() to implement other operators which have not been specified in the &quot;use overload&quot; directive, according to the rules for &quot;Magic Autogeneration&quot; described later. For example, the &quot;use overload&quot; above declared no subroutine for any of the operators &quot;--&quot;, &quot;neg&quot; (the overload key for unary minus), or &quot;-=&quot;. Thus</p>

<pre>    operation   |   generates a call to
    ============|======================
    -$x         |   minus($x, 0, 1)
    $x--        |   minus($x, 1, undef)
    $x -= 3     |   minus($x, 3, undef)
</pre>
<p>Note the &quot;undef&quot;s: where autogeneration results in the method for a standard operator which does not change either of its operands, such as &quot;-&quot;, being used to implement an operator which changes the operand (&quot;mutators&quot;: here, &quot;--&quot; and &quot;-=&quot;), Perl passes undef as the third argument. This still evaluates as FALSE, consistent with the fact that the operands have not been swapped, but gives the subroutine a chance to alter its behaviour in these cases.</p>
<p>In all the above examples, minus() is required only to return the result of the subtraction: Perl takes care of the assignment to $x. In fact, such methods should <i>not</i> modify their operands, even if &quot;undef&quot; is passed as the third argument (see &quot;Overloadable Operations&quot;).</p>
<p>The same is not true of implementations of &quot;++&quot; and &quot;--&quot;: these are expected to modify their operand. An appropriate implementation of &quot;--&quot; might look like</p>

<pre>    use overload '--' =&gt; &quot;decr&quot;,
        # ...
    sub decr { --${$_[0]}; }
</pre>
<p>If the &quot;bitwise&quot; feature is enabled (see feature), a fifth TRUE argument is passed to subroutines handling &quot;&amp;&quot;, &quot;|&quot;, &quot;^&quot; and &quot;~&quot;. This indicates that the caller is expecting numeric behaviour. The fourth argument will be &quot;undef&quot;, as that position ($_[3]) is reserved for use by &quot;nomethod&quot;.</p>
<p><i>Mathemagic, Mutators, and Copy Constructors</i></p>
<p>The term 'mathemagic' describes the overloaded implementation of mathematical operators. Mathemagical operations raise an issue. Consider the code:</p>

<pre>    $a = $b;
    --$a;
</pre>
<p>If $a and $b are scalars then after these statements</p>

<pre>    $a == $b - 1
</pre>
<p>An object, however, is a reference to blessed data, so if $a and $b are objects then the assignment &quot;$a = $b&quot; copies only the reference, leaving $a and $b referring to the same object data. One might therefore expect the operation &quot;--$a&quot; to decrement $b as well as $a. However, this would not be consistent with how we expect the mathematical operators to work.</p>
<p>Perl resolves this dilemma by transparently calling a copy constructor before calling a method defined to implement a mutator (&quot;--&quot;, &quot;+=&quot;, and so on.). In the above example, when Perl reaches the decrement statement, it makes a copy of the object data in $a and assigns to $a a reference to the copied data. Only then does it call decr(), which alters the copied data, leaving $b unchanged. Thus the object metaphor is preserved as far as possible, while mathemagical operations still work according to the arithmetic metaphor.</p>
<p>Note: the preceding paragraph describes what happens when Perl autogenerates the copy constructor for an object based on a scalar. For other cases, see &quot;Copy Constructor&quot;.</p> <h3>Overloadable Operations</h3>
<p>The complete list of keys that can be specified in the &quot;use overload&quot; directive are given, separated by spaces, in the values of the hash %overload::ops:</p>

<pre>    with_assign         =&gt; '+ - * / % ** &lt;&lt; &gt;&gt; x .',
    assign              =&gt; '+= -= *= /= %= **= &lt;&lt;= &gt;&gt;= x= .=',
    num_comparison      =&gt; '&lt; &lt;= &gt; &gt;= == !=',
    '3way_comparison'   =&gt; '&lt;=&gt; cmp',
    str_comparison      =&gt; 'lt le gt ge eq ne',
    binary              =&gt; '&amp; &amp;= | |= ^ ^= &amp;. &amp;.= |. |.= ^. ^.=',
    unary               =&gt; 'neg ! ~ ~.',
    mutators            =&gt; '++ --',
    func                =&gt; 'atan2 cos sin exp abs log sqrt int',
    conversion          =&gt; 'bool &quot;&quot; 0+ qr',
    iterators           =&gt; '&lt;&gt;',
    filetest            =&gt; '-X',
    dereferencing       =&gt; '${} @{} %{} &amp;{} *{}',
    matching            =&gt; '~~',
    special             =&gt; 'nomethod fallback =',
</pre>
<p>Most of the overloadable operators map one-to-one to these keys. Exceptions, including additional overloadable operations not apparent from this hash, are included in the notes which follow. This list is subject to growth over time.</p>
<p>A warning is issued if an attempt is made to register an operator not found above.</p>
<ul> <li>&quot;not&quot; <p>The operator &quot;not&quot; is not a valid key for &quot;use overload&quot;. However, if the operator &quot;!&quot; is overloaded then the same implementation will be used for &quot;not&quot; (since the two operators differ only in precedence).</p> </li> <li>&quot;neg&quot; <p>The key &quot;neg&quot; is used for unary minus to disambiguate it from binary &quot;-&quot;.</p> </li> <li>&quot;++&quot;, &quot;--&quot; <p>Assuming they are to behave analogously to Perl's &quot;++&quot; and &quot;--&quot;, overloaded implementations of these operators are required to mutate their operands.</p> <p>No distinction is made between prefix and postfix forms of the increment and decrement operators: these differ only in the point at which Perl calls the associated subroutine when evaluating an expression.</p> </li> <li><i>Assignments</i>  <pre>    +=  -=  *=  /=  %=  **=  &lt;&lt;=  &gt;&gt;=  x=  .=
    &amp;=  |=  ^=  &amp;.=  |.=  ^.=
    </pre> <p>Simple assignment is not overloadable (the '=' key is used for the &quot;Copy Constructor&quot;). Perl does have a way to make assignments to an object do whatever you want, but this involves using <b>tie()</b>, not overload - see &quot;tie&quot; in perlfunc and the &quot;COOKBOOK&quot; examples below.</p> <p>The subroutine for the assignment variant of an operator is required only to return the result of the operation. It is permitted to change the value of its operand (this is safe because Perl calls the copy constructor first), but this is optional since Perl assigns the returned value to the left-hand operand anyway.</p> <p>An object that overloads an assignment operator does so only in respect of assignments to that object. In other words, Perl never calls the corresponding methods with the third argument (the &quot;swap&quot; argument) set to TRUE. For example, the operation</p>  <pre>    $a *= $b
    </pre> <p>cannot lead to $b's implementation of &quot;*=&quot; being called, even if $a is a scalar. (It can, however, generate a call to $b's method for &quot;*&quot;).</p> </li> <li><i>Non-mutators with a mutator variant</i>  <pre>     +  -  *  /  %  **  &lt;&lt;  &gt;&gt;  x  .
     &amp;  |  ^  &amp;.  |.  ^.
    </pre> <p>As described above, Perl may call methods for operators like &quot;+&quot; and &quot;&amp;&quot; in the course of implementing missing operations like &quot;++&quot;, &quot;+=&quot;, and &quot;&amp;=&quot;. While these methods may detect this usage by testing the definedness of the third argument, they should in all cases avoid changing their operands. This is because Perl does not call the copy constructor before invoking these methods.</p> </li> <li>&quot;int&quot; <p>Traditionally, the Perl function &quot;int&quot; rounds to 0 (see &quot;int&quot; in perlfunc), and so for floating-point-like types one should follow the same semantic.</p> </li> <li><i>String, numeric, boolean, and regexp conversions</i>  <pre>    &quot;&quot;  0+  bool
    </pre> <p>These conversions are invoked according to context as necessary. For example, the subroutine for '&quot;&quot;' (stringify) may be used where the overloaded object is passed as an argument to &quot;print&quot;, and that for 'bool' where it is tested in the condition of a flow control statement (like &quot;while&quot;) or the ternary &quot;?:&quot; operation.</p> <p>Of course, in contexts like, for example, &quot;$obj + 1&quot;, Perl will invoke $obj's implementation of &quot;+&quot; rather than (in this example) converting $obj to a number using the numify method '0+' (an exception to this is when no method has been provided for '+' and &quot;fallback&quot; is set to TRUE).</p> <p>The subroutines for '&quot;&quot;', '0+', and 'bool' can return any arbitrary Perl value. If the corresponding operation for this value is overloaded too, the operation will be called again with this value.</p> <p>As a special case if the overload returns the object itself then it will be used directly. An overloaded conversion returning the object is probably a bug, because you're likely to get something that looks like &quot;YourPackage=HASH(0x8172b34)&quot;.</p>  <pre>    qr
    </pre> <p>The subroutine for 'qr' is used wherever the object is interpolated into or used as a regexp, including when it appears on the RHS of a &quot;=~&quot; or &quot;!~&quot; operator.</p> <p>&quot;qr&quot; must return a compiled regexp, or a ref to a compiled regexp (such as &quot;qr//&quot; returns), and any further overloading on the return value will be ignored.</p> </li> <li><i>Iteration</i> <p>If &quot;&lt;&gt;&quot; is overloaded then the same implementation is used for both the <i>read-filehandle</i> syntax &quot;&lt;$var&gt;&quot; and <i>globbing</i> syntax &quot;&lt;${var}&gt;&quot;.</p> </li> <li><i>File tests</i> <p>The key '-X' is used to specify a subroutine to handle all the filetest operators (&quot;-f&quot;, &quot;-x&quot;, and so on: see &quot;-X&quot; in perlfunc for the full list); it is not possible to overload any filetest operator individually. To distinguish them, the letter following the '-' is passed as the second argument (that is, in the slot that for binary operators is used to pass the second operand).</p> <p>Calling an overloaded filetest operator does not affect the stat value associated with the special filehandle &quot;_&quot;. It still refers to the result of the last &quot;stat&quot;, &quot;lstat&quot; or unoverloaded filetest.</p> <p>This overload was introduced in Perl 5.12.</p> </li> <li><i>Matching</i> <p>The key &quot;~~&quot; allows you to override the smart matching logic used by the &quot;~~&quot; operator and the switch construct (&quot;given&quot;/&quot;when&quot;). See &quot;Switch Statements&quot; in perlsyn and feature.</p> <p>Unusually, the overloaded implementation of the smart match operator does not get full control of the smart match behaviour. In particular, in the following code:</p>  <pre>    package Foo;
    use overload '~~' =&gt; 'match';
    my $obj =  Foo-&gt;new();
    $obj ~~ [ 1,2,3 ];
    </pre> <p>the smart match does <i>not</i> invoke the method call like this:</p>  <pre>    $obj-&gt;match([1,2,3],0);
    </pre> <p>rather, the smart match distributive rule takes precedence, so $obj is smart matched against each array element in turn until a match is found, so you may see between one and three of these calls instead:</p>  <pre>    $obj-&gt;match(1,0);
    $obj-&gt;match(2,0);
    $obj-&gt;match(3,0);
    </pre> <p>Consult the match table in &quot;Smartmatch Operator&quot; in perlop for details of when overloading is invoked.</p> </li> <li><i>Dereferencing</i>  <pre>    ${}  @{}  %{}  &amp;{}  *{}
    </pre> <p>If these operators are not explicitly overloaded then they work in the normal way, yielding the underlying scalar, array, or whatever stores the object data (or the appropriate error message if the dereference operator doesn't match it). Defining a catch-all 'nomethod' (see below) makes no difference to this as the catch-all function will not be called to implement a missing dereference operator.</p> <p>If a dereference operator is overloaded then it must return a <i>reference</i> of the appropriate type (for example, the subroutine for key '${}' should return a reference to a scalar, not a scalar), or another object which overloads the operator: that is, the subroutine only determines what is dereferenced and the actual dereferencing is left to Perl. As a special case, if the subroutine returns the object itself then it will not be called again - avoiding infinite recursion.</p> </li> <li><i>Special</i>  <pre>    nomethod  fallback  =
    </pre> <p>See &quot;Special Keys for &quot;use overload&quot;&quot;.</p> </li>
</ul> <h3>Magic Autogeneration</h3>
<p>If a method for an operation is not found then Perl tries to autogenerate a substitute implementation from the operations that have been defined.</p>
<p>Note: the behaviour described in this section can be disabled by setting &quot;fallback&quot; to FALSE (see &quot;fallback&quot;).</p>
<p>In the following tables, numbers indicate priority. For example, the table below states that, if no implementation for '!' has been defined then Perl will implement it using 'bool' (that is, by inverting the value returned by the method for 'bool'); if boolean conversion is also unimplemented then Perl will use '0+' or, failing that, '&quot;&quot;'.</p>

<pre>    operator | can be autogenerated from
             |
             | 0+   &quot;&quot;   bool   .   x
    =========|==========================
       0+    |       1     2
       &quot;&quot;    |  1          2
       bool  |  1    2
       int   |  1    2     3
       !     |  2    3     1
       qr    |  2    1     3
       .     |  2    1     3
       x     |  2    1     3
       .=    |  3    2     4    1
       x=    |  3    2     4        1
       &lt;&gt;    |  2    1     3
       -X    |  2    1     3
</pre>
<p>Note: The iterator ('&lt;&gt;') and file test ('-X') operators work as normal: if the operand is not a blessed glob or IO reference then it is converted to a string (using the method for '&quot;&quot;', '0+', or 'bool') to be interpreted as a glob or filename.</p>

<pre>    operator | can be autogenerated from
             |
             |  &lt;   &lt;=&gt;   neg   -=    -
    =========|==========================
       neg   |                        1
       -=    |                        1
       --    |                   1    2
       abs   | a1    a2    b1        b2    [*]
       &lt;     |        1
       &lt;=    |        1
       &gt;     |        1
       &gt;=    |        1
       ==    |        1
       !=    |        1
    * one from [a1, a2] and one from [b1, b2]
</pre>
<p>Just as numeric comparisons can be autogenerated from the method for '&lt;=&gt;', string comparisons can be autogenerated from that for 'cmp':</p>

<pre>     operators          |  can be autogenerated from
    ====================|===========================
     lt gt le ge eq ne  |  cmp
</pre>
<p>Similarly, autogeneration for keys '+=' and '++' is analogous to '-=' and '--' above:</p>

<pre>    operator | can be autogenerated from
             |
             |  +=    +
    =========|==========================
        +=   |        1
        ++   |   1    2
</pre>
<p>And other assignment variations are analogous to '+=' and '-=' (and similar to '.=' and 'x=' above):</p>

<pre>              operator ||  *= /= %= **= &lt;&lt;= &gt;&gt;= &amp;= ^= |= &amp;.= ^.= |.=
    -------------------||-------------------------------------------
    autogenerated from ||  *  /  %  **  &lt;&lt;  &gt;&gt;  &amp;  ^  |  &amp;.  ^.  |.
</pre>
<p>Note also that the copy constructor (key '=') may be autogenerated, but only for objects based on scalars. See &quot;Copy Constructor&quot;.</p>
<p><i>Minimal Set of Overloaded Operations</i></p>
<p>Since some operations can be automatically generated from others, there is a minimal set of operations that need to be overloaded in order to have the complete set of overloaded operations at one's disposal. Of course, the autogenerated operations may not do exactly what the user expects. The minimal set is:</p>

<pre>    + - * / % ** &lt;&lt; &gt;&gt; x
    &lt;=&gt; cmp
    &amp; | ^ ~ &amp;. |. ^. ~.
    atan2 cos sin exp log sqrt int
    &quot;&quot; 0+ bool
    ~~
</pre>
<p>Of the conversions, only one of string, boolean or numeric is needed because each can be generated from either of the other two.</p> <h3>Special Keys for &quot;use overload&quot;</h3>
<p><i>&quot;nomethod&quot;</i><i></i></p>
<p>The 'nomethod' key is used to specify a catch-all function to be called for any operator that is not individually overloaded. The specified function will be passed four parameters. The first three arguments coincide with those that would have been passed to the corresponding method if it had been defined. The fourth argument is the &quot;use overload&quot; key for that missing method. If the &quot;bitwise&quot; feature is enabled (see feature), a fifth TRUE argument is passed to subroutines handling &quot;&amp;&quot;, &quot;|&quot;, &quot;^&quot; and &quot;~&quot; to indicate that the caller is expecting numeric behaviour.</p>
<p>For example, if $a is an object blessed into a package declaring</p>

<pre>    use overload 'nomethod' =&gt; 'catch_all', # ...
</pre>
<p>then the operation</p>

<pre>    3 + $a
</pre>
<p>could (unless a method is specifically declared for the key '+') result in a call</p>

<pre>    catch_all($a, 3, 1, '+')
</pre>
<p>See &quot;How Perl Chooses an Operator Implementation&quot;.</p>
<p><i>&quot;fallback&quot;</i><i></i></p>
<p>The value assigned to the key 'fallback' tells Perl how hard it should try to find an alternative way to implement a missing operator.</p>
<ul> <li>defined, but FALSE  <pre>    use overload &quot;fallback&quot; =&gt; 0, # ... ;
    </pre> <p>This disables &quot;Magic Autogeneration&quot;.</p> </li> <li>&quot;undef&quot; <p>In the default case where no value is explicitly assigned to &quot;fallback&quot;, magic autogeneration is enabled.</p> </li> <li>TRUE <p>The same as for &quot;undef&quot;, but if a missing operator cannot be autogenerated then, instead of issuing an error message, Perl is allowed to revert to what it would have done for that operator if there had been no &quot;use overload&quot; directive.</p> <p>Note: in most cases, particularly the &quot;Copy Constructor&quot;, this is unlikely to be appropriate behaviour.</p> </li>
</ul>
<p>See &quot;How Perl Chooses an Operator Implementation&quot;.</p>
<p><i>Copy Constructor</i></p>
<p>As mentioned above, this operation is called when a mutator is applied to a reference that shares its object with some other reference. For example, if $b is mathemagical, and '++' is overloaded with 'incr', and '=' is overloaded with 'clone', then the code</p>

<pre>    $a = $b;
    # ... (other code which does not modify $a or $b) ...
    ++$b;
</pre>
<p>would be executed in a manner equivalent to</p>

<pre>    $a = $b;
    # ...
    $b = $b-&gt;clone(undef, &quot;&quot;);
    $b-&gt;incr(undef, &quot;&quot;);
</pre>
<p>Note:</p>
<ul> <li>The subroutine for '=' does not overload the Perl assignment operator: it is used only to allow mutators to work as described here. (See &quot;Assignments&quot; above.)</li> <li>As for other operations, the subroutine implementing '=' is passed three arguments, though the last two are always &quot;undef&quot; and ''.</li> <li>The copy constructor is called only before a call to a function declared to implement a mutator, for example, if &quot;++$b;&quot; in the code above is effected via a method declared for key '++' (or 'nomethod', passed '++' as the fourth argument) or, by autogeneration, '+='. It is not called if the increment operation is effected by a call to the method for '+' since, in the equivalent code,  <pre>    $a = $b;
    $b = $b + 1;
    </pre> <p>the data referred to by $a is unchanged by the assignment to $b of a reference to new object data.</p> </li> <li>The copy constructor is not called if Perl determines that it is unnecessary because there is no other reference to the data being modified.</li> <li>If 'fallback' is undefined or TRUE then a copy constructor can be autogenerated, but only for objects based on scalars. In other cases it needs to be defined explicitly. Where an object's data is stored as, for example, an array of scalars, the following might be appropriate:  <pre>    use overload '=' =&gt; sub { bless [ @{$_[0]} ] },  # ...
    </pre> </li> <li>If 'fallback' is TRUE and no copy constructor is defined then, for objects not based on scalars, Perl may silently fall back on simple assignment - that is, assignment of the object reference. In effect, this disables the copy constructor mechanism since no new copy of the object data is created. This is almost certainly not what you want. (It is, however, consistent: for example, Perl's fallback for the &quot;++&quot; operator is to increment the reference itself.)</li>
</ul> <h3>How Perl Chooses an Operator Implementation</h3>
<p>Which is checked first, &quot;nomethod&quot; or &quot;fallback&quot;? If the two operands of an operator are of different types and both overload the operator, which implementation is used? The following are the precedence rules:</p>
<dl> 
<dt>1.</dt> 
<dd>If the first operand has declared a subroutine to overload the operator then use that implementation.</dd> 
<dt>2.</dt> 
<dd>Otherwise, if fallback is TRUE or undefined for the first operand then see if the rules for autogeneration allows another of its operators to be used instead.</dd> 
<dt>3.</dt> 
<dd>Unless the operator is an assignment (&quot;+=&quot;, &quot;-=&quot;, etc.), repeat step (1) in respect of the second operand.</dd> 
<dt>4.</dt> 
<dd>Repeat Step (2) in respect of the second operand.</dd> 
<dt>5.</dt> 
<dd>If the first operand has a &quot;nomethod&quot; method then use that.</dd> 
<dt>6.</dt> 
<dd>If the second operand has a &quot;nomethod&quot; method then use that.</dd> 
<dt>7.</dt> 
<dd>If &quot;fallback&quot; is TRUE for both operands then perform the usual operation for the operator, treating the operands as numbers, strings, or booleans as appropriate for the operator (see note).</dd> 
<dt>8.</dt> 
<dd>Nothing worked - die.</dd>
</dl>
<p>Where there is only one operand (or only one operand with overloading) the checks in respect of the other operand above are skipped.</p>
<p>There are exceptions to the above rules for dereference operations (which, if Step 1 fails, always fall back to the normal, built-in implementations - see Dereferencing), and for &quot;~~&quot; (which has its own set of rules - see &quot;Matching&quot; under &quot;Overloadable Operations&quot; above).</p>
<p>Note on Step 7: some operators have a different semantic depending on the type of their operands. As there is no way to instruct Perl to treat the operands as, e.g., numbers instead of strings, the result here may not be what you expect. See &quot;BUGS AND PITFALLS&quot;.</p> <h3>Losing Overloading</h3>
<p>The restriction for the comparison operation is that even if, for example, &quot;cmp&quot; should return a blessed reference, the autogenerated &quot;lt&quot; function will produce only a standard logical value based on the numerical value of the result of &quot;cmp&quot;. In particular, a working numeric conversion is needed in this case (possibly expressed in terms of other conversions).</p>
<p>Similarly, &quot;.=&quot; and &quot;x=&quot; operators lose their mathemagical properties if the string conversion substitution is applied.</p>
<p>When you <b>chop()</b> a mathemagical object it is promoted to a string and its mathemagical properties are lost. The same can happen with other operations as well.</p> <h3>Inheritance and Overloading</h3>
<p>Overloading respects inheritance via the @ISA hierarchy. Inheritance interacts with overloading in two ways.</p>
<dl> 
<dt>Method names in the &quot;use overload&quot; directive</dt> 
<dd>If &quot;value&quot; in  <pre>    use overload key =&gt; value;
    </pre> <p>is a string, it is interpreted as a method name - which may (in the usual way) be inherited from another class.</p> </dd> 
<dt>Overloading of an operation is inherited by derived classes</dt> 
<dd>Any class derived from an overloaded class is also overloaded and inherits its operator implementations. If the same operator is overloaded in more than one ancestor then the implementation is determined by the usual inheritance rules. <p>For example, if &quot;A&quot; inherits from &quot;B&quot; and &quot;C&quot; (in that order), &quot;B&quot; overloads &quot;+&quot; with &quot;\&amp;D::plus_sub&quot;, and &quot;C&quot; overloads &quot;+&quot; by &quot;plus_meth&quot;, then the subroutine &quot;D::plus_sub&quot; will be called to implement operation &quot;+&quot; for an object in package &quot;A&quot;.</p> </dd>
</dl>
<p>Note that in Perl version prior to 5.18 inheritance of the &quot;fallback&quot; key was not governed by the above rules. The value of &quot;fallback&quot; in the first overloaded ancestor was used. This was fixed in 5.18 to follow the usual rules of inheritance.</p> <h3>Run-time Overloading</h3>
<p>Since all &quot;use&quot; directives are executed at compile-time, the only way to change overloading during run-time is to</p>

<pre>    eval 'use overload &quot;+&quot; =&gt; \&amp;addmethod';
</pre>
<p>You can also use</p>

<pre>    eval 'no overload &quot;+&quot;, &quot;--&quot;, &quot;&lt;=&quot;';
</pre>
<p>though the use of these constructs during run-time is questionable.</p> <h3>Public Functions</h3>
<p>Package &quot;overload.pm&quot; provides the following public functions:</p>
<dl> 
<dt>overload::StrVal(arg)</dt> 
<dd>Gives the string value of &quot;arg&quot; as in the absence of stringify overloading. If you are using this to get the address of a reference (useful for checking if two references point to the same thing) then you may be better off using builtin::refaddr() or Scalar::Util::refaddr(), which are faster.</dd> 
<dt>overload::Overloaded(arg)</dt> 
<dd>Returns true if &quot;arg&quot; is subject to overloading of some operations.</dd> 
<dt>overload::Method(obj,op)</dt> 
<dd>Returns &quot;undef&quot; or a reference to the method that implements &quot;op&quot;. <p>Such a method always takes three arguments, which will be enforced if it is an XS method.</p> </dd>
</dl> <h3>Overloading Constants</h3>
<p>For some applications, the Perl parser mangles constants too much. It is possible to hook into this process via overload::constant() and overload::remove_constant() functions.</p>
<p>These functions take a hash as an argument. The recognized keys of this hash are:</p>
<dl> 
<dt>integer</dt> 
<dd>to overload integer constants,</dd> 
<dt>float</dt> 
<dd>to overload floating point constants,</dd> 
<dt>binary</dt> 
<dd>to overload octal and hexadecimal constants,</dd> 
<dt>q</dt> 
<dd>to overload &quot;q&quot;-quoted strings, constant pieces of &quot;qq&quot;- and &quot;qx&quot;-quoted strings and here-documents,</dd> 
<dt>qr</dt> 
<dd>to overload constant pieces of regular expressions.</dd>
</dl>
<p>The corresponding values are references to functions which take three arguments: the first one is the <i>initial</i> string form of the constant, the second one is how Perl interprets this constant, the third one is how the constant is used. Note that the initial string form does not contain string delimiters, and has backslashes in backslash-delimiter combinations stripped (thus the value of delimiter is not relevant for processing of this string). The return value of this function is how this constant is going to be interpreted by Perl. The third argument is undefined unless for overloaded &quot;q&quot;- and &quot;qr&quot;- constants, it is &quot;q&quot; in single-quote context (comes from strings, regular expressions, and single-quote HERE documents), it is &quot;tr&quot; for arguments of &quot;tr&quot;/&quot;y&quot; operators, it is &quot;s&quot; for right-hand side of &quot;s&quot;-operator, and it is &quot;qq&quot; otherwise.</p>
<p>Since an expression &quot;ab$cd,,&quot; is just a shortcut for 'ab' . $cd . ',,', it is expected that overloaded constant strings are equipped with reasonable overloaded catenation operator, otherwise absurd results will result. Similarly, negative numbers are considered as negations of positive constants.</p>
<p>Note that it is probably meaningless to call the functions <b>overload::constant()</b> and <b>overload::remove_constant()</b> from anywhere but <b>import()</b> and <b>unimport()</b> methods. From these methods they may be called as</p>

<pre>    sub import {
        shift;
        return unless @_;
        die &quot;unknown import: @_&quot; unless @_ == 1 and $_[0] eq ':constant';
        overload::constant integer =&gt; sub {Math::BigInt-&gt;new(shift)};
    }
</pre> <h2>IMPLEMENTATION</h2>
<p>What follows is subject to change RSN.</p>
<p>The table of methods for all operations is cached in magic for the symbol table hash for the package. The cache is invalidated during processing of &quot;use overload&quot;, &quot;no overload&quot;, new function definitions, and changes in @ISA.</p>
<p>(Every SVish thing has a magic queue, and magic is an entry in that queue. This is how a single variable may participate in multiple forms of magic simultaneously. For instance, environment variables regularly have two forms at once: their %ENV magic and their taint magic. However, the magic which implements overloading is applied to the stashes, which are rarely used directly, thus should not slow down Perl.)</p>
<p>If a package uses overload, it carries a special flag. This flag is also set when new functions are defined or @ISA is modified. There will be a slight speed penalty on the very first operation thereafter that supports overloading, while the overload tables are updated. If there is no overloading present, the flag is turned off. Thus the only speed penalty thereafter is the checking of this flag.</p>
<p>It is expected that arguments to methods that are not explicitly supposed to be changed are constant (but this is not enforced).</p> <h2>COOKBOOK</h2>
<p>Please add examples to what follows!</p> <h3>Two-face Scalars</h3>
<p>Put this in <i>two_face.pm</i> in your Perl library directory:</p>

<pre>    package two_face;             # Scalars with separate string and
                                  # numeric values.
    sub new { my $p = shift; bless [@_], $p }
    use overload '&quot;&quot;' =&gt; \&amp;str, '0+' =&gt; \&amp;num, fallback =&gt; 1;
    sub num {shift-&gt;[1]}
    sub str {shift-&gt;[0]}
</pre>
<p>Use it as follows:</p>

<pre>    require two_face;
    my $seven = two_face-&gt;new(&quot;vii&quot;, 7);
    printf &quot;seven=$seven, seven=%d, eight=%d\n&quot;, $seven, $seven+1;
    print &quot;seven contains 'i'\n&quot; if $seven =~ /i/;
</pre>
<p>(The second line creates a scalar which has both a string value, and a numeric value.) This prints:</p>

<pre>    seven=vii, seven=7, eight=8
    seven contains 'i'
</pre> <h3>Two-face References</h3>
<p>Suppose you want to create an object which is accessible as both an array reference and a hash reference.</p>

<pre>    package two_refs;
    use overload '%{}' =&gt; \&amp;gethash, '@{}' =&gt; sub { $ {shift()} };
    sub new {
        my $p = shift;
        bless \ [@_], $p;
    }
    sub gethash {
        my %h;
        my $self = shift;
        tie %h, ref $self, $self;
        \%h;
    }
    sub TIEHASH { my $p = shift; bless \ shift, $p }
    my %fields;
    my $i = 0;
    $fields{$_} = $i++ foreach qw{zero one two three};
    sub STORE {
        my $self = ${shift()};
        my $key = $fields{shift()};
        defined $key or die &quot;Out of band access&quot;;
        $$self-&gt;[$key] = shift;
    }
    sub FETCH {
        my $self = ${shift()};
        my $key = $fields{shift()};
        defined $key or die &quot;Out of band access&quot;;
        $$self-&gt;[$key];
    }
</pre>
<p>Now one can access an object using both the array and hash syntax:</p>

<pre>    my $bar = two_refs-&gt;new(3,4,5,6);
    $bar-&gt;[2] = 11;
    $bar-&gt;{two} == 11 or die 'bad hash fetch';
</pre>
<p>Note several important features of this example. First of all, the <i>actual</i> type of $bar is a scalar reference, and we do not overload the scalar dereference. Thus we can get the <i>actual</i> non-overloaded contents of $bar by just using $$bar (what we do in functions which overload dereference). Similarly, the object returned by the <b>TIEHASH()</b> method is a scalar reference.</p>
<p>Second, we create a new tied hash each time the hash syntax is used. This allows us not to worry about a possibility of a reference loop, which would lead to a memory leak.</p>
<p>Both these problems can be cured. Say, if we want to overload hash dereference on a reference to an object which is <i>implemented</i> as a hash itself, the only problem one has to circumvent is how to access this <i>actual</i> hash (as opposed to the <i>virtual</i> hash exhibited by the overloaded dereference operator). Here is one possible fetching routine:</p>

<pre>    sub access_hash {
        my ($self, $key) = (shift, shift);
        my $class = ref $self;
        bless $self, 'overload::dummy'; # Disable overloading of %{}
        my $out = $self-&gt;{$key};
        bless $self, $class;            # Restore overloading
        $out;
    }
</pre>
<p>To remove creation of the tied hash on each access, one may an extra level of indirection which allows a non-circular structure of references:</p>

<pre>    package two_refs1;
    use overload
        '%{}' =&gt; sub { ${shift()}-&gt;[1] },
        '@{}' =&gt; sub { ${shift()}-&gt;[0] };
    sub new {
        my $p = shift;
        my $a = [@_];
        my %h;
        tie %h, $p, $a;
        bless \ [$a, \%h], $p;
    }
    sub gethash {
        my %h;
        my $self = shift;
        tie %h, ref $self, $self;
        \%h;
    }
    sub TIEHASH { my $p = shift; bless \ shift, $p }
    my %fields;
    my $i = 0;
    $fields{$_} = $i++ foreach qw{zero one two three};
    sub STORE {
        my $a = ${shift()};
        my $key = $fields{shift()};
        defined $key or die &quot;Out of band access&quot;;
        $a-&gt;[$key] = shift;
    }
    sub FETCH {
        my $a = ${shift()};
        my $key = $fields{shift()};
        defined $key or die &quot;Out of band access&quot;;
        $a-&gt;[$key];
    }
</pre>
<p>Now if $baz is overloaded like this, then $baz is a reference to a reference to the intermediate array, which keeps a reference to an actual array, and the access hash. The <b>tie()</b>ing object for the access hash is a reference to a reference to the actual array, so</p>
<ul> <li>There are no loops of references.</li> <li>Both &quot;objects&quot; which are blessed into the class &quot;two_refs1&quot; are references to a reference to an array, thus references to a <i>scalar</i>. Thus the accessor expression &quot;$$foo-&gt;[$ind]&quot; involves no overloaded operations.</li>
</ul> <h3>Symbolic Calculator</h3>
<p>Put this in <i>symbolic.pm</i> in your Perl library directory:</p>

<pre>    package symbolic;           # Primitive symbolic calculator
    use overload nomethod =&gt; \&amp;wrap;
    sub new { shift; bless ['n', @_] }
    sub wrap {
        my ($obj, $other, $inv, $meth) = @_;
        ($obj, $other) = ($other, $obj) if $inv;
        bless [$meth, $obj, $other];
    }
</pre>
<p>This module is very unusual as overloaded modules go: it does not provide any usual overloaded operators, instead it provides an implementation for &quot;nomethod&quot;. In this example the &quot;nomethod&quot; subroutine returns an object which encapsulates operations done over the objects: &quot;symbolic-&gt;new(3)&quot; contains &quot;['n', 3]&quot;, &quot;2 + symbolic-&gt;new(3)&quot; contains &quot;['+', 2, ['n', 3]]&quot;.</p>
<p>Here is an example of the script which &quot;calculates&quot; the side of circumscribed octagon using the above package:</p>

<pre>    require symbolic;
    my $iter = 1;                   # 2**($iter+2) = 8
    my $side = symbolic-&gt;new(1);
    my $cnt = $iter;
    while ($cnt--) {
        $side = (sqrt(1 + $side**2) - 1)/$side;
    }
    print &quot;OK\n&quot;;
</pre>
<p>The value of $side is</p>

<pre>    ['/', ['-', ['sqrt', ['+', 1, ['**', ['n', 1], 2]],
                        undef], 1], ['n', 1]]
</pre>
<p>Note that while we obtained this value using a nice little script, there is no simple way to <i>use</i> this value. In fact this value may be inspected in debugger (see perldebug), but only if &quot;bareStringify&quot; <b>O</b>ption is set, and not via &quot;p&quot; command.</p>
<p>If one attempts to print this value, then the overloaded operator &quot;&quot; will be called, which will call &quot;nomethod&quot; operator. The result of this operator will be stringified again, but this result is again of type &quot;symbolic&quot;, which will lead to an infinite loop.</p>
<p>Add a pretty-printer method to the module <i>symbolic.pm</i>:</p>

<pre>    sub pretty {
        my ($meth, $a, $b) = @{+shift};
        $a = 'u' unless defined $a;
        $b = 'u' unless defined $b;
        $a = $a-&gt;pretty if ref $a;
        $b = $b-&gt;pretty if ref $b;
        &quot;[$meth $a $b]&quot;;
    }
</pre>
<p>Now one can finish the script by</p>

<pre>    print &quot;side = &quot;, $side-&gt;pretty, &quot;\n&quot;;
</pre>
<p>The method &quot;pretty&quot; is doing object-to-string conversion, so it is natural to overload the operator &quot;&quot; using this method. However, inside such a method it is not necessary to pretty-print the <i>components</i> $a and $b of an object. In the above subroutine &quot;[$meth $a $b]&quot; is a catenation of some strings and components $a and $b. If these components use overloading, the catenation operator will look for an overloaded operator &quot;.&quot;; if not present, it will look for an overloaded operator &quot;&quot;. Thus it is enough to use</p>

<pre>    use overload nomethod =&gt; \&amp;wrap, '&quot;&quot;' =&gt; \&amp;str;
    sub str {
        my ($meth, $a, $b) = @{+shift};
        $a = 'u' unless defined $a;
        $b = 'u' unless defined $b;
        &quot;[$meth $a $b]&quot;;
    }
</pre>
<p>Now one can change the last line of the script to</p>

<pre>    print &quot;side = $side\n&quot;;
</pre>
<p>which outputs</p>

<pre>    side = [/ [- [sqrt [+ 1 [** [n 1 u] 2]] u] 1] [n 1 u]]
</pre>
<p>and one can inspect the value in debugger using all the possible methods.</p>
<p>Something is still amiss: consider the loop variable $cnt of the script. It was a number, not an object. We cannot make this value of type &quot;symbolic&quot;, since then the loop will not terminate.</p>
<p>Indeed, to terminate the cycle, the $cnt should become false. However, the operator &quot;bool&quot; for checking falsity is overloaded (this time via overloaded &quot;&quot;), and returns a long string, thus any object of type &quot;symbolic&quot; is true. To overcome this, we need a way to compare an object to 0. In fact, it is easier to write a numeric conversion routine.</p>
<p>Here is the text of <i>symbolic.pm</i> with such a routine added (and slightly modified <b>str()</b>):</p>

<pre>    package symbolic;           # Primitive symbolic calculator
    use overload
        nomethod =&gt; \&amp;wrap, '&quot;&quot;' =&gt; \&amp;str, '0+' =&gt; \&amp;num;
    sub new { shift; bless ['n', @_] }
    sub wrap {
        my ($obj, $other, $inv, $meth) = @_;
        ($obj, $other) = ($other, $obj) if $inv;
        bless [$meth, $obj, $other];
    }
    sub str {
        my ($meth, $a, $b) = @{+shift};
        $a = 'u' unless defined $a;
        if (defined $b) {
            &quot;[$meth $a $b]&quot;;
        } else {
            &quot;[$meth $a]&quot;;
        }
    }
    my %subr = (
        n =&gt; sub {$_[0]},
        sqrt =&gt; sub {sqrt $_[0]},
        '-' =&gt; sub {shift() - shift()},
        '+' =&gt; sub {shift() + shift()},
        '/' =&gt; sub {shift() / shift()},
        '*' =&gt; sub {shift() * shift()},
        '**' =&gt; sub {shift() ** shift()},
    );
    sub num {
        my ($meth, $a, $b) = @{+shift};
        my $subr = $subr{$meth}
        or die &quot;Do not know how to ($meth) in symbolic&quot;;
        $a = $a-&gt;num if ref $a eq __PACKAGE__;
        $b = $b-&gt;num if ref $b eq __PACKAGE__;
        $subr-&gt;($a,$b);
    }
</pre>
<p>All the work of numeric conversion is done in %subr and <b>num()</b>. Of course, %subr is not complete, it contains only operators used in the example below. Here is the extra-credit question: why do we need an explicit recursion in <b>num()</b>? (Answer is at the end of this section.)</p>
<p>Use this module like this:</p>

<pre>    require symbolic;
    my $iter = symbolic-&gt;new(2);        # 16-gon
    my $side = symbolic-&gt;new(1);
    my $cnt = $iter;
    while ($cnt) {
        $cnt = $cnt - 1;                # Mutator '--' not implemented
        $side = (sqrt(1 + $side**2) - 1)/$side;
    }
    printf &quot;%s=%f\n&quot;, $side, $side;
    printf &quot;pi=%f\n&quot;, $side*(2**($iter+2));
</pre>
<p>It prints (without so many line breaks)</p>

<pre>    [/ [- [sqrt [+ 1 [** [/ [- [sqrt [+ 1 [** [n 1] 2]]] 1]
                            [n 1]] 2]]] 1]
    [/ [- [sqrt [+ 1 [** [n 1] 2]]] 1] [n 1]]]=0.198912
    pi=3.182598
</pre>
<p>The above module is very primitive. It does not implement mutator methods (&quot;++&quot;, &quot;-=&quot; and so on), does not do deep copying (not required without mutators!), and implements only those arithmetic operations which are used in the example.</p>
<p>To implement most arithmetic operations is easy; one should just use the tables of operations, and change the code which fills %subr to</p>

<pre>    my %subr = ( 'n' =&gt; sub {$_[0]} );
    foreach my $op (split &quot; &quot;, $overload::ops{with_assign}) {
        $subr{$op} = $subr{&quot;$op=&quot;} = eval &quot;sub {shift() $op shift()}&quot;;
    }
    my @bins = qw(binary 3way_comparison num_comparison str_comparison);
    foreach my $op (split &quot; &quot;, &quot;@overload::ops{ @bins }&quot;) {
        $subr{$op} = eval &quot;sub {shift() $op shift()}&quot;;
    }
    foreach my $op (split &quot; &quot;, &quot;@overload::ops{qw(unary func)}&quot;) {
        print &quot;defining '$op'\n&quot;;
        $subr{$op} = eval &quot;sub {$op shift()}&quot;;
    }
</pre>
<p>Since subroutines implementing assignment operators are not required to modify their operands (see &quot;Overloadable Operations&quot; above), we do not need anything special to make &quot;+=&quot; and friends work, besides adding these operators to %subr and defining a copy constructor (needed since Perl has no way to know that the implementation of '+=' does not mutate the argument - see &quot;Copy Constructor&quot;).</p>
<p>To implement a copy constructor, add &quot;'=' =&gt; \&amp;cpy&quot; to &quot;use overload&quot; line, and code (this code assumes that mutators change things one level deep only, so recursive copying is not needed):</p>

<pre>    sub cpy {
        my $self = shift;
        bless [@$self], ref $self;
    }
</pre>
<p>To make &quot;++&quot; and &quot;--&quot; work, we need to implement actual mutators, either directly, or in &quot;nomethod&quot;. We continue to do things inside &quot;nomethod&quot;, thus add</p>

<pre>    if ($meth eq '++' or $meth eq '--') {
        @$obj = ($meth, (bless [@$obj]), 1); # Avoid circular reference
        return $obj;
    }
</pre>
<p>after the first line of <b>wrap()</b>. This is not a most effective implementation, one may consider</p>

<pre>    sub inc { $_[0] = bless ['++', shift, 1]; }
</pre>
<p>instead.</p>
<p>As a final remark, note that one can fill %subr by</p>

<pre>    my %subr = ( 'n' =&gt; sub {$_[0]} );
    foreach my $op (split &quot; &quot;, $overload::ops{with_assign}) {
        $subr{$op} = $subr{&quot;$op=&quot;} = eval &quot;sub {shift() $op shift()}&quot;;
    }
    my @bins = qw(binary 3way_comparison num_comparison str_comparison);
    foreach my $op (split &quot; &quot;, &quot;@overload::ops{ @bins }&quot;) {
        $subr{$op} = eval &quot;sub {shift() $op shift()}&quot;;
    }
    foreach my $op (split &quot; &quot;, &quot;@overload::ops{qw(unary func)}&quot;) {
        $subr{$op} = eval &quot;sub {$op shift()}&quot;;
    }
    $subr{'++'} = $subr{'+'};
    $subr{'--'} = $subr{'-'};
</pre>
<p>This finishes implementation of a primitive symbolic calculator in 50 lines of Perl code. Since the numeric values of subexpressions are not cached, the calculator is very slow.</p>
<p>Here is the answer for the exercise: In the case of <b>str()</b>, we need no explicit recursion since the overloaded &quot;.&quot;-operator will fall back to an existing overloaded operator &quot;&quot;. Overloaded arithmetic operators <i>do not</i> fall back to numeric conversion if &quot;fallback&quot; is not explicitly requested. Thus without an explicit recursion <b>num()</b> would convert &quot;['+', $a, $b]&quot; to &quot;$a + $b&quot;, which would just rebuild the argument of <b>num()</b>.</p>
<p>If you wonder why defaults for conversion are different for <b>str()</b> and <b>num()</b>, note how easy it was to write the symbolic calculator. This simplicity is due to an appropriate choice of defaults. One extra note: due to the explicit recursion <b>num()</b> is more fragile than <b>sym()</b>: we need to explicitly check for the type of $a and $b. If components $a and $b happen to be of some related type, this may lead to problems.</p> <h3><i>Really</i> Symbolic Calculator</h3>
<p>One may wonder why we call the above calculator symbolic. The reason is that the actual calculation of the value of expression is postponed until the value is <i>used</i>.</p>
<p>To see it in action, add a method</p>

<pre>    sub STORE {
        my $obj = shift;
        $#$obj = 1;
        @$obj-&gt;[0,1] = ('=', shift);
    }
</pre>
<p>to the package &quot;symbolic&quot;. After this change one can do</p>

<pre>    my $a = symbolic-&gt;new(3);
    my $b = symbolic-&gt;new(4);
    my $c = sqrt($a**2 + $b**2);
</pre>
<p>and the numeric value of $c becomes 5. However, after calling</p>

<pre>    $a-&gt;STORE(12);  $b-&gt;STORE(5);
</pre>
<p>the numeric value of $c becomes 13. There is no doubt now that the module symbolic provides a <i>symbolic</i> calculator indeed.</p>
<p>To hide the rough edges under the hood, provide a <b>tie()</b>d interface to the package &quot;symbolic&quot;. Add methods</p>

<pre>    sub TIESCALAR { my $pack = shift; $pack-&gt;new(@_) }
    sub FETCH { shift }
    sub nop {  }                # Around a bug
</pre>
<p>(the bug, fixed in Perl 5.14, is described in &quot;BUGS&quot;). One can use this new interface as</p>

<pre>    tie $a, 'symbolic', 3;
    tie $b, 'symbolic', 4;
    $a-&gt;nop;  $b-&gt;nop;          # Around a bug
    my $c = sqrt($a**2 + $b**2);
</pre>
<p>Now numeric value of $c is 5. After &quot;$a = 12; $b = 5&quot; the numeric value of $c becomes 13. To insulate the user of the module add a method</p>

<pre>    sub vars { my $p = shift; tie($_, $p), $_-&gt;nop foreach @_; }
</pre>
<p>Now</p>

<pre>    my ($a, $b);
    symbolic-&gt;vars($a, $b);
    my $c = sqrt($a**2 + $b**2);
    $a = 3; $b = 4;
    printf &quot;c5  %s=%f\n&quot;, $c, $c;
    $a = 12; $b = 5;
    printf &quot;c13  %s=%f\n&quot;, $c, $c;
</pre>
<p>shows that the numeric value of $c follows changes to the values of $a and $b.</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich &lt;<i>ilya@math.mps.ohio-state.edu</i>&gt;.</p> <h2>SEE ALSO</h2>
<p>The &quot;overloading&quot; pragma can be used to enable or disable overloaded operations within a lexical scope - see overloading.</p> <h2>DIAGNOSTICS</h2>
<p>When Perl is run with the <b>-Do</b> switch or its equivalent, overloading induces diagnostic messages.</p>
<p>Using the &quot;m&quot; command of Perl debugger (see perldebug) one can deduce which operations are overloaded (and which ancestor triggers this overloading). Say, if &quot;eq&quot; is overloaded, then the method &quot;(eq&quot; is shown by debugger. The method &quot;()&quot; corresponds to the &quot;fallback&quot; key (in fact a presence of this method shows that this package has overloading enabled, and it is what is used by the &quot;Overloaded&quot; function of module &quot;overload&quot;).</p>
<p>The module might issue the following warnings:</p>
<dl> 
<dt>Odd number of arguments for overload::constant</dt> 
<dd>(W) The call to overload::constant contained an odd number of arguments. The arguments should come in pairs.</dd> 
<dt>'%s' is not an overloadable type</dt> 
<dd>(W) You tried to overload a constant type the overload package is unaware of.</dd> 
<dt>'%s' is not a code reference</dt> 
<dd>(W) The second (fourth, sixth, ...) argument of overload::constant needs to be a code reference. Either an anonymous subroutine, or a reference to a subroutine.</dd> 
<dt>overload arg '%s' is invalid</dt> 
<dd>(W) &quot;use overload&quot; was passed an argument it did not recognize. Did you mistype an operator?</dd>
</dl> <h2>BUGS AND PITFALLS</h2>
<ul> <li>A pitfall when fallback is TRUE and Perl resorts to a built-in implementation of an operator is that some operators have more than one semantic, for example &quot;|&quot;:  <pre>    use overload '0+' =&gt; sub { $_[0]-&gt;{n}; },
        fallback =&gt; 1;
    my $x = bless { n =&gt; 4 }, &quot;main&quot;;
    my $y = bless { n =&gt; 8 }, &quot;main&quot;;
    print $x | $y, &quot;\n&quot;;
    </pre> <p>You might expect this to output &quot;12&quot;. In fact, it prints &quot;&lt;&quot;: the ASCII result of treating &quot;|&quot; as a bitwise string operator - that is, the result of treating the operands as the strings &quot;4&quot; and &quot;8&quot; rather than numbers. The fact that numify (&quot;0+&quot;) is implemented but stringify (&quot;&quot;) isn't makes no difference since the latter is simply autogenerated from the former.</p> <p>The only way to change this is to provide your own subroutine for '|'.</p> </li> <li>Magic autogeneration increases the potential for inadvertently creating self-referential structures. Currently Perl will not free self-referential structures until cycles are explicitly broken. For example,  <pre>    use overload '+' =&gt; 'add';
    sub add { bless [ \$_[0], \$_[1] ] };
    </pre> <p>is asking for trouble, since</p>  <pre>    $obj += $y;
    </pre> <p>will effectively become</p>  <pre>    $obj = add($obj, $y, undef);
    </pre> <p>with the same result as</p>  <pre>    $obj = [\$obj, \$foo];
    </pre> <p>Even if no <i>explicit</i> assignment-variants of operators are present in the script, they may be generated by the optimizer. For example,</p>  <pre>    &quot;obj = $obj\n&quot;
    </pre> <p>may be optimized to</p>  <pre>    my $tmp = 'obj = ' . $obj;  $tmp .= &quot;\n&quot;;
    </pre> </li> <li>The symbol table is filled with names looking like line-noise.</li> <li>This bug was fixed in Perl 5.18, but may still trip you up if you are using older versions: <p>For the purpose of inheritance every overloaded package behaves as if &quot;fallback&quot; is present (possibly undefined). This may create interesting effects if some package is not overloaded, but inherits from two overloaded packages.</p> </li> <li>Before Perl 5.14, the relation between overloading and <b>tie()</b>ing was broken. Overloading was triggered or not based on the <i>previous</i> class of the <b>tie()</b>d variable. <p>This happened because the presence of overloading was checked too early, before any <b>tie()</b>d access was attempted. If the class of the value <b>FETCH()</b>ed from the tied variable does not change, a simple workaround for code that is to run on older Perl versions is to access the value (via &quot;() = $foo&quot; or some such) immediately after <b>tie()</b>ing, so that after this call the <i>previous</i> class coincides with the current one.</p> </li> <li>Barewords are not covered by overloaded string constants.</li> <li>The range operator &quot;..&quot; cannot be overloaded.</li>
</ul>
