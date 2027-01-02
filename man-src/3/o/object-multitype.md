---
title: "Object::MultiType(3)"
name: "object-multitype"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-multitype/"
description: "Object::MultiType – Perl Objects as Hash, Array, Scalar, Code and Glob at the same time."
---

<p>Object::MultiType – Perl Objects as Hash, Array, Scalar, Code and Glob at the same time.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Object::MultiType ;
  my $scalar = 'abc' ;
  my @array  = qw(x y z);
  my %hash   = (A =&gt; 1 , B =&gt; 2) ;
  my $obj = Object::MultiType-&gt;new(
  scalar =&gt; \$scalar ,
  array  =&gt; \@array ,
  hash   =&gt; \%hash ,
  code   =&gt; sub{ return("I'm a sub ref!") ; }
  glob   =&gt; \*STDOUT ,
  ) ;
  
  print "Me as scalar: $obj\n" ;
  
  my $array_1 = $obj-&gt;[1] ;
  print "$array_1\n" ;
  
  my $hash_B = $obj-&gt;{B} ;
  print "$hash_B\n" ;
  
  my $hash = $$obj-&gt;hash ;
  foreach my $Key (sort keys %$hash ) {
    print "$Key = $$hash{$Key}\n" ;
  }
  
  &amp;$obj(args) ;</code></pre><h2>DESCRIPTION</h2>
<p>This module return an object that works like a Hash, Array, Scalar, Code and Glob object at the same time.</p>
<p>The usual way is to call it from your module at <b>new()</b>:</p>

<pre>  package FOO ;
  
  use Object::MultiType ;
  use vars qw(@ISA) ;
  @ISA = qw(Object::MultiType) ; ## Is good to 'Object::MultiType' be the last in @ISA!
  
  sub new {
    my $class = shift ;
    my $this = Object::MultiType-&gt;new() ;
    bless($this,$class) ;
  }
</pre> <h2>METHODS</h2>
<p>** See the methods of the Saver too.</p> <h3>new</h3>
<p><b>Arguments</b>:</p>
<dl> 
<dt>bool</dt> 
<dd>The <i>boolean</i> reference. Default: undef</dd> 
<dt>boolcode|boolsub</dt> 
<dd>Set the sub/function (CODE reference) that will return/generate the <i>boolean</i> value.</dd> 
<dt>scalar</dt> 
<dd>The SCALAR reference. If not sent a null SCALAR will be created.</dd> 
<dt>scalarcode|scalarsub</dt> 
<dd>Set the sub/function (CODE reference) that will return/generate the scalar data of the object.</dd> 
<dt>array</dt> 
<dd>The ARRAY reference. If not sent a null ARRAY will be created.</dd> 
<dt>hash</dt> 
<dd>The HASH reference. If not sent a null HASH will be created.</dd> 
<dt>code</dt> 
<dd>The CODE reference. If not sent a null sub{} will be created. <p>With this your object can be used as a sub reference:</p>  <pre>  my $multi = Object::MultiType-&gt;new( code =&gt; sub { print &quot;Args: @_\n&quot; ;} ) ;
  &amp;$multi();
    </pre> <p>Note that the first argument sent to the SUB is the object ($multi).</p> </dd> 
<dt>glob</dt> 
<dd>The GLOB (HANDLE) reference. If not sent a null GLOB will be created. <p>** Note that you can't use the default (null) GLOB created when you don't paste this argument! Since all the objects will share it, and was there just to avoid erros!</p> </dd> 
<dt>tiearray</dt> 
<dd>Package name to create a TIEARRAY. The argument $$this is sent to <b>tie()</b>. <p><b>tie()</b> is called as:</p>  <pre>  tie(@array,$args{tiearray},$$this) ;
    </pre> <p>Note that is hard to implement the tie methods for PUSH, POP, SHIFT, UNSHIFT, SPLICE... Unless you make just an alias to another array through the tie methods.</p> <p>** See <b>tiehash</b> too.</p> </dd> 
<dt>tiehash</dt> 
<dd>Package name to create a TIEHASH. The argument $$this is sent to <b>tie()</b>. <p><b>tie()</b> is called as:</p>  <pre>  tie(%hash,$args{tiehash},$$this) ;
    </pre> <p>** $$this (the Saver) is sent, and not $this, to avoid the break of DESTROY (auto reference).</p> <p>** $$this is a reference to the Saver object that save the SCALAR, ARRAY, HASH, CODE and GLOB.</p>  <pre>  sub TIEHASH {
    my $class = shift ;
    my $multi = shift ; ## $$this
    my $scalarref = $multi-&gt;scalar ; ## \${*$multi}
    my $arrayref  = $multi-&gt;array  ; ## \@{*$multi}
    my $hashref   = $multi-&gt;hash   ; ## \%{*$multi}
    
    my $this = { s =&gt; $scalarref , a =&gt; $arrayref , h =&gt; $hashref } ;
    bless($this,$class) ;
  }
    </pre> </dd> 
