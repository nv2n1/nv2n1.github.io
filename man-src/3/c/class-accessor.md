---
title: "Class::Accessor(3)"
name: "class-accessor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor/"
description: "Class::Accessor – This module automagically generates accessors/mutators for your class."
---

<pre>  Class::Accessor - Automated accessor generation
</pre> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use base qw(Class::Accessor);
  Foo-&gt;follow_best_practice;
  Foo-&gt;mk_accessors(qw(name role salary));
  # or if you prefer a Moose-like interface...
  package Foo;
  use Class::Accessor "antlers";
  has name =&gt; ( is =&gt; "rw", isa =&gt; "Str" );
  has role =&gt; ( is =&gt; "rw", isa =&gt; "Str" );
  has salary =&gt; ( is =&gt; "rw", isa =&gt; "Num" );
  # Meanwhile, in a nearby piece of code!
  # Class::Accessor provides new().
  my $mp = Foo-&gt;new({ name =&gt; "Marty", role =&gt; "JAPH" });
  my $job = $mp-&gt;role;  # gets $mp-&gt;{role}
  $mp-&gt;salary(400000);  # sets $mp-&gt;{salary} = 400000 # I wish
  # like my @info = @{$mp}{qw(name role)}
  my @info = $mp-&gt;get(qw(name role));
  # $mp-&gt;{salary} = 400000
  $mp-&gt;set('salary', 400000);</code></pre><h2>DESCRIPTION</h2>
<p>This module automagically generates accessors/mutators for your class.</p>
<p>Most of the time, writing accessors is an exercise in cutting and pasting. You usually wind up with a series of methods like this:</p>

<pre>    sub name {
        my $self = shift;
        if(@_) {
            $self-&gt;{name} = $_[0];
        }
        return $self-&gt;{name};
    }
    sub salary {
        my $self = shift;
        if(@_) {
            $self-&gt;{salary} = $_[0];
        }
        return $self-&gt;{salary};
    }
  # etc...
</pre>
<p>One for each piece of data in your object. While some will be unique, doing value checks and special storage tricks, most will simply be exercises in repetition. Not only is it Bad Style to have a bunch of repetitious code, but it's also simply not lazy, which is the real tragedy.</p>
<p>If you make your module a subclass of Class::Accessor and declare your accessor fields with <b>mk_accessors()</b> then you'll find yourself with a set of automatically generated accessors which can even be customized!</p>
<p>The basic set up is very simple:</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_accessors( qw(far bar car) );
</pre>
<p>Done. Foo now has simple <b>far()</b>, <b>bar()</b> and <b>car()</b> accessors defined.</p>
<p>Alternatively, if you want to follow Damian's <i>best practice</i> guidelines you can use:</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;follow_best_practice;
    Foo-&gt;mk_accessors( qw(far bar car) );
</pre>
<p><b>Note:</b> you must call &quot;follow_best_practice&quot; before calling &quot;mk_accessors&quot;.</p> <h3>Moose-like</h3>
<p>By popular demand we now have a simple Moose-like interface. You can now do:</p>

<pre>    package Foo;
    use Class::Accessor &quot;antlers&quot;;
    has far =&gt; ( is =&gt; &quot;rw&quot; );
    has bar =&gt; ( is =&gt; &quot;rw&quot; );
    has car =&gt; ( is =&gt; &quot;rw&quot; );
</pre>
<p>Currently only the &quot;is&quot; attribute is supported.</p> <h2>CONSTRUCTOR</h2>
<p>Class::Accessor provides a basic constructor, &quot;new&quot;. It generates a hash-based object and can be called as either a class method or an object method.</p> <h3>new</h3>
<pre>    my $obj = Foo-&gt;new;
    my $obj = $other_obj-&gt;new;
    my $obj = Foo-&gt;new(\%fields);
    my $obj = $other_obj-&gt;new(\%fields);
</pre>
<p>It takes an optional %fields hash which is used to initialize the object (handy if you use read-only accessors). The fields of the hash correspond to the names of your accessors, so...</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_accessors('foo');
    my $obj = Foo-&gt;new({ foo =&gt; 42 });
    print $obj-&gt;foo;    # 42
</pre>
<p>however %fields can contain anything, <b>new()</b> will shove them all into your object.</p> <h2>MAKING ACCESSORS</h2> <h3>follow_best_practice</h3>
<p>In Damian's Perl Best Practices book he recommends separate get and set methods with the prefix set_ and get_ to make it explicit what you intend to do. If you want to create those accessor methods instead of the default ones, call:</p>

