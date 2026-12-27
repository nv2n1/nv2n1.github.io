---
title: "ExtUtils::ParseXS::Eval(3)"
name: "extutils-parsexs-eval"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-parsexs-eval/"
description: "ExtUtils::ParseXS::Eval – Clean package to evaluate code in"
---

<p>ExtUtils::ParseXS::Eval – Clean package to evaluate code in</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::ParseXS::Eval;
  my $rv = ExtUtils::ParseXS::Eval::eval_typemap_code(
    $parsexs_obj, "some Perl code"
  );</code></pre><h2>SUBROUTINES</h2> <h3>$pxs-&gt;eval_output_typemap_code($typemapcode, $other_hashref)</h3>
<p>Sets up various bits of previously global state (formerly ExtUtils::ParseXS package variables) for eval'ing output typemap code that may refer to these variables.</p>
<p>Warns the contents of $@ if any.</p>
<p>Not all these variables are necessarily considered &quot;public&quot; wrt. use in typemaps, so beware. Variables set up from the ExtUtils::ParseXS object:</p>

<pre>  $Package $ALIAS $func_name $Full_func_name $pname
</pre>
<p>Variables set up from $other_hashref:</p>

<pre>  $var $type $ntype $subtype $arg
</pre> <h3>$pxs-&gt;eval_input_typemap_code($typemapcode, $other_hashref)</h3>
<p>Sets up various bits of previously global state (formerly ExtUtils::ParseXS package variables) for eval'ing output typemap code that may refer to these variables.</p>
<p>Warns the contents of $@ if any.</p>
<p>Not all these variables are necessarily considered &quot;public&quot; wrt. use in typemaps, so beware. Variables set up from the ExtUtils::ParseXS object:</p>

<pre>  $Package $ALIAS $func_name $Full_func_name $pname
</pre>
<p>Variables set up from $other_hashref:</p>

<pre>  $var $type $ntype $subtype $num $init $printed_name $arg $argoff
</pre> <h2>TODO</h2>
<p>Eventually, with better documentation and possible some cleanup, this could be part of &quot;ExtUtils::Typemaps&quot;.</p>
