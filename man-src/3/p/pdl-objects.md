---
title: "PDL::Objects(3)"
name: "pdl-objects"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-objects/"
description: "PDL::Objects – Object-orientation, what it is and how to exploit it"
---

<p>PDL::Objects -- Object-orientation, what it is and how to exploit it</p> <h2>DESCRIPTION</h2>
<p>This describes how to subclass PDL objects for fun and profit.</p> <h3>Why subclass?</h3>
<p>There are basically two reasons for subclassing ndarrays. The first is simply that you want to be able to use your own routines like</p>

<pre>  $ndarray-&gt;something
</pre>
<p>but don't want to mess up the PDL namespace (a worthy goal, indeed!). The other is that you wish to provide special handling of some functions or more information about the data the ndarray contains. The first case you can do with</p>

<pre>  package BAR;
  our @ISA=qw/PDL/;
  sub foo {my($this) = @_; fiddle;}
  package main;
  $x = BAR-&gt;pdl(5);
  $x-&gt;foo;
</pre>
<p>However, because a PDL object is an opaque reference to a C struct, it is not instantly possible to extend the PDL class by e.g. extra data via subclassing.</p> <h3>Perl values into underlying C values</h3>
<p>&quot;typemap&quot;s turns Perl values into the C entities needed by the C code. PDL's one uses &quot;SvPDLV&quot; to extract a &quot;pdl*&quot; from a Perl value. That knows how to deal with:</p>
<ul> <li>&quot;simple&quot; blessed scalars that have a C pointer</li> <li>blessed hash-refs that have a &quot;PDL&quot; member that's a C pointer as above</li> <li>blessed hash-refs that have a &quot;PDL&quot; member that's a Perl code-ref. It will be called, and is expected to return an ndarray that conforms to one of cases 1-2 or 4-5 above. As of 2.094, the original hash-ref will be passed as the first argument. This means you can give a method as shown below, rather than needing to make a closure each time. Example from <i>t/subclass.t</i>:  <pre>  package PDL::Derived2;
  # This is a array of ones of dim 'Coeff'
  # All that is stored initially is &quot;Coeff&quot;, the
  # PDL array is only realised when a boring PDL
  # function is called on it. One can imagine methods
  # in PDL::Derived2 doing manipulation on the Coeffs
  # rather than actualizing the data.
  our @ISA = qw/PDL/;
  sub new {
    my $class = shift;
    bless {
      Coeff=&gt;shift,
      PDL=&gt;\&amp;cache,
      SomethingElse=&gt;42,
    }, $class;
  }
  # Actualize the value (demonstrating cacheing)
  # One can imagine expiring the cache if say, Coeffs change
  sub cache {
    my $self = shift;
    return $self-&gt;{Cache} if exists $self-&gt;{Cache};
    $self-&gt;{Cache} = PDL-&gt;ones(@$self{qw(Coeff Coeff)})+2;
  }
    </pre> </li> <li>&quot;simple&quot; Perl data, either a scalar or an array-reference</li> <li>blessed hash-refs that are a Math::Complex (or subclass) object - special case of the &quot;scalar&quot; above</li>
</ul>
<p>The rest of this document deals with the second case above.</p> <h3>Inheritance</h3>
<p>To enable subclassing, make a package and bless a hash-ref into it with a &quot;PDL&quot; member. Make that package inherit from &quot;PDL&quot;, and redefine the method &quot;initialize&quot;.</p>

<pre>  package FOO;
  our ISA = qw(PDL::Hash);
  sub initialize {
    my $class = shift;
    my $self = $class-&gt;SUPER::initialize(@_);
    $self-&gt;{creation_time} = time(); # necessary extension :-)
    $self;
  }
</pre>
<p>All PDL constructors will call <b>initialize()</b> to make sure that your extensions are added by <i>all</i> PDL constructors automatically.</p>
<p>Do remember that if you subclass a class that is subclassed from an ndarray, you need to call &quot;SUPER::initialize&quot;. Make sure it is callable as an instance method, e.g. by copying data from $class if ref $class is true.</p> <h3>Examples</h3>
<p>You can find some simple examples of PDL subclassing in the PDL distribution test-case files. Look in <i>t/subclass.t</i>.</p> <h3>Output Auto-Creation and Subclassed Objects</h3>
<p>For PDL Functions where the output is created and returned, PDL will call the subclassed object's &quot;initialize&quot; method on either instance or class to create the output object. (See PDL::Indexing for a discussion on Output Auto-Creation.) This behavior is summarized as follows:</p>
<p>PDL will call &quot;initialize&quot; on the first input argument if it is an object, else on &quot;PDL&quot; to create the output object. In the spirit of the Perl philosophy of making <i>Easy Things Easy</i>, this behavior enables PDL-subclassed objects to be written without having to overload the many simple PDL functions in this category.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Karl Glazebrook (kgb@aaoepp.aao.gov.au), Tuomas J. Lukka, (lukka@husc.harvard.edu) and Christian Soeller (c.soeller@auckland.ac.nz) 2000. All rights reserved. There is no warranty. You are allowed to copy this on the same terms as Perl itself.</p>
