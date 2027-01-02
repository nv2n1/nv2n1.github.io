---
title: "Template::Alloy::Operator(3)"
name: "template-alloy-operator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-operator/"
description: "Template::Alloy::Operator – Operator role."
---

<p>Template::Alloy::Operator – Operator role.</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::Operator role provides the regexes necessary for Template::Alloy::Parse to parse operators and place them in their appropriate precedence. It also provides the play_operator method which is used by Template::Alloy::Play and Template::Alloy::Compile for playing out the stored operator ASTs.</p> <h2>ROLE METHODS</h2>
<dl> 
<dt>play_operator</dt> 
<dd>Takes an operator AST in the form of  <pre>    [undef, '+', 1, 2]
    </pre> <p>Essentially, all operators are stored in RPN notation with a leading &quot;undef&quot; to disambiguate operators in a normal Alloy expression AST.</p> </dd> 
<dt>define_operator</dt> 
<dd>Used for defining new operators. <p>See Template::Alloy for more details.</p> </dd>
</dl> <h2>OPERATOR LIST</h2>
<p>The following operators are available in Template::Alloy. Except where noted these are the same operators available in TT. They are listed in the order of their precedence (the higher the precedence the tighter it binds).</p>
<dl> 
<dt>&quot;.&quot;</dt> 
<dd>The dot operator. Allows for accessing sub-members, methods, or virtual methods of nested data structures.  <pre>    my $obj-&gt;process(\$content, {a =&gt; {b =&gt; [0, {c =&gt; [34, 57]}]}}, \$output);
    [% a.b.1.c.0 %] =&gt; 34
    </pre> <p>Note: on access to hashrefs, any hash keys that match the sub key name will be used before a virtual method of the same name. For example if a passed hash contained pair with a keyname &quot;defined&quot; and a value of &quot;2&quot;, then any calls to hash.defined(another_keyname) would always return 2 rather than using the vmethod named &quot;defined.&quot; To get around this limitation use the &quot;|&quot; operator (listed next). Also - on objects the &quot;.&quot; will always try and call the method by that name. To always call the vmethod - use &quot;|&quot;.</p> </dd> 
<dt>&quot;|&quot;</dt> 
<dd>The pipe operator. Similar to the dot operator. Allows for explicit calling of virtual methods and filters (filters are &quot;merged&quot; with virtual methods in Template::Alloy and TT3) when accessing hashrefs and objects. See the note for the &quot;.&quot; operator. <p>The pipe character is similar to TT2 in that it can be used in place of a directive as an alias for FILTER. It similar to TT3 in that it can be used for virtual method access. This duality is one source of difference between Template::Alloy and TT2 compatibility. Templates that have directives that end with a variable name that then use the &quot;|&quot; directive to apply a filter will be broken as the &quot;|&quot; will be applied to the variable name.</p> <p>The following two cases will do the same thing.</p>  <pre>    [% foo | html %]
    [% foo FILTER html %]
    </pre> <p>Though they do the same thing, internally, foo|html is stored as a single variable while &quot;foo FILTER html&quot; is stored as the variable foo which is then passed to the FILTER html.</p> <p>A TT2 sample that would break in Template::Alloy or TT3 is:</p>  <pre>    [% PROCESS foo a = b | html %]
    </pre> <p>Under TT2 the content returned by &quot;PROCESS foo a = b&quot; would all be passed to the html filter. Under Template::Alloy and TT3, b would be passed to the html filter before assigning it to the variable &quot;a&quot; before the template foo was processed.</p> <p>A simple fix is to do any of the following:</p>  <pre>    [% PROCESS foo a = b FILTER html %]
    [% | html %][% PROCESS foo a = b %][% END %]
    [% FILTER html %][% PROCESS foo a = b %][% END %]
    </pre> <p>This shouldn't be too much hardship and offers the great return of disambiguating virtual method access.</p> </dd> 
