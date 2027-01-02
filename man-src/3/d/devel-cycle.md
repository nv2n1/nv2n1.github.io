---
title: "Devel::Cycle(3)"
name: "devel-cycle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cycle/"
description: "Devel::Cycle – Find memory cycles in objects"
---

<p>Devel::Cycle – Find memory cycles in objects</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use Devel::Cycle;
  my $test = {fred   =&gt; [qw(a b c d e)],
            ethel  =&gt; [qw(1 2 3 4 5)],
            george =&gt; {martha =&gt; 23,
                       agnes  =&gt; 19}
           };
  $test-&gt;{george}{phyllis} = $test;
  $test-&gt;{fred}[3]      = $test-&gt;{george};
  $test-&gt;{george}{mary} = $test-&gt;{fred};
  find_cycle($test);
  exit 0;
  # output:
  Cycle (1):
                        $A-&gt;{'george'} =&gt; \%B
                       $B-&gt;{'phyllis'} =&gt; \%A
  Cycle (2):
                        $A-&gt;{'george'} =&gt; \%B
                          $B-&gt;{'mary'} =&gt; \@A
                               $A-&gt;[3] =&gt; \%B
  Cycle (3):
                          $A-&gt;{'fred'} =&gt; \@A
                               $A-&gt;[3] =&gt; \%B
                       $B-&gt;{'phyllis'} =&gt; \%A
  Cycle (4):
                          $A-&gt;{'fred'} =&gt; \@A
                               $A-&gt;[3] =&gt; \%B
                          $B-&gt;{'mary'} =&gt; \@A
  
  # you can also check weakened references
  weaken($test-&gt;{george}-&gt;{phyllis});
  find_weakened_cycle($test);
  exit 0;
  # output:
  
  Cycle (1):
                        $A-&gt;{'george'} =&gt; \%B                           
                          $B-&gt;{'mary'} =&gt; \@C                           
                               $C-&gt;[3] =&gt; \%B                           
  Cycle (2):
                        $A-&gt;{'george'} =&gt; \%B                           
                   w-&gt; $B-&gt;{'phyllis'} =&gt; \%A                           
  Cycle (3):
                          $A-&gt;{'fred'} =&gt; \@C                           
                               $C-&gt;[3] =&gt; \%B                           
                          $B-&gt;{'mary'} =&gt; \@C                           
  Cycle (4):
                          $A-&gt;{'fred'} =&gt; \@C                           
                               $C-&gt;[3] =&gt; \%B                           
                   w-&gt; $B-&gt;{'phyllis'} =&gt; \%A</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple developer's tool for finding circular references in objects and other types of references. Because of Perl's reference-count based memory management, circular references will cause memory leaks.</p> <h3>EXPORT</h3>
<p>The <b>find_cycle()</b> and <b>find_weakened_cycle()</b> subroutine are exported by default.</p>
<dl> 
<dt>find_cycle($object_reference,[$callback])</dt> 
<dd>The <b>find_cycle()</b> function will traverse the object reference and print a report to STDOUT identifying any memory cycles it finds. <p>If an optional callback code reference is provided, then this callback will be invoked on each cycle that is found. The callback will be passed an array reference pointing to a list of lists with the following format:</p>  <pre> $arg = [ ['REFTYPE',$index,$reference,$reference_value],
          ['REFTYPE',$index,$reference,$reference_value],
          ['REFTYPE',$index,$reference,$reference_value],
           ...
        ]
    </pre> <p>Each element in the array reference describes one edge in the memory cycle. 'REFTYPE' describes the type of the reference and is one of 'SCALAR','ARRAY' or 'HASH'. $index is the index affected by the reference, and is undef for a scalar, an integer for an array reference, or a hash key for a hash. $reference is the memory reference, and $reference_value is its dereferenced value. For example, if the edge is an ARRAY, then the following relationship holds:</p>  <pre>   $reference-&gt;[$index] eq $reference_value
    </pre> <p>The first element of the array reference is the $object_reference that you passed to <b>find_cycle()</b> and may not be directly involved in the cycle.</p> <p>If a reference is a weak ref produced using Scalar::Util's <b>weaken()</b> function then it won't contribute to cycles.</p> </dd> 
