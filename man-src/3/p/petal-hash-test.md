---
title: "Petal::Hash::Test(3)"
name: "petal-hash-test"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal-hash-test/"
description: "Petal::Hash::Test – Test and Tutorial Petal modifier"
---

<p>Petal::Hash::Test – Test and Tutorial Petal modifier</p> <h2>SUMMARY</h2>
<p>Petal modifiers are snippets of code which are used to extend the expression engine capabilities. This test shows how to write your own modifiers.</p> <h2>API</h2>
<p>The modifier API is very, very simple. It consists of two elements:</p> <h3>The package name</h3>
<p>Your modifier should be called Petal::Hash::&lt;SomeThing&gt;, where &lt;SomeThing&gt; is the name that you want to give to your modifier.</p>
<p>For example, this modifier is called Petal::Hash::Test. Petal will automatically pick it the module up and assign it the 'test:' prefix.</p>

<pre>    package Petal::Hash::Test;
    use warnings;
    use strict;
</pre> <h3>The method $class-&gt;process ($hash, $argument);</h3>
<p>This class method will define the modifier in itself.</p>
<p>* $class is the package name of your modifier (which might come in handy if you're subclassing a modifier),</p>
<p>* $hash is the execution context, i.e. the objects and data which will 'fill' your template,</p>
<p>* $argument is whatever was after your modifier's prefix. For example, for the expression 'test:foo bar', $argument would be 'foo bar'.</p>
<p>In this test / tutorial we're going to write a modifier which uppercases a Petal expression.</p>

<pre>  sub process
  {
      my $class    = shift;
      my $hash     = shift;
      my $argument = shift;
      return uc ($hash-&gt;get ($argument));
  }
  1;
  __END__
</pre>
<p>And that's it! Simple!</p> <h2>AUTHOR</h2>
<p>Jean-Michel Hiver</p>
<p>This module is redistributed under the same license as Perl itself.</p> <h2>SEE ALSO</h2>
<p>The template hash module:</p>

<pre>  Petal::Hash
</pre>
