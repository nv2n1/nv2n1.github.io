---
title: "Catmandu::Fix::Bind(3)"
name: "catmandu-fix-bind"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind/"
description: "Catmandu::Fix::Bind – a wrapper for Catmandu::Fix-es"
---

<p>Catmandu::Fix::Bind – a wrapper for Catmandu::Fix-es</p> <h2>SYNOPSIS</h2>
<pre><code>  package Catmandu::Fix::Bind::demo;
  use Moo;
  with 'Catmandu::Fix::Bind';
  sub bind {
    my ($self,$data,$code,$name) = @_;
    warn "executing $name";
    $code-&gt;($data);
  }
  # in your fix script you can now write
  do
     demo()
     fix1()
     fix2()
     fix3()
  end
  # this will execute all the fixes as expected, and print to STDERR the following messages
  executing fix1
  executing fix2
  executing fix3</code></pre><h2>DESCRIPTION</h2>
<p>Bind is a package that wraps Catmandu::Fix-es and other Catmandu::Bind-s together. This gives the programmer further control on the excution of fixes. With Catmandu::Fix::Bind you can simulate the 'before', 'after' and 'around' modifiers as found in Moo or Dancer.</p>
<p>To wrap Fix functions, the Fix language introduces the 'do' statement:</p>

<pre>  do BIND
     FIX1
     FIX2
     FIX3
  end
</pre>
<p>where BIND is a implementation of Catmandu::Fix::Bind and FIX1,...,FIXn are Catmandu::Fix functions.</p>
<p>In the example above the BIND will wrap FIX1, FIX2 and FIX3. BIND will first wrap the record data using its 'unit' method and send the data sequentially to each FIX which can make inline changes to the record data. In pseudo-code this will look like:</p>

<pre>  $bind_data = $bind-&gt;unit($data);
  $bind_data = $bind-&gt;bind($bind_data, $fix1);
  $bind_data = $bind-&gt;bind($bind_data, $fix2);
  $bind_data = $bind-&gt;bind($bind_data, $fix3);
  return $data;
 An alternative form exists, 'doset' which will overwrite the record data with results of the last
 fix.
  doset BIND
        FIX1
        FIX2
        FIX3
  end
</pre>
<p>Will result in a pseudo code like:</p>

<pre>  $bind_data = $bind-&gt;unit($data);
  $bind_data = $bind-&gt;bind($bind_data, $fix1);
  $bind_data = $bind-&gt;bind($bind_data, $fix2);
  $bind_data = $bind-&gt;bind($bind_data, $fix3);
  return $bind_data;
</pre>
<p>A Catmandu::Fix::Bind needs to implement two methods: 'unit' and 'bind'.</p> <h2>METHODS</h2> <h3>unit($data)</h3>
<p>The unit method receives a Perl $data HASH and should return it, possibly converted to a new type. The 'unit' method is called before all Fix methods are executed. A trivial, but verbose, implementation of 'unit' is:</p>

<pre>  sub unit {
      my ($self,$data) = @_;
      my $wrapped_data = $data;
      return $wrapped_data;
  }
</pre> <h3>bind($wrapped_data,$code)</h3>
<p>The bind method is executed for every Catmandu::Fix method in the fix script. It receives the $wrapped_data (wrapped by 'unit'), the fix method as anonymous subroutine and the name of the fix. It should return data with the same type as returned by 'unit'. A trivial, but verbose, implementaion of 'bind' is:</p>

<pre>  sub bind {
    my ($self,$wrapped_data,$code) = @_;
    my $data = $wrapped_data;
    $data = $code-&gt;($data);
    # we don't need to wrap it again because the $data and $wrapped_data have the same type
    $data;
  }
</pre> <h2>REQUIREMENTS</h2>
<p>Bind modules are simplified implementations of Monads. They should answer the formal definition of Monads, codified in 3 monadic laws:</p> <h3>left unit: unit acts as a neutral element of bind</h3>
<pre>   my $monad = Catmandu::Fix::Bind-&gt;demo();
   # bind(unit(data), coderef) == unit(coderef(data))
   $monad-&gt;bind( $monad-&gt;unit({foo=&gt;'bar'}) , $coderef) == $monad-&gt;unit($coderef-&gt;({foo=&gt;'bar'}));
</pre> <h3>right unit: unit act as a neutral element of bind</h3>
<pre>   # bind(unit(data), unit) == unit(data)
   $monad-&gt;bind( $monad-&gt;unit({foo=&gt;'bar'}) , sub { $monad-&gt;unit(shift) } ) == $monad-&gt;unit({foo=&gt;'bar'});
</pre> <h3>associative: chaining bind blocks should have the same effect as nesting them</h3>
<pre>   # bind(bind(unit(data),f),g) == bind(unit(data), sub { return bind(unit(f(data)),g) } )
   my $f = sub { my $data = shift; $data-&gt;{demo} = 1 ; $data };
   my $g = sub { my $data = shift; $data-&gt;{demo} += 1 ; $data};
   $monad-&gt;bind( $monad-&gt;bind( $monad-&gt;unit({}) , f ) , g ) ==
     $monad-&gt;bind( $monad-&gt;unit({}) , sub { my $data = shift; $monad-&gt;bind($monad-&gt;unit($f-&gt;($data)), $g ); $data; });
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind::identity, Catmandu::Fix::Bind::benchmark</p>