<dt>tiehandle</dt> 
<dd>Make the object works like a tied glob (TIEHANDLE). <p>If used with <i>glob</i> will <b>tie()</b> it. If <i>glob</i> is not sent a NULL GLOB is used:</p>  <pre>  my $multi = Object::MultiType-&gt;new(
  glob      =&gt; \*MYOUT ,               ## 'glob' is Optional.
  tiehandle =&gt; 'TieHandlePack' ,
  ) ;
    </pre> </dd> 
<dt>tieonuse</dt> 
<dd>The reference is only tied when it's used! So, the HASH, ARRAY or GLOB (handle) are only tied if/when they are accessed.</dd> 
<dt>nodefault</dt> 
<dd>If set to true tell to not create the default references inside the Saver, and it will have only the references paste (scalar, array, hash, code, glob). <p>** This is good to save memory.</p> </dd>
</dl> <h3>is_saver</h3>
<p>Return 0. Good to see if what you have is the Saver or the MultiType object.</p> <h2>SAVER</h2>
<p>The MultiType object has a Saver object (Object::MultiType::Saver), that save all the different data type (references). This saver can be accessed from the main object:</p>

<pre>  my $multi = Object::MultiType-&gt;new() ;
  
  my $saver = $$multi ;
  print $saver-&gt;scalar ;
</pre>
<p><b>If you want to save attributes in your Object and you use </b><b><i>tiehash</i></b><b>, you can't set attributes directly in the MultiType object</b>!:</p>

<pre>  sub new {
    my $class = shift ;
    my $this = Object::MultiType-&gt;new(tiehash =&gt; 'TieHashPack') ;
    ## Dont do that! This will call the STORE() at TIEHASH, and not save it in the object:
    $this-&gt;{flagx} = 1 ;
    
    bless($this,$class) ;
  }
</pre>
<p>So, if you use tiehash and want to save attributes (outside tie) use that:</p>

<pre>    ## This save the attribute inside the Saver:
    $$this-&gt;{flagx} = 1 ;
</pre>
<p>Note that this set an attribute in the saver, and it has their own attributes!</p>

<pre>  ## $saver = $$this ;
  $saver-&gt;{s} ## the sacalar ref.
  $saver-&gt;{a} ## the array ref.
  $saver-&gt;{h} ## the hash ref.
  $saver-&gt;{c} ## the code ref.  
  $saver-&gt;{g} ## the glob ref.
</pre>
<p>** See <i>&quot;Direct access to the data types&quot;</i>.</p> <h2>DESTROY</h2>
<p>When the object is DESTROIED, the Saver inside it is cleanned, so the tied objects can be DESTROIED automatically too.</p> <h2>Direct access to the data types</h2>
<p>To access directly the reference of the different data types (SCALAR, ARRAY, HASH, CODE &amp; GLOB) use:</p>

<pre>  my $multi = Object::MultiType-&gt;new() ;
  my $saver = $$multi ;
  my $scalarref = $saver-&gt;scalar ; ## $saver-&gt;{s}
  my $arrayref  = $saver-&gt;array  ; ## $saver-&gt;{a}
  my $hashref   = $saver-&gt;hash   ; ## $saver-&gt;{h}
  my $coderef   = $saver-&gt;code   ; ## $saver-&gt;{c}
  my $globeref  = $saver-&gt;glob   ; ## $saver-&gt;{g}
  
  ## You can access the Saver directly from the main object:
  $$multi-&gt;hash  ;
</pre>
<p>Setting the data:</p>

<pre>  $saver-&gt;set_bool( 1 ) ;
  $saver-&gt;set_scalar( 'xyz' ) ;
  $saver-&gt;set_array( [qw(x y z)] ) ;
  $saver-&gt;set_hash( {X =&gt; 1} ) ;
  $saver-&gt;set_code( sub{ print &quot;XYZ\n&quot; ; } ) ;
  $saver-&gt;set_glob( \*STDOUT ) ;
</pre> <h2>As SCALAR</h2>
<p>You can use it as SCALAR when you put it inside quotes or make a copy of it:</p>

<pre>  my $multi = Object::MultiType-&gt;new( scalar =&gt; 'Foo' ) ;
  ## Quote:
  print &quot;Me as scalar: $multi\n&quot; ;
  
  ## Copy:
  my $str = $multi ;
  $str .= '_x' ; ## Copy made when you change it! Until that $str works like $multi.
  print &quot;$str\n&quot; ;
</pre>
<p>using the argument <b>scalarsub</b> you can use a function that will generate the scalar data, in the place of a reference to a SCALAR:</p>

<pre>  my $multi = Object::MultiType-&gt;new(scalarsub =&gt; sub{ return 'generated data' ;} ) ;
  
  print &quot;My scalar have $multi!\n&quot; ;
</pre> <h2>As ARRAY</h2>
<p>You can use it as ARRAY directly from the object:</p>