<pre>    __PACKAGE__-&gt;follow_best_practice
</pre>
<p><b>before</b> you call any of the accessor-making methods.</p> <h3>accessor_name_for / mutator_name_for</h3>
<p>You may have your own crazy ideas for the names of the accessors, so you can make those happen by overriding &quot;accessor_name_for&quot; and &quot;mutator_name_for&quot; in your subclass. (I copied that idea from Class::DBI.)</p> <h3>mk_accessors</h3>
<pre>    __PACKAGE__-&gt;mk_accessors(@fields);
</pre>
<p>This creates accessor/mutator methods for each named field given in @fields. Foreach field in @fields it will generate two accessors. One called &quot;<b>field()</b>&quot; and the other called &quot;<b>_field_accessor()</b>&quot;. For example:</p>

<pre>    # Generates foo(), _foo_accessor(), bar() and _bar_accessor().
    __PACKAGE__-&gt;mk_accessors(qw(foo bar));
</pre>
<p>See &quot;Overriding autogenerated accessors&quot; in CAVEATS AND TRICKS for details.</p> <h3>mk_ro_accessors</h3>
<pre>  __PACKAGE__-&gt;mk_ro_accessors(@read_only_fields);
</pre>
<p>Same as <b>mk_accessors()</b> except it will generate read-only accessors (ie. true accessors). If you attempt to set a value with these accessors it will throw an exception. It only uses <b>get()</b> and not <b>set()</b>.</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_ro_accessors(qw(foo bar));
    # Let's assume we have an object $foo of class Foo...
    print $foo-&gt;foo;  # ok, prints whatever the value of $foo-&gt;{foo} is
    $foo-&gt;foo(42);    # BOOM!  Naughty you.
</pre> <h3>mk_wo_accessors</h3>
<pre>  __PACKAGE__-&gt;mk_wo_accessors(@write_only_fields);
</pre>
<p>Same as <b>mk_accessors()</b> except it will generate write-only accessors (ie. mutators). If you attempt to read a value with these accessors it will throw an exception. It only uses <b>set()</b> and not <b>get()</b>.</p>
<p><b>NOTE</b> I'm not entirely sure why this is useful, but I'm sure someone will need it. If you've found a use, let me know. Right now it's here for orthogonality and because it's easy to implement.</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_wo_accessors(qw(foo bar));
    # Let's assume we have an object $foo of class Foo...
    $foo-&gt;foo(42);      # OK.  Sets $self-&gt;{foo} = 42
    print $foo-&gt;foo;    # BOOM!  Can't read from this accessor.
</pre> <h2>Moose!</h2>
<p>If you prefer a Moose-like interface to create accessors, you can use &quot;has&quot; by importing this module like this:</p>

<pre>  use Class::Accessor &quot;antlers&quot;;
</pre>
<p>or</p>

<pre>  use Class::Accessor &quot;moose-like&quot;;
</pre>
<p>Then you can declare accessors like this:</p>

<pre>  has alpha =&gt; ( is =&gt; &quot;rw&quot;, isa =&gt; &quot;Str&quot; );
  has beta  =&gt; ( is =&gt; &quot;ro&quot;, isa =&gt; &quot;Str&quot; );
  has gamma =&gt; ( is =&gt; &quot;wo&quot;, isa =&gt; &quot;Str&quot; );
</pre>
<p>Currently only the &quot;is&quot; attribute is supported. And our &quot;is&quot; also supports the &quot;wo&quot; value to make a write-only accessor.</p>
<p>If you are using the Moose-like interface then you should use the &quot;extends&quot; rather than tweaking your @ISA directly. Basically, replace</p>

<pre>  @ISA = qw/Foo Bar/;
</pre>
<p>with</p>

<pre>  extends(qw/Foo Bar/);
</pre> <h2>DETAILS</h2>
<p>An accessor generated by Class::Accessor looks something like this:</p>

<pre>    # Your foo may vary.
    sub foo {
        my($self) = shift;
        if(@_) {    # set
            return $self-&gt;set('foo', @_);
        }
        else {
            return $self-&gt;get('foo');
        }
    }