<dt>&quot;\&quot;</dt> 
<dd>Unary. The reference operator. Not well publicized in TT. Stores a reference to a variable for use later. Can also be used to &quot;alias&quot; long names.  <pre>    [% f = 7 ; foo = \f ; f = 8 ; foo %] =&gt; 8
    [% foo = \f.g.h.i.j.k; f.g.h.i.j.k = 7; foo %] =&gt; 7
    [% f = &quot;abcd&quot;; foo = \f.replace(&quot;ab&quot;, &quot;-AB-&quot;) ; foo %] =&gt; -AB-cd
    [% f = &quot;abcd&quot;; foo = \f.replace(&quot;bc&quot;) ; foo(&quot;-BC-&quot;) %] =&gt; a-BC-d
    [% f = &quot;abcd&quot;; foo = \f.replace ; foo(&quot;cd&quot;, &quot;-CD-&quot;) %] =&gt; ab-CD-
    </pre> </dd> 
<dt>&quot;++ --&quot;</dt> 
<dd>Pre and post increment and decrement. My be used as either a prefix or postfix operator.  <pre>    [% ++a %][% ++a %] =&gt; 12
    [% a++ %][% a++ %] =&gt; 01
    [% --a %][% --a %] =&gt; -1-2
    [% a-- %][% a-- %] =&gt; 0-1
    </pre> </dd> 
<dt>&quot;** ^ pow&quot;</dt> 
<dd>Right associative binary. X raised to the Y power. This isn't available in TT 2.15.  <pre>    [% 2 ** 3 %] =&gt; 8
    </pre> </dd> 
<dt>&quot;!&quot;</dt> 
<dd>Prefix not. Negation of the value.</dd> 
<dt>&quot;-&quot;</dt> 
<dd>Prefix minus. Returns the value multiplied by -1.  <pre>    [% a = 1 ; b = -a ; b %] =&gt; -1
    </pre> </dd> 
<dt>&quot;*&quot;</dt> 
<dd>Left associative binary. Multiplication.</dd> 
<dt>&quot;/ div DIV&quot;</dt> 
<dd>Left associative binary. Division. Note that / is floating point division, but div and DIV are integer division.  <pre>   [% 10  /  4 %] =&gt; 2.5
   [% 10 div 4 %] =&gt; 2
    </pre> </dd> 
<dt>&quot;% mod MOD&quot;</dt> 
<dd>Left associative binary. Modulus.  <pre>   [% 15 % 8 %] =&gt; 7
    </pre> </dd> 
<dt>&quot;+&quot;</dt> 
<dd>Left associative binary. Addition.</dd> 
<dt>&quot;-&quot;</dt> 
<dd>Left associative binary. Minus.</dd> 
<dt>&quot;_ ~&quot;</dt> 
<dd>Left associative binary. String concatenation.  <pre>    [% &quot;a&quot; ~ &quot;b&quot; %] =&gt; ab
    </pre> </dd> 
