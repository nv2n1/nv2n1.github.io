---
title: "Moose::Cookbook::Basics::Genome_OverloadingSubtypesAndCoercion(3)"
name: "moose-cookbook-basics-genome_overloadingsubtypesandcoercion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-genome_overloadingsubtypesandcoercion/"
description: "Moose::Cookbook::Basics::Genome_OverloadingSubtypesAndCoercion – Operator overloading, subtypes, and coercion"
---

<p>Moose::Cookbook::Basics::Genome_OverloadingSubtypesAndCoercion – Operator overloading, subtypes, and coercion</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Human;
  use Moose;
  use Moose::Util::TypeConstraints;
  subtype 'Sex'
      =&gt; as 'Str'
      =&gt; where { $_ =~ m{^[mf]$}s };
  has 'sex'    =&gt; ( is =&gt; 'ro', isa =&gt; 'Sex', required =&gt; 1 );
  has 'mother' =&gt; ( is =&gt; 'ro', isa =&gt; 'Human' );
  has 'father' =&gt; ( is =&gt; 'ro', isa =&gt; 'Human' );
  use overload '+' =&gt; \&amp;_overload_add, fallback =&gt; 1;
  sub _overload_add {
      my ( $one, $two ) = @_;
      die('Only male and female humans may create children')
          if ( $one-&gt;sex() eq $two-&gt;sex() );
      my ( $mother, $father )
          = ( $one-&gt;sex eq 'f' ? ( $one, $two ) : ( $two, $one ) );
      my $sex = 'f';
      $sex = 'm' if ( rand() &gt;= 0.5 );
      return Human-&gt;new(
          sex    =&gt; $sex,
          mother =&gt; $mother,
          father =&gt; $father,
      );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This Moose cookbook recipe shows how operator overloading, coercion, and subtypes can be used to mimic the human reproductive system (well, the selection of genes at least).</p> <h2>INTRODUCTION</h2>
<p>Our &quot;Human&quot; class uses operator overloading to allow us to &quot;add&quot; two humans together and produce a child. Our implementation does require that the two objects be of opposite sex. Remember, we're talking about biological reproduction, not marriage.</p>
<p>While this example works as-is, we can take it a lot further by adding genes into the mix. We'll add the two genes that control eye color, and use overloading to combine the genes from the parent to model the biology.</p> <h3>What is Operator Overloading?</h3>
<p>Overloading is <i>not</i> a Moose-specific feature. It's a general OO concept that is implemented in Perl with the &quot;overload&quot; pragma. Overloading lets objects do something sane when used with Perl's built in operators, like addition (&quot;+&quot;) or when used as a string.</p>
<p>In this example we overload addition so we can write code like &quot;$child = $mother + $father&quot;.</p> <h2>GENES</h2>
<p>There are many genes which affect eye color, but there are two which are most important, <i>gey</i> and <i>bey2</i>. We will start by making a class for each gene.</p> <h3>Human::Gene::bey2</h3>
<pre>  package Human::Gene::bey2;
  use Moose;
  use Moose::Util::TypeConstraints;
  type 'bey2_color' =&gt; where { $_ =~ m{^(?:brown|blue)$} };
  has 'color' =&gt; ( is =&gt; 'ro', isa =&gt; 'bey2_color' );
</pre>
<p>This class is trivial. We have a type constraint for the allowed colors, and a &quot;color&quot; attribute.</p> <h3>Human::Gene::gey</h3>
<pre>  package Human::Gene::gey;
  use Moose;
  use Moose::Util::TypeConstraints;
  type 'gey_color' =&gt; where { $_ =~ m{^(?:green|blue)$} };
  has 'color' =&gt; ( is =&gt; 'ro', isa =&gt; 'gey_color' );
</pre>
<p>This is nearly identical to the &quot;Humane::Gene::bey2&quot; class, except that the <i>gey</i> gene allows for different colors.</p> <h2>EYE COLOR</h2>
<p>We could just give four attributes (two of each gene) to the &quot;Human&quot; class, but this is a bit messy. Instead, we'll abstract the genes into a container class, &quot;Human::EyeColor&quot;. Then a &quot;Human&quot; can have a single &quot;eye_color&quot; attribute.</p>

<pre>  package Human::EyeColor;
  use Moose;
  use Moose::Util::TypeConstraints;
  coerce 'Human::Gene::bey2'
      =&gt; from 'Str'
          =&gt; via { Human::Gene::bey2-&gt;new( color =&gt; $_ ) };
  coerce 'Human::Gene::gey'
      =&gt; from 'Str'
          =&gt; via { Human::Gene::gey-&gt;new( color =&gt; $_ ) };
  has [qw( bey2_1 bey2_2 )] =&gt;
      ( is =&gt; 'ro', isa =&gt; 'Human::Gene::bey2', coerce =&gt; 1 );
  has [qw( gey_1 gey_2 )] =&gt;
      ( is =&gt; 'ro', isa =&gt; 'Human::Gene::gey', coerce =&gt; 1 );
</pre>
<p>The eye color class has two of each type of gene. We've also created a coercion for each class that coerces a string into a new object. Note that a coercion will fail if it attempts to coerce a string like &quot;indigo&quot;, because that is not a valid color for either type of gene.</p>
<p>As an aside, you can see that we can define several identical attributes at once by supplying an array reference of names as the first argument to &quot;has&quot;.</p>
<p>We also need a method to calculate the actual eye color that results from a set of genes. The <i>bey2</i> brown gene is dominant over both blue and green. The <i>gey</i> green gene is dominant over blue.</p>

<pre>  sub color {
      my ($self) = @_;
      return 'brown'
          if ( $self-&gt;bey2_1-&gt;color() eq 'brown'
          or $self-&gt;bey2_2-&gt;color() eq 'brown' );
      return 'green'
          if ( $self-&gt;gey_1-&gt;color() eq 'green'
          or $self-&gt;gey_2-&gt;color() eq 'green' );
      return 'blue';
  }
</pre>
<p>We'd like to be able to treat a &quot;Human::EyeColor&quot; object as a string, so we define a string overloading for the class:</p>

<pre>  use overload '&quot;&quot;' =&gt; \&amp;color, fallback =&gt; 1;
</pre>
<p>Finally, we need to define overloading for addition. That way we can add together two &quot;Human::EyeColor&quot; objects and get a new one with a new (genetically correct) eye color.</p>

<pre>  use overload '+' =&gt; \&amp;_overload_add, fallback =&gt; 1;
  sub _overload_add {
      my ( $one, $two ) = @_;
      my $one_bey2 = 'bey2_' . _rand2();
      my $two_bey2 = 'bey2_' . _rand2();
      my $one_gey = 'gey_' . _rand2();
      my $two_gey = 'gey_' . _rand2();
      return Human::EyeColor-&gt;new(
          bey2_1 =&gt; $one-&gt;$one_bey2-&gt;color(),
          bey2_2 =&gt; $two-&gt;$two_bey2-&gt;color(),
          gey_1  =&gt; $one-&gt;$one_gey-&gt;color(),
          gey_2  =&gt; $two-&gt;$two_gey-&gt;color(),
      );
  }
  sub _rand2 {
      return 1 + int( rand(2) );
  }
</pre>
<p>When two eye color objects are added together, the _overload_add() method will be passed two &quot;Human::EyeColor&quot; objects. These are the left and right side operands for the &quot;+&quot; operator. This method returns a new &quot;Human::EyeColor&quot; object.</p> <h2>ADDING EYE COLOR TO &quot;Human&quot;s</h2>
<p>Our original &quot;Human&quot; class requires just a few changes to incorporate our new &quot;Human::EyeColor&quot; class.</p>

<pre>  use List::Util 1.56 qw( mesh );
  coerce 'Human::EyeColor'
      =&gt; from 'ArrayRef'
      =&gt; via { my @genes = qw( bey2_1 bey2_2 gey_1 gey_2 );
               return Human::EyeColor-&gt;new( mesh ( \@genes, $_ ) ); };
  has 'eye_color' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Human::EyeColor',
      coerce   =&gt; 1,
      required =&gt; 1,
  );
</pre>
<p>We also need to modify _overload_add() in the &quot;Human&quot; class to account for eye color:</p>

<pre>  return Human-&gt;new(
      sex       =&gt; $sex,
      eye_color =&gt; ( $one-&gt;eye_color() + $two-&gt;eye_color() ),
      mother    =&gt; $mother,
      father    =&gt; $father,
  );
</pre> <h2>CONCLUSION</h2>
<p>The three techniques we used, overloading, subtypes, and coercion, combine to provide a powerful interface.</p>
<p>If you'd like to learn more about overloading, please read the documentation for the overload pragma.</p>
<p>To see all the code we created together, take a look at <i>t/recipes/basics_genome_overloadingsubtypesandcoercion.t</i>.</p> <h2>NEXT STEPS</h2>
<p>Had this been a real project we'd probably want:</p>
<dl> 
<dt>Better Randomization with Crypt::Random</dt> 
 
<dt>Characteristic Base Class</dt> 
 
<dt>Mutating Genes</dt> 
 
<dt>More Characteristics</dt> 
 
<dt>Artificial Life</dt> 

</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This work is licensed under a Creative Commons Attribution 3.0 Unported License.</p>
<p>License details are at: &lt;http://creativecommons.org/licenses/by/3.0/&gt;</p>
