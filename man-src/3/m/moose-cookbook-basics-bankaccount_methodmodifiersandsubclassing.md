---
title: "Moose::Cookbook::Basics::BankAccount_MethodModifiersAndSubclassing(3)"
name: "moose-cookbook-basics-bankaccount_methodmodifiersandsubclassing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-bankaccount_methodmodifiersandsubclassing/"
description: "Moose::Cookbook::Basics::BankAccount_MethodModifiersAndSubclassing – Demonstrates the use of method modifiers in a subclass"
---

<p>Moose::Cookbook::Basics::BankAccount_MethodModifiersAndSubclassing – Demonstrates the use of method modifiers in a subclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package BankAccount;
  use Moose;
  has 'balance' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw', default =&gt; 0 );
  sub deposit {
      my ( $self, $amount ) = @_;
      $self-&gt;balance( $self-&gt;balance + $amount );
  }
  sub withdraw {
      my ( $self, $amount ) = @_;
      my $current_balance = $self-&gt;balance();
      ( $current_balance &gt;= $amount )
          || confess "Account overdrawn";
      $self-&gt;balance( $current_balance - $amount );
  }
  package CheckingAccount;
  use Moose;
  extends 'BankAccount';
  has 'overdraft_account' =&gt; ( isa =&gt; 'BankAccount', is =&gt; 'rw' );
  before 'withdraw' =&gt; sub {
      my ( $self, $amount ) = @_;
      my $overdraft_amount = $amount - $self-&gt;balance();
      if ( $self-&gt;overdraft_account &amp;&amp; $overdraft_amount &gt; 0 ) {
          $self-&gt;overdraft_account-&gt;withdraw($overdraft_amount);
          $self-&gt;deposit($overdraft_amount);
      }
  };</code></pre><h2>DESCRIPTION</h2>
<p>The first recipe demonstrated how to build very basic Moose classes, focusing on creating and manipulating attributes. The objects in that recipe were very data-oriented, and did not have much in the way of behavior (i.e. methods). In this recipe, we expand upon the concepts from the first recipe to include some real behavior. In particular, we show how you can use a method modifier to implement new behavior for a method.</p>
<p>The classes in the SYNOPSIS show two kinds of bank account. A simple bank account has one attribute, the balance, and two behaviors, depositing and withdrawing money.</p>
<p>We then extend the basic bank account in the CheckingAccount class. This class adds another attribute, an overdraft account. It also adds overdraft protection to the withdraw method. If you try to withdraw more than you have, the checking account attempts to reconcile the difference by withdrawing money from the overdraft account. (1)</p>
<p>The first class, <b>BankAccount</b>, introduces a new attribute feature, a default value:</p>

<pre>  has 'balance' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw', default =&gt; 0 );
</pre>
<p>This says that a <b>BankAccount</b> has a &quot;balance&quot; attribute, which has an &quot;Int&quot; type constraint, a read/write accessor, and a default value of 0. This means that every instance of <b>BankAccount</b> that is created will have its &quot;balance&quot; slot initialized to 0, unless some other value is provided to the constructor.</p>
<p>The &quot;deposit&quot; and &quot;withdraw&quot; methods should be fairly self-explanatory, as they are just plain old Perl 5 OO. (2)</p>
<p>As you know from the first recipe, the keyword &quot;extends&quot; sets a class's superclass. Here we see that <b>CheckingAccount</b> &quot;extends&quot; <b>BankAccount</b>. The next line introduces yet another new attribute feature, class-based type constraints:</p>

<pre>  has 'overdraft_account' =&gt; ( isa =&gt; 'BankAccount', is =&gt; 'rw' );
</pre>
<p>Up until now, we have only seen the &quot;Int&quot; type constraint, which (as we saw in the first recipe) is a builtin type constraint. The &quot;BankAccount&quot; type constraint is new, and was actually defined the moment we created the <b>BankAccount</b> class itself. In fact, Moose creates a corresponding type constraint for every class in your program (3).</p>
<p>This means that in the first recipe, constraints for both &quot;Point&quot; and &quot;Point3D&quot; were created. In this recipe, both &quot;BankAccount&quot; and &quot;CheckingAccount&quot; type constraints are created automatically. Moose does this as a convenience so that your classes and type constraint can be kept in sync with one another. In short, Moose makes sure that it will just DWIM (4).</p>
<p>In <b>CheckingAccount</b>, we see another method modifier, the &quot;before&quot; modifier.</p>