<dt>&quot;&lt; &gt; &lt;= &gt;=&quot;</dt> 
<dd>Non associative binary. Numerical comparators.</dd> 
<dt>&quot;lt gt le ge&quot;</dt> 
<dd>Non associative binary. String comparators.</dd> 
<dt>&quot;eq&quot;</dt> 
<dd>Non associative binary. String equality test.</dd> 
<dt>&quot;==&quot;</dt> 
<dd>Non associative binary. In TT syntaxes the V2EQUALS configuration item defaults to true which means this operator will operate the same as the &quot;eq&quot; operator. Setting V2EQUALS to 0 will change this operator to mean numeric equality. You could also use [% ! (a &lt;=&gt; b) %] but that is a bit messy. <p>The HTML::Template syntaxes default V2EQUALS to 0 which means that it will test for numeric equality just as you would normally expect.</p> <p>In either case - you should always use &quot;eq&quot; when you mean &quot;eq&quot;. The V2EQUALS will most likely eventually default to 0.</p> </dd> 
<dt>&quot;ne&quot;</dt> 
<dd>Non associative binary. String non-equality test.</dd> 
<dt>&quot;!=&quot;</dt> 
<dd>Non associative binary. In TT syntaxes the V2EQUALS configuration item defaults to true which means this operator will operate the same as the &quot;ne&quot; operator. Setting V2EQUALS to 0 will change this operator to mean numeric non-equality. You could also use [% (a &lt;=&gt; b) %] but that is a bit messy. <p>The HTML::Template syntaxes default V2EQUALS to 0 which means that it will test for numeric non-equality just as you would normally expect.</p> <p>In either case - you should always use &quot;ne&quot; when you mean &quot;ne&quot;. The V2EQUALS will most likely eventually default to 0.</p> </dd> 
<dt>&quot;&lt;=&gt;&quot;</dt> 
<dd>Non associative binary. Numeric comparison operator. Returns -1 if the first argument is less than the second, 0 if they are equal, and 1 if the first argument is greater.</dd> 
<dt>&quot;cmp&quot;</dt> 
<dd>Non associative binary. String comparison operator. Returns -1 if the first argument is less than the second, 0 if they are equal, and 1 if the first argument is greater.</dd> 
<dt>&quot;&amp;&amp;&quot;</dt> 
<dd>Left associative binary. And. All values must be true. If all values are true, the last value is returned as the truth value.  <pre>    [% 2 &amp;&amp; 3 &amp;&amp; 4 %] =&gt; 4
    </pre> </dd> 
<dt>&quot;||&quot;</dt> 
<dd>Right associative binary. Or. The first true value is returned.  <pre>    [% 0 || '' || 7 %] =&gt; 7
    </pre> <p>Note: perl is left associative on this operator - but it doesn't matter because || has its own precedence level. Setting it to right allows for Alloy to short circuit earlier in the expression optree (left is (((1,2), 3), 4) while right is (1, (2, (3, 4))).</p> </dd> 
