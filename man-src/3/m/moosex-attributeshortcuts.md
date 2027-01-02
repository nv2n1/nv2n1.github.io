---
title: "MooseX::AttributeShortcuts(3)"
name: "moosex-attributeshortcuts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributeshortcuts/"
description: "MooseX::AttributeShortcuts – Shorthand for common attribute options"
---

<p>MooseX::AttributeShortcuts – Shorthand for common attribute options</p> <h2>VERSION</h2>
<p>This document describes version 0.037 of MooseX::AttributeShortcuts - released November 20, 2017 as part of MooseX-AttributeShortcuts.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Some::Class;
    use Moose;
    use MooseX::AttributeShortcuts;
    # same as:
    #   is =&gt; 'ro', lazy =&gt; 1, builder =&gt; '_build_foo'
    has foo =&gt; (is =&gt; 'lazy');
    # same as: is =&gt; 'ro', writer =&gt; '_set_foo'
    has foo =&gt; (is =&gt; 'rwp');
    # same as: is =&gt; 'ro', builder =&gt; '_build_bar'
    has bar =&gt; (is =&gt; 'ro', builder =&gt; 1);
    # same as: is =&gt; 'ro', clearer =&gt; 'clear_bar'
    has bar =&gt; (is =&gt; 'ro', clearer =&gt; 1);
    # same as: is =&gt; 'ro', predicate =&gt; 'has_bar'
    has bar =&gt; (is =&gt; 'ro', predicate =&gt; 1);
    # works as you'd expect for "private": predicate =&gt; '_has_bar'
    has _bar =&gt; (is =&gt; 'ro', predicate =&gt; 1);
    # extending? Use the "Shortcuts" trait alias
    extends 'Some::OtherClass';
    has '+bar' =&gt; (traits =&gt; [Shortcuts], builder =&gt; 1, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Ever find yourself repeatedly specifying writers and builders, because there's no good shortcut to specifying them? Sometimes you want an attribute to have a read-only public interface, but a private writer. And wouldn't it be easier to just say &quot;builder =&gt; 1&quot; and have the attribute construct the canonical &quot;_build_$name&quot; builder name for you?</p>
<p>This package causes an attribute trait to be applied to all attributes defined to the using class. This trait extends the attribute option processing to handle the above variations. All attribute options as described in Moose or Class::MOP::Attribute remain usable, just as when this trait is not applied.</p> <h3>Some Notes On History</h3>
<p>Moose has long had a lazy_build attribute option. It was once considered a best practice, but that has, ah, changed. This trait began as a desire to still leverage bits of &quot;lazy_build&quot; (and a tacit acknowledgment that fat-finger bugs rank among the most embarrassing, right up there with &quot;the TV was unplugged the entire time&quot;).</p>
<p>This author does not recommend you use &quot;lazy_build&quot;, unless you know exactly what you're doing (probably) and that it's a good idea (probably not).</p>
<p>Nonetheless, this &quot;lazy_build&quot; option is why we set certain options the way we do below; while &quot;lazy_build&quot; in its entirety is not optimal, it had the right idea: regular, predictable accessor names for regular, predictable attribute options.</p>
<p>As an example, just looking at the below it doesn't seem logical that:</p>

<pre>    has _foo =&gt; (is =&gt; 'ro', clearer =&gt; 1);
</pre>
<p>...becomes:</p>

<pre>    has _foo =&gt; (is =&gt; 'ro', clearer =&gt; '_clear_foo');
</pre>
<p>After reading the lazy_build attribute option, however, we see that the choice had already been made for us.</p> <h2>USAGE</h2>
<p>This package automatically applies an attribute metaclass trait. Simply using this package causes the trait to be applied by default to your attribute's metaclasses.</p> <h2>EXTENDING A CLASS</h2>
<p>If you're extending a class and trying to extend its attributes as well, you'll find out that the trait is only applied to attributes defined locally in the class. This package exports a trait shortcut function &quot;Shortcuts&quot; that will help you apply this to the extended attribute:</p>

<pre>    has '+something' =&gt; (traits =&gt; [Shortcuts], ...);
</pre> <h2>NEW ATTRIBUTE OPTIONS</h2>
<p>Unless specified here, all options defined by Moose::Meta::Attribute and Class::MOP::Attribute remain unchanged.</p>
<p>Want to see additional options? Ask, or better yet, fork on GitHub and send a pull request. If the shortcuts you're asking for already exist in Moo or Mouse or elsewhere, please note that as it will carry significant weight.</p>
<p>For the following, $name should be read as the attribute name; and the various prefixes should be read using the defaults.</p> <h3>is =&gt; 'rwp'</h3>
<p>Specifying &quot;is =&gt; 'rwp'&quot; will cause the following options to be set:</p>

<pre>    is     =&gt; 'ro'
    writer =&gt; &quot;_set_$name&quot;
</pre>
<p>rwp can be read as &quot;read + write private&quot;.</p> <h3>is =&gt; 'lazy'</h3>
<p>Specifying &quot;is =&gt; 'lazy'&quot; will cause the following options to be set:</p>

<pre>    is       =&gt; 'ro'
    builder  =&gt; &quot;_build_$name&quot;
    lazy     =&gt; 1
</pre>
<p><b>NOTE:</b> Since 0.009 we no longer set &quot;init_arg =&gt; undef&quot; if no &quot;init_arg&quot; is explicitly provided. This is a change made in parallel with Moo, based on a large number of people surprised that lazy also made one's &quot;init_def&quot; undefined.</p> <h3>is =&gt; 'lazy', default =&gt; ...</h3>
<p>Specifying &quot;is =&gt; 'lazy'&quot; and a default will cause the following options to be set:</p>

<pre>    is       =&gt; 'ro'
    lazy     =&gt; 1
    default  =&gt; ... # as provided
</pre>
<p>That is, if you specify &quot;is =&gt; 'lazy'&quot; and also provide a &quot;default&quot;, then we won't try to set a builder, as well.</p> <h3>builder =&gt; 1</h3>
<p>Specifying &quot;builder =&gt; 1&quot; will cause the following options to be set:</p>

<pre>    builder =&gt; &quot;_build_$name&quot;
</pre> <h3>builder =&gt; sub { ... }</h3>
<p>Passing a coderef to builder will cause that coderef to be installed in the class this attribute is associated with the name you'd expect, and &quot;builder =&gt; 1&quot; to be set.</p>
<p>e.g., in your class (or role),</p>

<pre>    has foo =&gt; (is =&gt; 'ro', builder =&gt; sub { 'bar!' });
</pre>
<p>...is effectively the same as...</p>

<pre>    has foo =&gt; (is =&gt; 'ro', builder =&gt; '_build_foo');
    sub _build_foo { 'bar!' }
</pre>
<p>The behaviour of this option in roles changed in 0.030, and the builder methods will be installed in the role itself. This means you can alias/exclude/etc builder methods in roles, just as you can with any other method.</p> <h3>clearer =&gt; 1</h3>
<p>Specifying &quot;clearer =&gt; 1&quot; will cause the following options to be set:</p>

<pre>    clearer =&gt; &quot;clear_$name&quot;
</pre>
<p>or, if your attribute name begins with an underscore:</p>

<pre>    clearer =&gt; &quot;_clear$name&quot;
</pre>
<p>(that is, an attribute named &quot;_foo&quot; would get &quot;_clear_foo&quot;)</p> <h3>predicate =&gt; 1</h3>
<p>Specifying &quot;predicate =&gt; 1&quot; will cause the following options to be set:</p>

<pre>    predicate =&gt; &quot;has_$name&quot;
</pre>
<p>or, if your attribute name begins with an underscore:</p>

<pre>    predicate =&gt; &quot;_has$name&quot;
</pre>
<p>(that is, an attribute named &quot;_foo&quot; would get &quot;_has_foo&quot;)</p> <h3>init_arg =&gt; 1 / -1</h3>
<p>This is a somewhat esoteric shortcut; you probably don't want to use this (or even read this section).</p>
<p>Specifying &quot;init_arg =&gt; 1&quot; will cause the following options to be set:</p>

<pre>    # attribute: &quot;name&quot;
    init_arg =&gt; 'name'
    # or, attribute: &quot;_name&quot;
    init_arg =&gt; '_name'
</pre>
<p>...while &quot;init_arg =&gt; -1&quot; will cause the following options to be set:</p>

<pre>    # attribute: &quot;name&quot;
    init_arg =&gt; '_name'
    # or, attribute: &quot;_name&quot;
    init_arg =&gt; 'name'
</pre> <h3>trigger =&gt; 1</h3>
<p>Specifying &quot;trigger =&gt; 1&quot; will cause the attribute to be created with a trigger that calls a named method in the class with the options passed to the trigger. By default, the method name the trigger calls is the name of the attribute prefixed with &quot;_trigger_&quot;.</p>
<p>e.g., for an attribute named &quot;foo&quot; this would be equivalent to:</p>

<pre>    trigger =&gt; sub { shift-&gt;_trigger_foo(@_) }
</pre>
<p>For an attribute named &quot;_foo&quot;:</p>

<pre>    trigger =&gt; sub { shift-&gt;_trigger__foo(@_) }
</pre>
<p>This naming scheme, in which the trigger is always private, is the same as the builder naming scheme (just with a different prefix).</p> <h3>handles =&gt; { foo =&gt; sub { ... }, ... }</h3>
<p>Creating a delegation with a coderef will now create a new, &quot;custom accessor&quot; for the attribute. These coderefs will be installed and called as methods on the associated class (just as readers, writers, and other accessors are), and will have the attribute metaclass available in $_. Anything the accessor is called with it will have access to in @_, just as you'd expect of a method.</p>
<p>e.g., the following example creates an attribute named &quot;bar&quot; with a standard reader accessor named &quot;bar&quot; and two custom accessors named &quot;foo&quot; and &quot;foo_too&quot;.</p>

<pre>    has bar =&gt; (
        is      =&gt; 'ro',
        isa     =&gt; 'Int',
        handles =&gt; {
            foo =&gt; sub {
                my $self = shift @_;
                return $_-&gt;get_value($self) + 1;
            },
            foo_too =&gt; sub {
                my $self = shift @_;
                return $self-&gt;bar + 1;
            },
            # ...as you'd expect.
            bar =&gt; 'bar',
        },
    );
</pre>
<p>...and later,</p>
<p>Note that in this example both <b>foo()</b> and <b>foo_too()</b> do effectively the same thing: return the attribute's current value plus 1. However, <b>foo()</b> accesses the attribute value directly through the metaclass, the pros and cons of which this author leaves as an exercise for the reader to determine.</p>
<p>You may choose to use the installed accessors to get at the attribute's value, or use the direct metaclass access, your choice.</p> <h2>ANONYMOUS SUBTYPING AND COERCION</h2>
<pre>    &quot;Abusus non tollit usum.&quot;
</pre>
<p>Note that we create new, anonymous subtypes whenever the constraint or coercion options are specified in such a way that the Shortcuts trait (this one) is invoked. It's fully supported to use both constraint and coerce options at the same time.</p>
<p>This facility is intended to assist with the creation of one-off type constraints and coercions. It is not possible to deliberately reuse the subtypes we create, and if you find yourself using a particular isa / constraint / coerce option triplet in more than one place you should really think about creating a type that you can reuse. MooseX::Types provides the facilities to easily do this, or even a simple constant definition at the package level with an anonymous type stashed away for local use.</p> <h3>isa =&gt; sub { ... }</h3>
<pre>    has foo =&gt; (
        is  =&gt; 'rw',
        # $_ == $_[0] == the value to be validated
        isa =&gt; sub { die unless $_[0] == 1 },
    );
    # passes constraint
    $thing-&gt;foo(1);
    # fails constraint
    $thing-&gt;foo(5);
</pre>
<p>Given a coderef, create a type constraint for the attribute. This constraint will fail if the coderef dies, and pass otherwise.</p>
<p>Astute users will note that this is the same way Moo constraints work; we use MooseX::Meta::TypeConstraint::Mooish to implement the constraint.</p> <h3>isa_instance_of =&gt; ...</h3>
<p>Given a package name, this option will create an &quot;isa&quot; type constraint that requires the value of the attribute be an instance of the class (or a descendant class) given. That is,</p>

<pre>    has foo =&gt; (is =&gt; 'ro', isa_instance_of =&gt; 'SomeThing');
</pre>
<p>...is effectively the same as:</p>

<pre>    use Moose::TypeConstraints 'class_type';
    has foo =&gt; (
        is  =&gt; 'ro',
        isa =&gt; class_type('SomeThing'),
    );
</pre>
<p>...but a touch less awkward.</p> <h3>isa =&gt; ..., constraint =&gt; sub { ... }</h3>
<p>Specifying the constraint option with a coderef will cause a new subtype constraint to be created, with the parent type being the type specified in the &quot;isa&quot; option and the constraint being the coderef supplied here.</p>
<p>For example, only integers greater than 10 will pass this attribute's type constraint:</p>

<pre>    # value must be an integer greater than 10 to pass the constraint
    has thinger =&gt; (
        isa        =&gt; 'Int',
        constraint =&gt; sub { $_ &gt; 10 },
        # ...
    );
</pre>
<p>Note that if you supply a constraint, you must also provide an &quot;isa&quot;.</p> <h3>isa =&gt; ..., constraint =&gt; sub { ... }, coerce =&gt; 1</h3>
<p>Supplying a constraint and asking for coercion will &quot;Just Work&quot;, that is, any coercions that the &quot;isa&quot; type has will still work.</p>
<p>For example, let's say that you're using the &quot;File&quot; type constraint from MooseX::Types::Path::Class, and you want an additional constraint that the file must exist:</p>

<pre>    has thinger =&gt; (
        is         =&gt; 'ro',
        isa        =&gt; File,
        constraint =&gt; sub { !! $_-&gt;stat },
        coerce     =&gt; 1,
    );
</pre>
<p>&quot;thinger&quot; will correctly coerce the string &quot;/etc/passwd&quot; to a &quot;Path::Class:File&quot;, and will only accept the coerced result as a value if the file exists.</p> <h3>coerce =&gt; [ Type =&gt; sub { ...coerce... }, ... ]</h3>
<p>Specifying the coerce option with a hashref will cause a new subtype to be created and used (just as with the constraint option, above), with the specified coercions added to the list. In the passed hashref, the keys are Moose types (well, strings resolvable to Moose types), and the values are coderefs that will coerce a given type to our type.</p>

<pre>    has bar =&gt; (
        is     =&gt; 'ro',
        isa    =&gt; 'Str',
        coerce =&gt; [
            Int    =&gt; sub { &quot;$_&quot;                       },
            Object =&gt; sub { 'An instance of ' . ref $_ },
        ],
    );
</pre> <h2>INTERACTIONS WITH OTHER ATTRIBUTE TRAITS</h2>
<p>Sometimes attribute traits interact in surprising ways. This trait is well behaved; if you have discovered any interactions with other traits (good, bad, indifferent, etc), please report this &lt;https://github.com/RsrchBoy/moosex-attributeshortcuts/issues/new&gt; so that it can be worked around, fixed, or documented, as appropriate.</p> <h3>MooseX::SemiAffordanceAccessor</h3>
<p>MooseX::SemiAffordanceAccessor changes how the &quot;is =&gt; 'rw'&quot; and &quot;accessor =&gt; ...&quot; attribute options work. If our trait detects that an attribute has had the MooseX::SemiAffordanceAccessor attribute trait applied, then we change our behaviour to conform to its expectations:</p>
<ul> <li>&quot;is =&gt; 'rwp'&quot; <p>This:</p>  <pre>    has  foo =&gt; (is =&gt; 'rwp');
    has _bar =&gt; (is =&gt; 'rwp');
    </pre> <p>...is now effectively equivalent to:</p>  <pre>    has foo  =&gt; (is =&gt; 'ro', writer =&gt; '_set_foo');
    has _bar =&gt; (is =&gt; 'ro', writer =&gt; '_set_bar')
    </pre> </li> <li>&quot;-writer_prefix&quot; is ignored <p>...as MooseX::SemiAffordanceAccessor has its own specific ideas as to how writers should look.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<ul> <li>Moo</li> <li>MooseX::Types</li> <li>MooseX::SemiAffordanceAccessor</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/moosex-attributeshortcuts/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2015, 2014, 2013, 2012, 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
