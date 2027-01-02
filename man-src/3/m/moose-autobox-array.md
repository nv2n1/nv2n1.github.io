---
title: "Moose::Autobox::Array(3)"
name: "moose-autobox-array"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-array/"
description: "Moose::Autobox::Array – the Array role"
---

<p>Moose::Autobox::Array – the Array role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  [ 1..5 ]-&gt;isa('ARRAY'); # true
  [ a..z ]-&gt;does('Moose::Autobox::Array'); # true
  [ 0..2 ]-&gt;does('Moose::Autobox::List'); # true
  print "Squares: " . [ 1 .. 10 ]-&gt;map(sub { $_ * $_ })-&gt;join(', ');
  print [ 1, 'number' ]-&gt;sprintf('%d is the loneliest %s');
  print ([ 1 .. 5 ]-&gt;any == 3) ? 'true' : 'false'; # prints 'true'</code></pre><h2>DESCRIPTION</h2>
<p>This is a role to describe operations on the Array type.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;pop&quot;</dt> 
 
<dt>&quot;push ($value)&quot;</dt> 
 
<dt>&quot;shift&quot;</dt> 
 
<dt>&quot;unshift ($value)&quot;</dt> 
 
<dt>&quot;delete ($index)&quot;</dt> 
 
<dt>&quot;sprintf ($format_string)&quot;</dt> 
 
<dt>&quot;slice (@indices)&quot;</dt> 
 
<dt>&quot;flatten&quot;</dt> 
 
<dt>&quot;flatten_deep ($depth)&quot;</dt> 
 
<dt>&quot;first&quot;</dt> 
 
<dt>&quot;last&quot;</dt> 

</dl> <h3>Indexed implementation</h3>
<dl> 
<dt>&quot;at ($index)&quot;</dt> 
 
<dt>&quot;put ($index, $value)&quot;</dt> 
 
<dt>&quot;exists ($index)&quot;</dt> 
 
<dt>&quot;keys&quot;</dt> 
 
<dt>&quot;values&quot;</dt> 
 
<dt>&quot;kv&quot;</dt> 
 
<dt>&quot;each&quot;</dt> 
 
<dt>&quot;each_key&quot;</dt> 
 
<dt>&quot;each_value&quot;</dt> 
 
<dt>&quot;each_n_values ($n, $callback)&quot;</dt> 

</dl> <h3>List implementation</h3>
<dl> 
<dt>&quot;head&quot;</dt> 
 
<dt>&quot;tail&quot;</dt> 
 
<dt>&quot;join (?$seperator)&quot;</dt> 
 
<dt>&quot;length&quot;</dt> 
 
<dt>&quot;map (\&amp;block)&quot;</dt> 
 
<dt>&quot;grep (\&amp;block)&quot;</dt> 
<dd>Note that, in both the above, $_ is in scope within the code block, as well as being passed as $_[0]. As per CORE::map and CORE::grep, $_ is an alias to the list value, so can be used to modify the list, viz:  <pre>    use Moose::Autobox;
    my $foo = [1, 2, 3];
    $foo-&gt;map( sub {$_++} );
    print $foo-&gt;dump;
    </pre> <p>yields</p>  <pre>   $VAR1 = [
             2,
             3,
             4
           ];
    </pre> </dd> 
<dt>&quot;reverse&quot;</dt> 
 
<dt>&quot;sort (?\&amp;block)&quot;</dt> 

</dl> <h3>Junctions</h3>
<dl> 
<dt>&quot;all&quot;</dt> 
 
<dt>&quot;any&quot;</dt> 
 
<dt>&quot;none&quot;</dt> 
 
<dt>&quot;one&quot;</dt> 
 
<dt>&quot;meta&quot;</dt> 
 
<dt>&quot;print&quot;</dt> 
 
<dt>&quot;say&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