<pre>  before 'withdraw' =&gt; sub {
      my ( $self, $amount ) = @_;
      my $overdraft_amount = $amount - $self-&gt;balance();
      if ( $self-&gt;overdraft_account &amp;&amp; $overdraft_amount &gt; 0 ) {
          $self-&gt;overdraft_account-&gt;withdraw($overdraft_amount);
          $self-&gt;deposit($overdraft_amount);
      }
  };
</pre>
<p>Just as with the &quot;after&quot; modifier from the first recipe, Moose will handle calling the superclass method (in this case &quot;BankAccount-&gt;withdraw&quot;).</p>
<p>The &quot;before&quot; modifier will (obviously) run <i>before</i> the code from the superclass is run. Here, &quot;before&quot; modifier implements overdraft protection by first checking if there are available funds in the checking account. If not (and if there is an overdraft account available), it transfers the amount needed into the checking account (5).</p>
<p>As with the method modifier in the first recipe, we could use &quot;SUPER::&quot; to get the same effect:</p>

<pre>  sub withdraw {
      my ( $self, $amount ) = @_;
      my $overdraft_amount = $amount - $self-&gt;balance();
      if ( $self-&gt;overdraft_account &amp;&amp; $overdraft_amount &gt; 0 ) {
          $self-&gt;overdraft_account-&gt;withdraw($overdraft_amount);
          $self-&gt;deposit($overdraft_amount);
      }
      $self-&gt;SUPER::withdraw($amount);
  }
</pre>
<p>The benefit of taking the method modifier approach is we do not need to remember to call &quot;SUPER::withdraw&quot; and pass it the $amount argument when writing &quot;CheckingAccount-&gt;withdraw&quot;.</p>
<p>This is actually more than just a convenience for forgetful programmers. Using method modifiers helps isolate subclasses from changes in the superclasses. For instance, if <b>BankAccount-&gt;withdraw</b> were to add an additional argument of some kind, the version of <b>CheckingAccount-&gt;withdraw</b> which uses &quot;SUPER::withdraw&quot; would not pass that extra argument correctly, whereas the method modifier version would automatically pass along all arguments correctly.</p>
<p>Just as with the first recipe, object instantiation uses the &quot;new&quot; method, which accepts named parameters.</p>

<pre>  my $savings_account = BankAccount-&gt;new( balance =&gt; 250 );
  my $checking_account = CheckingAccount-&gt;new(
      balance           =&gt; 100,
      overdraft_account =&gt; $savings_account,
  );
</pre>
<p>And as with the first recipe, a more in-depth example can be found in the <i>t/recipes/basics_bankaccount_methodmodifiersandsubclassing.t</i> test file.</p> <h2>CONCLUSION</h2>
<p>This recipe expanded on the basic concepts from the first recipe with a more &quot;real world&quot; use case.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>If you're paying close attention, you might realize that there's a circular loop waiting to happen here. A smarter example would have to make sure that we don't accidentally create a loop between the checking account and its overdraft account.</dd> 
<dt>(2)</dt> 
<dd>Note that for simple methods like these, which just manipulate some single piece of data, it is often not necessary to write them at all. For instance, &quot;deposit&quot; could be implemented via the &quot;inc&quot; native delegation for counters - see Moose::Meta::Attribute::Native::Trait::Counter for more specifics, and Moose::Meta::Attribute::Native for a broader overview.</dd> 
<dt>(3)</dt> 
<dd>In reality, this creation is sensitive to the order in which modules are loaded. In more complicated cases, you may find that you need to explicitly declare a class type before the corresponding class is loaded.</dd> 
<dt>(4)</dt> 
<dd>Moose does not attempt to encode a class's is-a relationships within the type constraint hierarchy. Instead, Moose just considers the class type constraint to be a subtype of &quot;Object&quot;, and specializes the constraint check to allow for subclasses. This means that an instance of <b>CheckingAccount</b> will pass a &quot;BankAccount&quot; type constraint successfully. For more details, please refer to the Moose::Util::TypeConstraints documentation.</dd> 
<dt>(5)</dt> 
<dd>If the overdraft account does not have the amount needed, it will throw an error. Of course, the overdraft account could also have overdraft protection. See note 1.</dd>
</dl> <h2>ACKNOWLEDGMENT</h2>
<p>The BankAccount example in this recipe is directly taken from the examples in this chapter of &quot;Practical Common Lisp&quot;:</p>
<p>&lt;http://www.gigamonkeys.com/book/object-reorientation-generic-functions.html&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