</pre>
<p>Very simple. All it does is determine if you're wanting to set a value or get a value and calls the appropriate method. Class::Accessor provides default <b>get()</b> and <b>set()</b> methods which your class can override. They're detailed later.</p> <h3>Modifying the behavior of the accessor</h3>
<p>Rather than actually modifying the accessor itself, it is much more sensible to simply override the two key methods which the accessor calls. Namely <b>set()</b> and <b>get()</b>.</p>
<p>If you -really- want to, you can override <b>make_accessor()</b>.</p> <h3>set</h3>
<pre>    $obj-&gt;set($key, $value);
    $obj-&gt;set($key, @values);
</pre>
<p><b>set()</b> defines how generally one stores data in the object.</p>
<p>override this method to change how data is stored by your accessors.</p> <h3>get</h3>
<pre>    $value  = $obj-&gt;get($key);
    @values = $obj-&gt;get(@keys);
</pre>
<p><b>get()</b> defines how data is retrieved from your objects.</p>
<p>override this method to change how it is retrieved.</p> <h3>make_accessor</h3>
<pre>    $accessor = __PACKAGE__-&gt;make_accessor($field);
</pre>
<p>Generates a subroutine reference which acts as an accessor for the given $field. It calls <b>get()</b> and <b>set()</b>.</p>
<p>If you wish to change the behavior of your accessors, try overriding <b>get()</b> and <b>set()</b> before you start mucking with <b>make_accessor()</b>.</p> <h3>make_ro_accessor</h3>
<pre>    $read_only_accessor = __PACKAGE__-&gt;make_ro_accessor($field);
</pre>
<p>Generates a subroutine reference which acts as a read-only accessor for the given $field. It only calls <b>get()</b>.</p>
<p>Override <b>get()</b> to change the behavior of your accessors.</p> <h3>make_wo_accessor</h3>
<pre>    $write_only_accessor = __PACKAGE__-&gt;make_wo_accessor($field);
</pre>
<p>Generates a subroutine reference which acts as a write-only accessor (mutator) for the given $field. It only calls <b>set()</b>.</p>
<p>Override <b>set()</b> to change the behavior of your accessors.</p> <h2>EXCEPTIONS</h2>
<p>If something goes wrong Class::Accessor will warn or die by calling Carp::carp or Carp::croak. If you don't like this you can override <b>_carp()</b> and <b>_croak()</b> in your subclass and do whatever else you want.</p> <h2>EFFICIENCY</h2>
<p>Class::Accessor does not employ an autoloader, thus it is much faster than you'd think. Its generated methods incur no special penalty over ones you'd write yourself.</p>

<pre>  accessors:
              Rate  Basic   Fast Faster Direct
  Basic   367589/s     --   -51%   -55%   -89%
  Fast    747964/s   103%     --    -9%   -77%
  Faster  819199/s   123%    10%     --   -75%
  Direct 3245887/s   783%   334%   296%     --
  mutators:
              Rate    Acc   Fast Faster Direct
  Acc     265564/s     --   -54%   -63%   -91%
  Fast    573439/s   116%     --   -21%   -80%
  Faster  724710/s   173%    26%     --   -75%
  Direct 2860979/s   977%   399%   295%     --