<dt>find_weakened_cycle($object_reference,[$callback])</dt> 
<dd>The <b>find_weakened_cycle()</b> function will traverse the object reference and print a report to STDOUT identifying any memory cycles it finds, <i>including</i> any weakened cycles produced using Scalar::Util's <b>weaken()</b>. <p>If an optional callback code reference is provided, then this callback will be invoked on each cycle that is found. The callback will be passed an array reference pointing to a list of lists with the following format:</p>  <pre> $arg = [ ['REFTYPE',$index,$reference,$reference_value,$is_weakened],
          ['REFTYPE',$index,$reference,$reference_value,$is_weakened],
          ['REFTYPE',$index,$reference,$reference_value,$is_weakened],
           ...
        ]
    </pre> <p>Each element in the array reference describes one edge in the memory cycle. 'REFTYPE' describes the type of the reference and is one of 'SCALAR','ARRAY' or 'HASH'. $index is the index affected by the reference, and is undef for a scalar, an integer for an array reference, or a hash key for a hash. $reference is the memory reference, and $reference_value is its dereferenced value. $is_weakened is a boolean specifying if the reference is weakened or not. For example, if the edge is an ARRAY, then the following relationship holds:</p>  <pre>   $reference-&gt;[$index] eq $reference_value
    </pre> <p>The first element of the array reference is the $object_reference that you passed to <b>find_cycle()</b> and may not be directly involved in the cycle.</p> </dd>
</dl> <h3>Cycle Report Formats</h3>
<p>The default callback prints out a trace of each cycle it finds. You can control the format of the trace by setting the package variable $Devel::Cycle::FORMATTING to one of &quot;raw,&quot; &quot;cooked,&quot; or &quot;roasted&quot;.</p>
<p>The &quot;raw&quot; format prints out anonymous memory references using standard Perl memory location nomenclature. For example, a &quot;Foo::Bar&quot; object that points to an ordinary hash will appear in the trace like this:</p>

<pre>        Foo::Bar=HASH(0x8124394)-&gt;{'phyllis'} =&gt; HASH(0x81b4a90)
</pre>
<p>The &quot;cooked&quot; format (the default), uses short names for anonymous memory locations, beginning with &quot;A&quot; and moving upward with the magic ++ operator. This leads to a much more readable display:</p>

<pre>        $Foo::Bar=B-&gt;{'phyllis'} =&gt; \%A
</pre>
<p>The &quot;roasted&quot; format is similar to the &quot;cooked&quot; format, except that object references are formatted slightly differently:</p>

<pre>        $Foo::Bar::B-&gt;{'phyllis'} =&gt; \%A
</pre>
<p>If a reference is a weakened ref, then it will have a 'w-&gt;' prepended to it, like this:</p>

<pre>        w-&gt; $Foo::Bar::B-&gt;{'phyllis'} =&gt; \%A
</pre>
<p>For your convenience, $Devel::Cycle::FORMATTING can be imported:</p>

<pre>       use Devel::Cycle qw(:DEFAULT $FORMATTING);
       $FORMATTING = 'raw';
</pre>
<p>Alternatively, you can control the formatting at compile time by passing one of the options -raw, -cooked, or -roasted to &quot;use&quot; as illustrated here:</p>

<pre>  use Devel::Cycle -raw;
</pre> <h3>Code references (closures)</h3>
<p>If the PadWalker module is installed, Devel::Cycle will also report cycles in code closures. If PadWalker is not installed and Devel::Cycle detects a CODE reference in one of the data structures, it will warn (once per data structure) that it cannot inspect the CODE unless PadWalker is available. You can turn this warning off by passing -quiet to Devel::Cycle at compile time:</p>

<pre> use Devel::Cycle -quiet;
</pre> <h2>SEE ALSO</h2>
<p>Test::Memory::Cycle Devel::Leak Scalar::Util</p> <h2>DEVELOPING</h2>
<p>https://github.com/lstein/Devel-Cycle. Please contribute to the code base by sending pull requests. Use GitHub for bug reports and feature requests.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, &lt;lincoln.stein@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2014 by Lincoln Stein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
