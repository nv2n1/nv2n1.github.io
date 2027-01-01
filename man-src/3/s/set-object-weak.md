---
title: "Set::Object::Weak(3)"
name: "set-object-weak"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-object-weak/"
description: "Set::Object::Weak – Sets without the referant reference increment"
---

<p>Set::Object::Weak – Sets without the referant reference increment</p> <h2>SYNOPSIS</h2>
<pre><code> use Set::Object::Weak qw(weak_set);
 my $set = Set::Object::Weak-&gt;new( 0, "", {}, [], $object );
 # or
 my $set = weak_set( 0, "", {}, [], $object );
 print $set-&gt;size;  # 2 - the scalars aren't objects</code></pre><h2>DESCRIPTION</h2>
<p>Sets, but weak. See &quot;weaken&quot; in Set::Object.</p>
<p>Note that the &quot;set&quot; in &quot;Set::Object::Weak&quot; returns weak sets. This is intentional, so that you can make all the sets in scope weak just by changing &quot;use Set::Object&quot; to &quot;use Set::Object::Weak&quot;.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new</dt> 
<dd>This class method is exactly the same as &quot;Set::Object-&gt;new&quot;, except that it returns a weak set.</dd> 
<dt>weak_set( ... )</dt> 
<dd>This optionally exported <b>function</b> is a shortcut for saying &quot;Set::Object::Weak-&gt;new(...)&quot;.</dd> 
<dt>set( ... )</dt> 
<dd>This method is exported so that if you see:  <pre> use Set::Object qw(set);
    </pre> <p>You can turn it into using weak sets lexically with:</p>  <pre> use Set::Object::Weak qw(set);
    </pre> <p>Set::Object 1.19 had a bug in this method that meant that it would not add the passed members into it.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Set::Object</p> <h2>CREDITS</h2>
<p>Perl magic by Sam Vilain, &lt;samv@cpan.org&gt;</p>
<p>Idea from nothingmuch.</p>