<pre>  my $multi = Object::MultiType-&gt;new( array =&gt; [qw(FOO BAR)] ) ;
  my $array_0 = $multi-&gt;[0] ;
  $multi-&gt;[1] = 'foo' ;
</pre> <h2>As HASH</h2>
<p>You can use it as HASH directly from the object:</p>

<pre>  my $multi = Object::MultiType-&gt;new( hash =&gt; {key =&gt; 'foo'} ) ;
  my $k = $multi-&gt;{key} ;
  $multi-&gt;{foo} = 'bar' ;
</pre> <h2>With TIE</h2>
<p>To use your ARRAY and HASH part tied, you can paste the reference already tied of the HASH or ARRAY, or use the arguments tiehash and tiearray at <b>new()</b>:</p>

<pre>  ## Using the reference:
  my %hash ;
  tie(%hash,'TieHash') ;
  my $multi = Object::MultiType-&gt;new(hash =&gt; \%hash) ;
  
  ## Or using directly the argument:
  my $multi = Object::MultiType-&gt;new(tiehash =&gt; 'TieHashPack') ;
</pre>
<p>Note that using tiehash or tiearray is better, since your tied HASH or ARRAY can see the object Saver and the other data type of it. <b>See the method </b><b>new()</b><b> and their arguments</b>.</p>
<p>Here's an example of a TieHash package that is called from Object::MultiType-&gt;<b>new()</b>:</p>

<pre>  ## The call inside Object::MultiType-&gt;new():
  tie(%hash,$args{tiehash},$$this) ;
  
  ## The package:
  package TieHash ;
  
  sub TIEHASH {
      my $class = shift ;
      my $Saver = shift ; ## Object::MultiType paste as $$this (only the Saver) to avoid break of DESTROY!
                          ## $this = Object::MultiType &gt;&gt; $$this = Object::MultiType::Saver
  
      my $scalarref = $Saver-&gt;scalar ;
      my $arrayref  = $Saver-&gt;array  ;
      ## Note that $Saver-&gt;hash will return the tied hash, and is not needed here!
      ## my $hashref   = $Saver-&gt;hash ;
      
      ## Saving the references inside the TIE object:
      my $this = { scalar =&gt; $scalarref , array =&gt; $arrayref , hash =&gt; {} } ;
            
      bless($this,$class) ;
  }
  
  sub FETCH    { my $this = shift ; return( 'key' ) ;}
  
  sub NEXTKEY  { my $this = shift ; return( 'key' ) ;}
  
  sub STORE    { my $this = shift ; $this-&gt;{hash}{$_[0]} = $_[1] }
  
  sub DELETE   { my $this = shift ; delete $this-&gt;{hash}{$_[0]} }
  
  sub CLEAR    { my $this = shift ; $this-&gt;{hash} = {} ;}
  
  sub EXISTS   { my $this = shift ; defined $this-&gt;{hash}{$_[0]} ;}
  
  sub FIRSTKEY { my $this = shift ; (sort keys %{$this-&gt;{hash}} )[0] }
  
  sub DESTROY  {}
</pre>
<p><b>Using tiehash, you need to save the attributes in the Saver, or you call the </b><b>tie()</b><b></b>.</p>

<pre>    $$this-&gt;{flagx} = 1 ;
</pre> <h2>Object::MultiType::Saver</h2>
<p>This is a litte package where the Saver objects are created. It will save the data types (SCALAR, ARRAY, HASH, CODE &amp; GLOB) of the main objects (Object::MultiType).</p>
<p><b>METHODS:</b></p> <h3>is_saver</h3>
<p>Return 1. Good to see if what you have is the Saver or the MultiType object.</p> <h3>bool</h3>
<p>Return the BOOL reference inside the Saver.</p> <h3>scalar</h3>
<p>Return the SCALAR reference inside the Saver.</p> <h3>array</h3>
<p>Return the ARRAY reference inside the Saver.</p> <h3>hash</h3>
<p>Return the HASH reference inside the Saver.</p> <h3>code</h3>
<p>Return the CODE/sub reference inside the Saver.</p> <h3>glob</h3>
<p>Return the GLOB/HANDLE reference inside the Saver.</p> <h3>set_bool</h3>
<p>Set the boolean reference inside the Saver.</p> <h3>set_scalar</h3>
<p>Set the SCALAR reference inside the Saver.</p> <h3>set_array</h3>
<p>Set the ARRAY reference inside the Saver.</p> <h3>set_hash</h3>
<p>Set the HASH reference inside the Saver.</p> <h3>set_code</h3>
<p>Set the CODE/sub reference inside the Saver.</p> <h3>set_glob</h3>
<p>Set the GLOB/HANDLE reference inside the Saver.</p> <h3>clean</h3>
<p>Clean all the references saved in the Saver.</p> <h2>SEE ALSO</h2>
<p>overload, perltie, Scalar::Util.</p>
<p>This module/class was created for XML::Smart.</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
