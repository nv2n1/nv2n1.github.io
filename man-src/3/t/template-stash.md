---
title: "Template::Stash(3)"
name: "template-stash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-stash/"
description: "Template::Stash – Magical storage for template variables"
---

<p>Template::Stash – Magical storage for template variables</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Stash;
    my $stash = Template::Stash-&gt;new(\%vars);
    # get variable values
    $value = $stash-&gt;get($variable);
    $value = $stash-&gt;get(\@compound);
    # set variable value
    $stash-&gt;set($variable, $value);
    $stash-&gt;set(\@compound, $value);
    # default variable value
    $stash-&gt;set($variable, $value, 1);
    $stash-&gt;set(\@compound, $value, 1);
    # set variable values en masse
    $stash-&gt;update(\%new_vars)
    # methods for (de-)localising variables
    $stash = $stash-&gt;clone(\%new_vars);
    $stash = $stash-&gt;declone();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Stash&quot; module defines an object class which is used to store variable values for the runtime use of the template processor. Variable values are stored internally in a hash reference (which itself is blessed to create the object) and are accessible via the <b>get()</b> and <b>set()</b> methods.</p>
<p>Variables may reference hash arrays, lists, subroutines and objects as well as simple values. The stash automatically performs the right magic when dealing with variables, calling code or object methods, indexing into lists, hashes, etc.</p>
<p>The stash has <b>clone()</b> and <b>declone()</b> methods which are used by the template processor to make temporary copies of the stash for localising changes made to variables.</p> <h2>PUBLIC METHODS</h2> <h3>new(\%params)</h3>
<p>The new() constructor method creates and returns a reference to a new &quot;Template::Stash&quot; object.</p>

<pre>    my $stash = Template::Stash-&gt;new();
</pre>
<p>A hash reference may be passed to provide variables and values which should be used to initialise the stash.</p>

<pre>    my $stash = Template::Stash-&gt;new({ var1 =&gt; 'value1',
                                       var2 =&gt; 'value2' });
</pre> <h3>get($variable)</h3>
<p>The get() method retrieves the variable named by the first parameter.</p>

<pre>    $value = $stash-&gt;get('var1');
</pre>
<p>Dotted compound variables can be retrieved by specifying the variable elements by reference to a list. Each node in the variable occupies two entries in the list. The first gives the name of the variable element, the second is a reference to a list of arguments for that element, or 0 if none.</p>

<pre>    [% foo.bar(10).baz(20) %]
    $stash-&gt;get([ 'foo', 0, 'bar', [ 10 ], 'baz', [ 20 ] ]);
</pre> <h3>set($variable, $value, $default)</h3>
<p>The set() method sets the variable name in the first parameter to the value specified in the second.</p>

<pre>    $stash-&gt;set('var1', 'value1');
</pre>
<p>If the third parameter evaluates to a true value, the variable is set only if it did not have a true value before.</p>

<pre>    $stash-&gt;set('var2', 'default_value', 1);
</pre>
<p>Dotted compound variables may be specified as per <b>get()</b> above.</p>

<pre>    [% foo.bar = 30 %]
    $stash-&gt;set([ 'foo', 0, 'bar', 0 ], 30);
</pre>
<p>The magical variable '&quot;IMPORT&quot;' can be specified whose corresponding value should be a hash reference. The contents of the hash array are copied (i.e. imported) into the current namespace.</p>

<pre>    # foo.bar = baz, foo.wiz = waz
    $stash-&gt;set('foo', { 'bar' =&gt; 'baz', 'wiz' =&gt; 'waz' });
    # import 'foo' into main namespace: bar = baz, wiz = waz
    $stash-&gt;set('IMPORT', $stash-&gt;get('foo'));
</pre> <h3>update($variables)</h3>
<p>This method can be used to set or update several variables in one go.</p>

<pre>    $stash-&gt;update({
        foo =&gt; 10,
        bar =&gt; 20,
    });
</pre> <h3>getref($variable)</h3>
<p>This undocumented feature returns a closure which can be called to get the value of a variable. It is used to implement variable references which are evaluated lazily.</p>

<pre>    [% x = \foo.bar.baz %]          # x is a reference to foo.bar.baz
    [% x %]                         # evalautes foo.bar.baz
</pre> <h3>clone(\%params)</h3>
<p>The clone() method creates and returns a new &quot;Template::Stash&quot; object which represents a localised copy of the parent stash. Variables can be freely updated in the cloned stash and when <b>declone()</b> is called, the original stash is returned with all its members intact and in the same state as they were before clone() was called.</p>
<p>For convenience, a hash of parameters may be passed into clone() which is used to update any simple variable (i.e. those that don't contain any namespace elements like &quot;foo&quot; and &quot;bar&quot; but not &quot;foo.bar&quot;) variables while cloning the stash. For adding and updating complex variables, the <b>set()</b> method should be used after calling &quot;clone().&quot; This will correctly resolve and/or create any necessary namespace hashes.</p>
<p>A cloned stash maintains a reference to the stash that it was copied from in its &quot;_PARENT&quot; member.</p> <h3><b>declone()</b></h3>
<p>The declone() method returns the &quot;_PARENT&quot; reference and can be used to restore the state of a stash as described above.</p> <h3>define_vmethod($type, $name, $code)</h3>
<p>This method can be used to define new virtual methods. The first argument should be either &quot;scalar&quot; or &quot;item&quot; to define scalar virtual method, &quot;hash&quot; to define hash virtual methods, or either &quot;array&quot; or &quot;list&quot; for list virtual methods. The second argument should be the name of the new method. The third argument should be a reference to a subroutine implementing the method. The data item on which the virtual method is called is passed to the subroutine as the first argument.</p>

<pre>    $stash-&gt;define_vmethod(
        item =&gt; ucfirst =&gt; sub {
            my $text = shift;
            return ucfirst $text
        }
    );
</pre> <h2>INTERNAL METHODS</h2> <h3>dotop($root, $item, \@args, $lvalue)</h3>
<p>This is the core &quot;dot&quot; operation method which evaluates elements of variables against their root.</p> <h3>undefined($ident, $args)</h3>
<p>This method is called when <b>get()</b> encounters an undefined value. If the STRICT option is in effect then it will throw an exception indicating the use of an undefined value. Otherwise it will silently return an empty string.</p>
<p>The method can be redefined in a subclass to implement alternate handling of undefined values.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Context</p>
