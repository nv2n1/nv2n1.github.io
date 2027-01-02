---
title: "Perl::Critic::Policy::CodeLayout::RequireTrailingCommaAtNewline(3)"
name: "perl-critic-policy-codelayout-requiretrailingcommaatnewline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-requiretrailingcommaatnewline/"
description: "Perl::Critic::Policy::CodeLayout::RequireTrailingCommaAtNewline – comma at end of list at newline"
---

<p>Perl::Critic::Policy::CodeLayout::RequireTrailingCommaAtNewline – comma at end of list at newline</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you to put a comma at the end of a list etc when it ends with a newline,</p>

<pre>    @array = ($one,
              $two     # bad
             );
    @array = ($one,
              $two,    # ok
             );
</pre>
<p>This makes no difference to how the code runs, so the policy is low severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>The idea is to make it easier when editing the code since you don't have to remember to add a comma to a preceding item when extending or re-arranging lines.</p>
<p>If the closing bracket is on the same line as the last element then no comma is required. It can be be present if desired, but is not required.</p>

<pre>    $hashref = { abc =&gt; 123,
                 def =&gt; 456 };   # ok
</pre>
<p>Parens around an expression are not a list, so nothing is demanded in for instance</p>

<pre>    $foo = (
            1
            + 2        # ok, an expression not a list
           );
</pre>
<p>But a single element paren expression is a list when it's in an array assignment or a function or method call.</p>

<pre>    @foo = (
            1
            + 2        # bad, list of one value
           );
            
    @foo = (
            1
            + 2,       # ok
           );
</pre> <h3>Return Statement</h3>
<p>A &quot;return&quot; statement with a single value is considered an expression so a trailing comma is not required.</p>

<pre>    return ($x
            + $y    # ok
            );
</pre>
<p>Whether such code is a single-value expression or a list of only one value depends on how the function is specified. There's nothing in the text (nor even at runtime) which would say for sure.</p>
<p>It's handy to included parens around a single-value expression to make it clear some big arithmetic is all part of the return, especially if you can't remember precedence levels. In such an expression a newline before the final &quot;)&quot; can help keep a comment together with a term for a cut and paste, or not lose a paren if commenting the last line, etc. So for now the policy is lenient. Would an option be good though?</p> <h3>Here Documents</h3>
<p>An exception is made for a single expression ending with a here-document. This is slightly experimental, and might become an option, but the idea is that a newline is necessary for a here-document within parens and so shouldn't demand a comma.</p>

<pre>    foo(&lt;&lt;HERE      # ok
    some text
    HERE
       );
</pre>
<p>This style is a little unusual but some people like the whole here-document at the place its string result will expand. If the code is all on one line (see &quot;&lt;&lt;EOF&quot; in perlop) then trailing comma considerations don't apply. But both forms work and so are a matter of personal preference.</p>

<pre>    foo(&lt;&lt;HERE);
    some text
    HERE
</pre>
<p>Multiple values still require a final comma. Multiple values suggests a list and full commas guards against forgetting to add a comma if extending or rearranging.</p>

<pre>    foo(&lt;&lt;HERE,
    one
    HERE
        &lt;&lt;HERE      # bad
    two
    HERE
       );
</pre> <h3>Disabling</h3>
<p>If you don't care about trailing commas like this you can as always disable from <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-CodeLayout::RequireTrailingCommaAtNewline]
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;except_function_calls&quot; (boolean, default false)</dt> 
<dd>If true then function calls and method calls are not checked, allowing for instance  <pre>    foo (
      1,
      2     # ok under except_function_calls
    );
    </pre> <p>The idea is that if foo() takes only two arguments then you don't want to write a trailing comma as it might suggest something more could be added.</p> <p>Whether you write calls spread out this way is a matter of personal preference. If you do then enable &quot;except_function_calls&quot; with the following in your <i>.perlcriticrc</i> file,</p>  <pre>    [CodeLayout::RequireTrailingCommaAtNewline]
    except_function_calls=1
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::CodeLayout::RequireTrailingCommas</p> <h3>Other Ways to Do It</h3>
<p>This policy is a variation of &quot;CodeLayout::RequireTrailingCommas&quot;. That policy doesn't apply to function calls or hashref constructors, and you may find its requirement for a trailing comma in even one-line lists like &quot;@x=(1,2,)&quot; too much.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses&gt;.</p>
