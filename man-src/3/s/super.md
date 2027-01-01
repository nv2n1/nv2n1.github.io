---
title: "SUPER(3)"
name: "super"
section: "3"
letter: "s"
url: "/docs/linux/man/3-super/"
description: "SUPER – control superclass method dispatch"
---

<p>SUPER – control superclass method dispatch</p> <h2>SYNOPSIS</h2>
<p>Find the parent method that would run if this weren't here:</p><pre><code>    sub my_method
    {
        my $self = shift;
        my $super = $self-&gt;super('my_method'); # Who's your daddy?
        if ($want_to_deal_with_this)
        {
            # ...
        }
        else
        {
            $super-&gt;($self, @_)
        }
    }</code></pre><p>Or Ruby-style:</p><pre><code>    sub my_method
    {
        my $self = shift;
        if ($want_to_deal_with_this)
        {
            # ...
        }
        else
        {
            super;
        }
    }</code></pre><p>Or call the super method manually, with respect to inheritance, and passing different arguments:</p><pre><code>    sub my_method
    {
        my $self = shift;
        # parent handles args backwardly
        $self-&gt;SUPER( reverse @_ );
    }</code></pre><h2>DESCRIPTION</h2>
<p>When subclassing a class, you occasionally want to dispatch control to the superclass -- at least conditionally and temporarily. The Perl syntax for calling your superclass is ugly and unwieldy:</p>

<pre>    $self-&gt;SUPER::method(@_);
</pre>
<p>especially when compared to its Ruby equivalent:</p>

<pre>    super;
</pre>
<p>It's even worse in that the normal Perl redispatch mechanism only dispatches to the parent of the class containing the method <i>at compile time</i>. That doesn't work very well for mixins and roles.</p>
<p>This module provides nicer equivalents, along with the universal method &quot;super&quot; to determine a class' own superclass. This allows you to do things such as:</p>

<pre>    goto &amp;{$_[0]-&gt;super('my_method')};
</pre>
<p>if you don't like wasting precious stack frames.</p>
<p>If you are using roles or mixins or otherwise pulling in methods from other packages that need to dispatch to their super methods, or if you want to pass different arguments to the super method, use the &quot;SUPER()&quot; method:</p>

<pre>    $self-&gt;SUPER( qw( other arguments here ) );
</pre> <h2>FUNCTIONS and METHODS</h2>
<p>This module provides the following functions and methods:</p>
<dl> 
<dt>&quot;super()&quot;</dt> 
<dd>This function calls the super method of the currently-executing method, no matter where the super method is in the hierarchy. <p>This takes no arguments; it passes the same arguments passed to the currently-executing method.</p> <p>The module exports this function by default.</p> <p><i>Note</i>: you <i>must</i> have the appropriate &quot;package&quot; declaration in place for this to work. That is, you must have <i>compiled</i> the method in which you use this function in the package from which you want to use it. Them's the breaks with Perl 5.</p> </dd> 
<dt>&quot;find_parent( $class, $method, $prune, $invocant )&quot;</dt> 
<dd>Attempts to find a parent implementation of $method starting with $class. If you pass $prune, it will not ignore the method found in that package, if it exists there. Pass $invocant if the object itself might have a different idea of its parents. <p>The module does not export this function by default. Call it directly.</p> </dd> 
<dt>&quot;get_all_parents( $invocant, $class )&quot;</dt> 
<dd>Returns all of the parents for the $invocant, if it supports the &quot;__get_parents()&quot; method or the contents of @ISA for $class. You probably oughtn't call this on your own.</dd> 
<dt>&quot;SUPER()&quot;</dt> 
<dd>Calls the super method of the currently-executing method. You <i>can</i> pass arguments. This is a method.</dd>
</dl> <h2>NOTES</h2>
<p><i>Beware:</i> if you do weird things with code generation, be sure to <i>name</i> your anonymous subroutines. See <i>Perl Hacks</i> #57.</p>
<p>Using &quot;super&quot; doesn't let you pass alternate arguments to your superclass's method. If you want to pass different arguments, use &quot;SUPER&quot; instead. D'oh.</p>
<p>This module does a small amount of Deep Magic to find the arguments of method <i>calling</i> &quot;super()&quot; itself. This may confuse tools such as &quot;Devel::Cover&quot;.</p>
<p>In your own code, if you do complicated things with proxy objects and the like, define &quot;__get_parents()&quot; to return a list of all parents of the object to which you really want to dispatch.</p> <h2>AUTHOR</h2>
<p>Created by Simon Cozens, &quot;simon@cpan.org&quot;. Copyright (c) 2003 Simon Cozens.</p>
<p>Maintained by chromatic, &lt;chromatic at wgz dot org&gt; after version 1.01. Copyright (c) 2004-2019 chromatic.</p>
<p>Thanks to Joshua ben Jore for bug reports and suggestions.</p> <h2>LICENSE</h2>
<p>You may use and distribute this silly little module under the same terms as Perl itself.</p>
