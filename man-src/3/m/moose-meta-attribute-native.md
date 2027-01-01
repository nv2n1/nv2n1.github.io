---
title: "Moose::Meta::Attribute::Native(3)"
name: "moose-meta-attribute-native"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native/"
description: "Moose::Meta::Attribute::Native – Delegate to native Perl types"
---

<p>Moose::Meta::Attribute::Native – Delegate to native Perl types</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Moose;
  has 'mapping' =&gt; (
      traits  =&gt; ['Hash'],
      is      =&gt; 'rw',
      isa     =&gt; 'HashRef[Str]',
      default =&gt; sub { {} },
      handles =&gt; {
          exists_in_mapping =&gt; 'exists',
          ids_in_mapping    =&gt; 'keys',
          get_mapping       =&gt; 'get',
          set_mapping       =&gt; 'set',
          set_quantity      =&gt; [ set =&gt; 'quantity' ],
      },
  );
  my $obj = MyClass-&gt;new;
  $obj-&gt;set_quantity(10);      # quantity =&gt; 10
  $obj-&gt;set_mapping('foo', 4); # foo =&gt; 4
  $obj-&gt;set_mapping('bar', 5); # bar =&gt; 5
  $obj-&gt;set_mapping('baz', 6); # baz =&gt; 6
  # prints 5
  print $obj-&gt;get_mapping('bar') if $obj-&gt;exists_in_mapping('bar');
  # prints 'quantity, foo, bar, baz'
  print join ', ', $obj-&gt;ids_in_mapping;</code></pre><h2>DESCRIPTION</h2>
<p>Native delegations allow you to delegate to native Perl data structures as if they were objects. For example, in the &quot;SYNOPSIS&quot; you can see a hash reference being treated as if it has methods named exists(), keys(), get(), and set().</p>
<p>The delegation methods (mostly) map to Perl builtins and operators. The return values of these delegations should be the same as the corresponding Perl operation. Any deviations will be explicitly documented.</p> <h2>API</h2>
<p>Native delegations are enabled by passing certain options to &quot;has&quot; when creating an attribute.</p> <h3>traits</h3>
<p>To enable this feature, pass the appropriate name in the &quot;traits&quot; array reference for the attribute. For example, to enable this feature for hash reference, we include 'Hash' in the list of traits.</p> <h3>isa</h3>
<p>You will need to make sure that the attribute has an appropriate type. For example, to use this with a Hash you must specify that your attribute is some sort of &quot;HashRef&quot;.</p> <h3>handles</h3>
<p>This is just like any other delegation, but only a hash reference is allowed when defining native delegations. The keys are the methods to be created in the class which contains the attribute. The values are the methods provided by the associated trait. Currying works the same way as it does with any other delegation.</p>
<p>See the docs for each native trait for details on what methods are available.</p> <h2>TRAITS FOR NATIVE DELEGATIONS</h2>
<p>Below are some simple examples of each native trait. More features are available than what is shown here; this is just a quick synopsis.</p>
<dl> 
<dt>Array (Moose::Meta::Attribute::Native::Trait::Array)</dt> 
<dd> <pre>    has 'queue' =&gt; (
        traits  =&gt; ['Array'],
        is      =&gt; 'ro',
        isa     =&gt; 'ArrayRef[Str]',
        default =&gt; sub { [] },
        handles =&gt; {
            add_item  =&gt; 'push',
            next_item =&gt; 'shift',
            # ...
        }
    );
    </pre> </dd> 
<dt>Bool (Moose::Meta::Attribute::Native::Trait::Bool)</dt> 
<dd> <pre>    has 'is_lit' =&gt; (
        traits  =&gt; ['Bool'],
        is      =&gt; 'ro',
        isa     =&gt; 'Bool',
        default =&gt; 0,
        handles =&gt; {
            illuminate  =&gt; 'set',
            darken      =&gt; 'unset',
            flip_switch =&gt; 'toggle',
            is_dark     =&gt; 'not',
            # ...
        }
    );
    </pre> </dd> 
<dt>Code (Moose::Meta::Attribute::Native::Trait::Code)</dt> 
<dd> <pre>    has 'callback' =&gt; (
        traits  =&gt; ['Code'],
        is      =&gt; 'ro',
        isa     =&gt; 'CodeRef',
        default =&gt; sub {
            sub {'called'}
        },
        handles =&gt; {
            call =&gt; 'execute',
            # ...
        }
    );
    </pre> </dd> 
<dt>Counter (Moose::Meta::Attribute::Native::Trait::Counter)</dt> 
<dd> <pre>    has 'counter' =&gt; (
        traits  =&gt; ['Counter'],
        is      =&gt; 'ro',
        isa     =&gt; 'Num',
        default =&gt; 0,
        handles =&gt; {
            inc_counter   =&gt; 'inc',
            dec_counter   =&gt; 'dec',
            reset_counter =&gt; 'reset',
            # ...
        }
    );
    </pre> </dd> 
<dt>Hash (Moose::Meta::Attribute::Native::Trait::Hash)</dt> 
<dd> <pre>    has 'options' =&gt; (
        traits  =&gt; ['Hash'],
        is      =&gt; 'ro',
        isa     =&gt; 'HashRef[Str]',
        default =&gt; sub { {} },
        handles =&gt; {
            set_option =&gt; 'set',
            get_option =&gt; 'get',
            has_option =&gt; 'exists',
            # ...
        }
    );
    </pre> </dd> 
<dt>Number (Moose::Meta::Attribute::Native::Trait::Number)</dt> 
<dd> <pre>    has 'integer' =&gt; (
        traits  =&gt; ['Number'],
        is      =&gt; 'ro',
        isa     =&gt; 'Int',
        default =&gt; 5,
        handles =&gt; {
            set =&gt; 'set',
            add =&gt; 'add',
            sub =&gt; 'sub',
            mul =&gt; 'mul',
            div =&gt; 'div',
            mod =&gt; 'mod',
            abs =&gt; 'abs',
            # ...
        }
    );
    </pre> </dd> 
<dt>String (Moose::Meta::Attribute::Native::Trait::String)</dt> 
<dd> <pre>    has 'text' =&gt; (
        traits  =&gt; ['String'],
        is      =&gt; 'ro',
        isa     =&gt; 'Str',
        default =&gt; q{},
        handles =&gt; {
            add_text     =&gt; 'append',
            replace_text =&gt; 'replace',
            # ...
        }
    );
    </pre> </dd>
</dl> <h2>COMPATIBILITY WITH MooseX::AttributeHelpers</h2>
<p>This feature used to be a separated CPAN distribution called MooseX::AttributeHelpers.</p>
<p>When the feature was incorporated into the Moose core, some of the API details were changed. The underlying capabilities are the same, but some details of the API were changed.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