</pre>
<p>Class::Accessor::Fast is faster than methods written by an average programmer (where &quot;average&quot; is based on Schwern's example code).</p>
<p>Class::Accessor is slower than average, but more flexible.</p>
<p>Class::Accessor::Faster is even faster than Class::Accessor::Fast. It uses an array internally, not a hash. This could be a good or bad feature depending on your point of view.</p>
<p>Direct hash access is, of course, much faster than all of these, but it provides no encapsulation.</p>
<p>Of course, it's not as simple as saying &quot;Class::Accessor is slower than average&quot;. These are benchmarks for a simple accessor. If your accessors do any sort of complicated work (such as talking to a database or writing to a file) the time spent doing that work will quickly swamp the time spend just calling the accessor. In that case, Class::Accessor and the ones you write will be roughly the same speed.</p> <h2>EXAMPLES</h2>
<p>Here's an example of generating an accessor for every public field of your class.</p>

<pre>    package Altoids;
    use base qw(Class::Accessor Class::Fields);
    use fields qw(curiously strong mints);
    Altoids-&gt;mk_accessors( Altoids-&gt;show_fields('Public') );
    sub new {
        my $proto = shift;
        my $class = ref $proto || $proto;
        return fields::new($class);
    }
    my Altoids $tin = Altoids-&gt;new;
    $tin-&gt;curiously('Curiouser and curiouser');
    print $tin-&gt;{curiously};    # prints 'Curiouser and curiouser'
    # Subclassing works, too.
    package Mint::Snuff;
    use base qw(Altoids);
    my Mint::Snuff $pouch = Mint::Snuff-&gt;new;
    $pouch-&gt;strong('Blow your head off!');
    print $pouch-&gt;{strong};     # prints 'Blow your head off!'
</pre>
<p>Here's a simple example of altering the behavior of your accessors.</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_accessors(qw(this that up down));
    sub get {
        my $self = shift;
        # Note every time someone gets some data.
        print STDERR &quot;Getting @_\n&quot;;
        $self-&gt;SUPER::get(@_);
    }
    sub set {
        my ($self, $key) = splice(@_, 0, 2);
        # Note every time someone sets some data.
        print STDERR &quot;Setting $key to @_\n&quot;;
        $self-&gt;SUPER::set($key, @_);
    }
</pre> <h2>CAVEATS AND TRICKS</h2>
<p>Class::Accessor has to do some internal wackiness to get its job done quickly and efficiently. Because of this, there's a few tricks and traps one must know about.</p>
<p>Hey, nothing's perfect.</p> <h3>Don't make a field called DESTROY</h3>
<p>This is bad. Since DESTROY is a magical method it would be bad for us to define an accessor using that name. Class::Accessor will carp if you try to use it with a field named &quot;DESTROY&quot;.</p> <h3>Overriding autogenerated accessors</h3>
<p>You may want to override the autogenerated accessor with your own, yet have your custom accessor call the default one. For instance, maybe you want to have an accessor which checks its input. Normally, one would expect this to work:</p>

<pre>    package Foo;
    use base qw(Class::Accessor);
    Foo-&gt;mk_accessors(qw(email this that whatever));
    # Only accept addresses which look valid.
    sub email {
        my($self) = shift;
        my($email) = @_;
        if( @_ ) {  # Setting
            require Email::Valid;
            unless( Email::Valid-&gt;address($email) ) {
                carp(&quot;$email doesn't look like a valid address.&quot;);
                return;
            }
        }
        return $self-&gt;SUPER::email(@_);
    }
</pre>
<p>There's a subtle problem in the last example, and it's in this line:</p>

<pre>    return $self-&gt;SUPER::email(@_);
</pre>
<p>If we look at how Foo was defined, it called <b>mk_accessors()</b> which stuck <b>email()</b> right into Foo's namespace. There *is* no <b>SUPER::email()</b> to delegate to! Two ways around this... first is to make a &quot;pure&quot; base class for Foo. This pure class will generate the accessors and provide the necessary super class for Foo to use:</p>

<pre>    package Pure::Organic::Foo;
    use base qw(Class::Accessor);
    Pure::Organic::Foo-&gt;mk_accessors(qw(email this that whatever));
    package Foo;
    use base qw(Pure::Organic::Foo);
</pre>
<p>And now <b>Foo::email()</b> can override the generated <b>Pure::Organic::Foo::email()</b> and use it as <b>SUPER::email()</b>.</p>
<p>This is probably the most obvious solution to everyone but me. Instead, what first made sense to me was for <b>mk_accessors()</b> to define an alias of <b>email()</b>, <b>_email_accessor()</b>. Using this solution, <b>Foo::email()</b> would be written with:</p>

<pre>    return $self-&gt;_email_accessor(@_);
</pre>
<p>instead of the expected <b>SUPER::email()</b>.</p> <h2>AUTHORS</h2>
<p>Copyright 2017 Marty Pauley &lt;marty+perl@martian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. That means either (a) the GNU General Public License or (b) the Artistic License.</p> <h3>ORIGINAL AUTHOR</h3>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h3>THANKS</h3>
<p>Liz and RUZ for performance tweaks.</p>
<p>Tels, for his big feature request/bug report.</p>
<p>Various presenters at YAPC::Asia 2009 for criticising the non-Moose interface.</p> <h2>SEE ALSO</h2>
<p>See Class::Accessor::Fast and Class::Accessor::Faster if speed is more important than flexibility.</p>
<p>These are some modules which do similar things in different ways Class::Struct, Class::Methodmaker, Class::Generate, Class::Class, Class::Contract, Moose, Mouse</p>
<p>See Class::DBI for an example of this module in use.</p>