<dt>&quot;//&quot;</dt> 
<dd>Right associative binary. Perl 6 err. The first defined value is returned.  <pre>    [% foo // bar %]
    </pre> </dd> 
<dt>&quot;..&quot;</dt> 
<dd>Non associative binary. Range creator. Returns an arrayref containing the values between and including the first and last arguments.  <pre>    [% t = [1 .. 5] %] =&gt; variable t contains an array with 1,2,3,4, and 5
    </pre> <p>It is possible to place multiple ranges in the same [] constructor. This is not available in TT.</p>  <pre>    [% t = [1..3, 6..8] %] =&gt; variable t contains an array with 1,2,3,6,7,8
    </pre> <p>The .. operator is the only operator that returns a list of items.</p> </dd> 
<dt>&quot;? :&quot;</dt> 
<dd>Ternary - right associative. Can be nested with other ?: pairs.  <pre>    [% 1 ? 2 : 3 %] =&gt; 2
    [% 0 ? 2 : 3 %] =&gt; 3
    </pre> </dd> 
<dt>&quot;*= += -= /= **= %= ~=&quot;</dt> 
<dd>Self-modifying assignment - right associative. Sets the left hand side to the operation of the left hand side and right (clear as mud). In order to not conflict with SET, FOREACH and other operations, this operator is only available in parenthesis.  <pre>   [% a = 2 %][%  a += 3  %] --- [% a %]    =&gt; --- 5   # is handled by SET
   [% a = 2 %][% (a += 3) %] --- [% a %]    =&gt; 5 --- 5
    </pre> </dd> 
<dt>&quot;=&quot;</dt> 
<dd>Assignment - right associative. Sets the left-hand side to the value of the righthand side. In order to not conflict with SET, FOREACH and other operations, this operator is only available in parenthesis. Returns the value of the righthand side.  <pre>   [%  a = 1  %] --- [% a %]    =&gt; --- 1   # is handled by SET
   [% (a = 1) %] --- [% a %]    =&gt; 1 --- 1
    </pre> </dd> 
<dt>&quot;not NOT&quot;</dt> 
<dd>Prefix. Lower precedence version of the '!' operator.</dd> 
<dt>&quot;and AND&quot;</dt> 
<dd>Left associative. Lower precedence version of the '&amp;&amp;' operator.</dd> 
<dt>&quot;or OR&quot;</dt> 
<dd>Right associative. Lower precedence version of the '||' operator.</dd> 
<dt>&quot;err ERR&quot;</dt> 
<dd>Right associative. Lower precedence version of the '//' operator.</dd> 
<dt>&quot;-&gt;&quot; (Not in TT2)</dt> 
<dd>Macro operator. Works like the MACRO directive but can be used in map, sort, and grep list operations. Syntax is based on the Perl 6 pointy sub. There are two differences from the MACRO directive. First is that if no argument list is specified, a default argument list with a single parameter named &quot;this&quot; will be used. Second, the &quot;-&gt;&quot; operator parses its block as if it was already in a template tag.  <pre>    [% foo = -&gt;{ &quot;Hi&quot; } %][% foo %] =&gt; Hi
    [% foo = -&gt;{ this.repeat(2) } %][% foo(&quot;Hi&quot;) %] =&gt; HiHi
    [% foo = -&gt;(n){ n.repeat(2) } %][% foo(&quot;Hi&quot;) %] =&gt; HiHi
    [% foo = -&gt;(a,b){ a; &quot;|&quot;; b } %][% foo(2,3) %]  =&gt; 2|3
    [% [0..10].grep(-&gt;{ this % 2 }).join %] =&gt; 1 3 5 7 9
    [% ['a'..'c'].map(-&gt;{ this.upper }).join %] =&gt; A B C
    [% [1,2,3].sort(-&gt;(a,b){ b &lt;=&gt; a }).join %] prints 3 2 1
    [% c = [{k =&gt; &quot;wow&quot;}, {k =&gt; &quot;wee&quot;}, {k =&gt; &quot;a&quot;}] %]
    [% c.sort(-&gt;(a,b){ a.k cmp b.k }).map(-&gt;{this.k}).join %] =&gt; a wee wow
    </pre> <p>Note: Care should be used when attempting to sort large lists. The mini-language of Template::Alloy is a interpreted language running in Perl which is an interpreted language. There are likely to be performance issues when trying to do low level functions such as sort on large lists.</p> <p>The RETURN directive and return item, list, and hash vmethods can be used to return more interesting values from a MACRO.</p>  <pre>  [% a = -&gt;(n){ [1..n].return } %]
  [% a(3).join %]    =&gt; 1 2 3
  [% a(10).join %]   =&gt; 1 2 3 4 5 6 7 8 9 10
    </pre> <p>The Schwartzian transform is now possible in Template::Alloy (somebody somewhere is rolling over in their grave).</p>  <pre>  [%- qw(Z a b D y M)
        .map(-&gt;{ [this.lc, this].return })
        .sort(-&gt;(a,b){a.0 cmp b.0})
        .map(-&gt;{this.1})
        .join %]          =&gt; a b D M y Z
    </pre> </dd> 
<dt>&quot;{}&quot;</dt> 
<dd>This operator is not exposed for external use. It is used internally by Template::Alloy to delay the creation of a hash until the execution of the compiled template.</dd> 
<dt>&quot;[]&quot;</dt> 
<dd>This operator is not exposed for external use. It is used internally by Template::Alloy to delay the creation of an array until the execution of the compiled template.</dd> 
<dt>&quot;@()&quot;</dt> 
<dd>List context specifier. Methods or functions inside this operator will always be called in list context and will always return an arrayref of the results. See the CALL_CONTEXT configuration directive.</dd> 
<dt>&quot;$()&quot;</dt> 
<dd>Item context specifier. Methods or functions inside this operator will always be called in item (scalar) context. See the CALL_CONTEXT configuration directive.</dd> 
<dt>&quot;qr&quot;</dt> 
<dd>This operator is not exposed for external use. It is used internally by Template::Alloy to store a regular expression and its options. It will return a compiled Regexp object when compiled.</dd> 
<dt>&quot;-temp-&quot;</dt> 
<dd>This operator is not exposed for external use. It is used internally by some directives to pass temporary, literal data into play_expr to allow additional vmethods or filters to be called on existing data.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
