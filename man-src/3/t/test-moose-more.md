---
title: "Test::Moose::More(3)"
name: "test-moose-more"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-moose-more/"
description: "Test::Moose::More – More tools for testing Moose packages"
---

<p>Test::Moose::More – More tools for testing Moose packages</p> <h2>VERSION</h2>
<p>This document describes version 0.050 of Test::Moose::More - released September 20, 2017 as part of Test-Moose-More.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Moose::More;
    is_class_ok 'Some::Class';
    is_role_ok  'Some::Role';
    has_method_ok 'Some::Class', 'foo';
    # ... etc</code></pre><h2>DESCRIPTION</h2>
<p>This package contains a number of additional tests that can be employed against Moose classes/roles. It is intended to replace Test::Moose in your tests, and re-exports any tests that it has and we do not, yet.</p> <h3>Export Groups</h3>
<p>By default, this package exports all test functions. You can be more selective, however, and there are a number of export groups (aside from the default &quot;:all&quot;) to help you achieve those dreams!</p>
<dl> 
<dt>:all</dt> 
<dd>All exportable functions.</dd> 
<dt>:validate</dt> 
<dd>&quot;validate_attribute&quot;, &quot;validate_class&quot;, &quot;validate_role&quot;, &quot;validate_thing&quot;</dd>
</dl> <h2>TEST FUNCTIONS</h2> <h3>meta_ok $thing</h3>
<p>Tests $thing to see if it has a metaclass; $thing may be the class name or instance of the class you wish to check. Passes if $thing has a metaclass.</p> <h3>no_meta_ok $thing</h3>
<p>Tests $thing to see if it does not have a metaclass; $thing may be the class name or instance of the class you wish to check. Passes if $thing does not have a metaclass.</p> <h3>does_ok $thing, &lt; $role | \@roles &gt;, [ $message ]</h3>
<p>Checks to see if $thing does the given roles. $thing may be the class name or instance of the class you wish to check.</p>
<p>Note that the message will be taken verbatim unless it contains %s somewhere; this will be replaced with the name of the role being tested for.</p> <h3>does_not_ok $thing, &lt; $role | \@roles &gt;, [ $message ]</h3>
<p>Checks to see if $thing does not do the given roles. $thing may be the class name or instance of the class you wish to check.</p>
<p>Note that the message will be taken verbatim unless it contains %s somewhere; this will be replaced with the name of the role being tested for.</p> <h3>has_attribute_ok $thing, $attribute_name, [ $message ]</h3>
<p>Checks $thing for an attribute named $attribute_name; $thing may be a class name, instance, or role name.</p> <h3>has_method_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to see if $thing has the methods named in @methods.</p>
<p>Note: This does <b>not</b> include inherited methods; see &quot;has_method&quot; in Class::MOP::Class.</p> <h3>has_no_method_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to ensure $thing does not provide the methods named in @methods.</p>
<p>Note: This does <b>not</b> include inherited methods; see &quot;has_method&quot; in Class::MOP::Class.</p> <h3>has_method_from_anywhere_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to see if $thing has the methods named in @methods.</p>
<p>Note: This <b>does</b> include inherited methods; see &quot;find_method_by_name&quot; in Class::MOP::Class.</p> <h3>has_no_method_from_anywhere_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to ensure $thing does not provide the methods named in @methods.</p>
<p>Note: This <b>does</b> include inherited methods; see &quot;find_method_by_name&quot; in Class::MOP::Class.</p> <h3>method_from_pkg_ok $thing, $method, $orig_pkg</h3>
<p>Given a thing (role, class, etc) and a method, test that it originally came from $orig_pkg.</p> <h3>method_not_from_pkg_ok $thing, $method, $orig_pkg</h3>
<p>Given a thing (role, class, etc) and a method, test that it did not come from $orig_pkg.</p> <h3>method_is_accessor_ok $thing, $method</h3>
<p>Given a thing (role, class, etc) and a method, test that the method is an accessor -- that is, it descends from Class::MOP::Method::Accessor.</p> <h3>method_is_not_accessor_ok $thing, $method</h3>
<p>Given a thing (role, class, etc) and a method, test that the method is <b>not</b> an accessor -- that is, it does not descend from Class::MOP::Method::Accessor.</p> <h3>definition_context_ok $meta, \%dc</h3>
<p>Validates the definition context of a metaclass instance. This is a strict comparison.</p> <h3>role_wraps_around_method_ok $role, @methods</h3>
<p>Queries $role's metaclass to see if $role wraps the methods named in @methods with an around method modifier.</p> <h3>role_wraps_before_method_ok $role, @methods</h3>
<p>Queries $role's metaclass to see if $role wraps the methods named in @methods with an before method modifier.</p> <h3>role_wraps_after_method_ok $role, @methods</h3>
<p>Queries $role's metaclass to see if $role wraps the methods named in @methods with an after method modifier.</p> <h3>requires_method_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to see if $thing requires the methods named in @methods.</p>
<p>Note that this really only makes sense if $thing is a role.</p> <h3>does_not_require_method_ok $thing, @methods</h3>
<p>Queries $thing's metaclass to ensure $thing does not require the methods named in @methods.</p>
<p>Note that this really only makes sense if $thing is a role.</p> <h3>is_immutable_ok $thing</h3>
<p>Passes if $thing is immutable.</p> <h3>is_not_immutable_ok $thing</h3>
<p>Passes if $thing is not immutable; that is, is mutable.</p> <h3>is_pristine_ok $thing</h3>
<p>Passes if $thing is pristine. See &quot;is_pristine&quot; in Class::MOP::Class.</p> <h3>is_not_pristine_ok $thing</h3>
<p>Passes if $thing is not pristine. See &quot;is_pristine&quot; in Class::MOP::Class.</p> <h3>is_role_ok $thing</h3>
<p>Passes if &quot;$thing's&quot; metaclass is a Moose::Meta::Role.</p> <h3>is_class_ok $thing</h3>
<p>Passes if &quot;$thing's&quot; metaclass is a Moose::Meta::Class.</p> <h3>is_anon_ok $thing</h3>
<p>Passes if $thing is &quot;anonymous&quot;.</p> <h3>is_not_anon_ok $thing</h3>
<p>Passes if $thing is not &quot;anonymous&quot;.</p> <h3>check_sugar_removed_ok $thing</h3>
<p>Ensures that all the standard Moose sugar is no longer directly callable on a given package.</p> <h3>check_sugar_ok $thing</h3>
<p>Checks and makes sure a class/etc can still do all the standard Moose sugar.</p> <h3>does_metaroles_ok $thing =&gt; { $mop =&gt; [ @traits ], ... };</h3>
<p>Validate the metaclasses associated with a class/role metaclass.</p>
<p>e.g., if I wanted to validate that the attribute trait for MooseX::AttributeShortcuts is actually applied, I could do this:</p>

<pre>    { package TestClass; use Moose; use MooseX::AttributeShortcuts; }
    use Test::Moose::More;
    use Test::More;
    does_metaroles_ok TestClass =&gt; {
       attribute =&gt; ['MooseX::AttributeShortcuts::Trait::Attribute'],
    };
    done_testing;
</pre>
<p>This function will accept either class or role metaclasses for $thing.</p>
<p>The MOPs available for classes (Moose::Meta::Class) are:</p>
<dl> 
<dt>class</dt> 
 
<dt>attribute</dt> 
 
<dt>method</dt> 
 
<dt>wrapped_method</dt> 
 
<dt>instance</dt> 
 
<dt>constructor</dt> 
 
<dt>destructor</dt> 

</dl>
<p>The MOPs available for roles (Moose::Meta::Role) are:</p>
<dl> 
<dt>role</dt> 
 
<dt>attribute</dt> 
 
<dt>method</dt> 
 
<dt>required_method</dt> 
 
<dt>wrapped_method</dt> 
 
<dt>conflicting_method</dt> 
 
<dt>application_to_class</dt> 
 
<dt>application_to_role</dt> 
 
<dt>application_to_instance</dt> 
 
<dt>applied_attribute</dt> 

</dl>
<p>Note! Neither this function nor &quot;does_not_metaroles_ok()&quot; attempts to validate that the MOP type passed in is a member of the above lists. There's no gain here in implementing such a check, and a negative to be had: specifying an invalid MOP type will result in immediate explosions, while it's entirely possible other MOP types will be added (either to core, via traits, or &quot;let's subclass Moose::Meta::Class/etc and implement something new&quot;).</p> <h3>does_not_metaroles_ok $thing =&gt; { $mop =&gt; [ @traits ], ... };</h3>
<p>As with &quot;does_metaroles_ok&quot;, but test that the metaroles are not consumed, a la &quot;does_not_ok&quot;.</p> <h3>attribute_options_ok</h3>
<p>Validates that an attribute is set up as expected; like &quot;validate_attribute()&quot;, but only concerns itself with attribute options.</p>
<p>Note that some of these options will skip if used against attributes defined in a role.</p>
<ul> <li>&quot;-subtest =&gt; 'subtest name...'&quot; <p>If set, all tests run (save the first, &quot;does this thing even have this attribute?&quot; test) will be wrapped in a subtest, the name of which will be whatever &quot;-subtest&quot; is set to.</p> </li> <li>&quot;is =&gt; ro|rw&quot; <p>Tests for reader/writer options set as one would expect.</p> </li> <li>&quot;isa =&gt; ...&quot; <p>Validates that the attribute requires its value to be a given type.</p> </li> <li>&quot;does =&gt; ...&quot; <p>Validates that the attribute requires its value to do a given role.</p> </li> <li>&quot;builder =&gt; '...'&quot; <p>Validates that the attribute expects the method name given to be its builder.</p> </li> <li>&quot;default =&gt; ...&quot; <p>Validates that the attribute has the given default.</p> </li> <li>&quot;init_arg =&gt; '...'&quot; <p>Validates that the attribute has the given initial argument name.</p> </li> <li>&quot;lazy =&gt; 0|1&quot; <p>Validates that the attribute is/isn't lazy.</p> </li> <li>&quot;required =&gt; 0|1&quot; <p>Validates that setting the attribute's value is/isn't required.</p> </li>
</ul> <h2>VALIDATION METHODS</h2> <h3>validate_thing</h3>
<p>Runs a bunch of tests against the given $thing, as defined:</p>

<pre>    validate_thing $thing =&gt; (
        attributes =&gt; [ ... ],
        methods    =&gt; [ ... ],
        isa        =&gt; [ ... ],
        # ensures sugar is/is-not present
        sugar      =&gt; 0,
        # ensures $thing does these roles
        does       =&gt; [ ... ],
        # ensures $thing does not do these roles
        does_not   =&gt; [ ... ],
    );
</pre>
<p>$thing can be the name of a role or class, an object instance, or a metaclass.</p>
<ul> <li>&quot;-subtest =&gt; 'subtest name...'&quot; <p>If set, all tests run will be wrapped in a subtest, the name of which will be whatever &quot;-subtest&quot; is set to.</p> </li> <li>&quot;isa =&gt; [ ... ]&quot; <p>A list of superclasses thing should have.</p> </li> <li>&quot;anonymous =&gt; 0|1&quot; <p>Check to see if the class is/isn't anonymous.</p> </li> <li>&quot;does =&gt; [ ... ]&quot; <p>A list of roles the thing should do.</p> </li> <li>&quot;does_not =&gt; [ ... ]&quot; <p>A list of roles the thing should not do.</p> </li> <li>&quot;attributes =&gt; [ ... ]&quot; <p>The attributes list specified here is in the form of a list of names, each optionally followed by a hashref of options to test the attribute for; this hashref takes the same arguments &quot;validate_attribute&quot; does. e.g.:</p>  <pre>    validate_thing $thing =&gt; (
        attributes =&gt; [
            'foo',
            'bar',
            baz =&gt; { is =&gt; 'ro', ... },
            'bip',
        ],
    );
    </pre> </li> <li>&quot;methods =&gt; [ ... ]&quot; <p>A list of methods the thing should have; see &quot;has_method_ok&quot;.</p> </li> <li>&quot;no_methods =&gt; [ ... ]&quot; <p>A list of methods the thing should not have; see &quot;has_no_method_ok&quot;.</p> </li> <li>&quot;sugar =&gt; 0|1&quot; <p>Ensure that thing can/cannot do the standard Moose sugar.</p> </li> <li>&quot;metaclasses =&gt; { $mop =&gt; { ... }, ... }&quot; <p>Validates this thing's metaclasses: that is, given a MOP type (e.g. class, attribute, method, ...) and a hashref, find the associated metaclass of the given type and invoke &quot;validate_thing&quot; on it, using the hashref as options for &quot;validate_thing()&quot;.</p> <p>e.g.</p>  <pre>    validate_thing 'TestClass' =&gt; (
        metaclasses  =&gt; {
            attribute =&gt; {
                isa  =&gt; [ 'Moose::Meta::Attribute' ],
                does =&gt; [ 'MetaRole::attribute'    ],
            },
        },
    );
    </pre> <p>...yields:</p>  <pre>    # Subtest: Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
        ok 1 - TestClass's attribute metaclass has a metaclass
        ok 2 - TestClass's attribute metaclass is a Moose class
        ok 3 - TestClass's attribute metaclass isa Moose::Meta::Attribute
        ok 4 - TestClass's attribute metaclass does MetaRole::attribute
        1..4
    ok 1 - Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
    </pre> <p>Note that &quot;validate_class()&quot; and &quot;validate_role()&quot; implement this using &quot;class_metaclasses&quot; and &quot;role_metaclasses&quot;, respectively.</p> </li>
</ul> <h3>validate_role</h3>
<p>The same as &quot;validate_thing()&quot;, but ensures $thing is a role, and allows for additional role-specific tests.</p>

<pre>    validate_role $thing =&gt; (
        required_methods =&gt; [ ... ],
        # ...and all other options from validate_thing()
    );
</pre>
<ul> <li>&quot;-compose =&gt; 0|1&quot; <p>When true, attempt to compose the role into an anonymous class, then use it to run &quot;validate_class&quot;. The options we're given are passed to &quot;validate_class()&quot; directly, except that any &quot;required_methods&quot; entry is removed and its contents pushed onto &quot;methods&quot;. (A stub method for each entry in &quot;required_methods&quot; will also be created in the new class.)</p> <p>e.g.:</p>  <pre>    ok 1 - TestRole has a metaclass
    ok 2 - TestRole is a Moose role
    ok 3 - TestRole requires method blargh
    ok 4 - TestRole does TestRole
    ok 5 - TestRole does not do TestRole::Two
    ok 6 - TestRole has method method1
    ok 7 - TestRole has an attribute named bar
    # Subtest: role composed into Moose::Meta::Class::__ANON__::SERIAL::1
        ok 1 - TestRole's composed class has a metaclass
        ok 2 - TestRole's composed class is a Moose class
        ok 3 - TestRole's composed class does TestRole
        ok 4 - TestRole's composed class does not do TestRole::Two
        ok 5 - TestRole's composed class has method method1
        ok 6 - TestRole's composed class has method blargh
        ok 7 - TestRole's composed class has an attribute named bar
        1..7
    ok 8 - role composed into Moose::Meta::Class::__ANON__::SERIAL::1
    1..8
    </pre> </li> <li>&quot;-subtest =&gt; 'subtest name...'&quot; <p>If set, all tests run will be wrapped in a subtest, the name of which will be whatever &quot;-subtest&quot; is set to.</p> </li> <li>&quot;required_methods =&gt; [ ... ]&quot; <p>A list of methods the role requires a consuming class to supply.</p> </li> <li>&quot;before =&gt; [ ... ]&quot; <p>A list of methods the role expects to wrap before, on application to a class.</p> <p>See &quot;before&quot; in Moose for information on before method modifiers.</p> </li> <li>&quot;around =&gt; [ ... ]&quot; <p>A list of methods the role expects to wrap around, on application to a class.</p> <p>See &quot;around&quot; in Moose for information on around method modifiers.</p> </li> <li>&quot;after =&gt; [ ... ]&quot; <p>A list of methods the role expects to wrap after, on application to a class.</p> <p>See &quot;after&quot; in Moose for information on after method modifiers.</p> </li> <li>&quot;role_metaroles =&gt; { $mop =&gt; [ $role, ... ], ... }&quot; <p>Checks metaclasses to ensure the given metaroles are applied. See &quot;does_metaroles_ok&quot;.</p> </li> <li>&quot;no_role_metaroles =&gt; { $mop =&gt; [ $role, ... ], ... }&quot; <p>Checks metaclasses to ensure the given metaroles are applied. See &quot;does_not_metaroles_ok&quot;.</p> </li> <li>&quot;role_metaclasses =&gt; { $mop =&gt; { ... }, ... }&quot; <p>Validates this role's metaclasses: that is, given a MOP type (e.g. role, attribute, method, ...) and a hashref, find the associated metaclass of the given type and invoke &quot;validate_thing&quot; on it, using the hashref as options for &quot;validate_thing()&quot;.</p> <p>e.g.</p>  <pre>    validate_role 'TestRole' =&gt; (
        metaclasses  =&gt; {
            attribute =&gt; {
                isa  =&gt; [ 'Moose::Meta::Attribute' ],
                does =&gt; [ 'MetaRole::attribute'    ],
            },
        },
    );
    </pre> <p>...yields:</p>  <pre>    # Subtest: Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
        ok 1 - TestRole's attribute metaclass has a metaclass
        ok 2 - TestRole's attribute metaclass is a Moose class
        ok 3 - TestRole's attribute metaclass isa Moose::Meta::Attribute
        ok 4 - TestRole's attribute metaclass does MetaRole::attribute
        1..4
    ok 1 - Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
    </pre> <p>Note that &quot;validate_class()&quot; and &quot;validate_role()&quot; implement this using &quot;class_metaclasses&quot; and &quot;role_metaclasses&quot;, respectively.</p> </li> <li>&quot;class_metaclasses =&gt; { $mop =&gt; { ... }, ... }&quot; <p>As with role_metaclasses, above, except that this option is only used if &quot;-compose&quot; is also specified.</p> </li>
</ul> <h3>validate_class</h3>
<p>The same as &quot;validate_thing()&quot;, but ensures $thing is a class, and allows for additional class-specific tests.</p>

<pre>    validate_class $thing =&gt; (
        isa  =&gt; [ ... ],
        attributes =&gt; [ ... ],
        methods    =&gt; [ ... ],
        # ensures sugar is/is-not present
        sugar      =&gt; 0,
        # ensures $thing does these roles
        does       =&gt; [ ... ],
        # ensures $thing does not do these roles
        does_not   =&gt; [ ... ],
        # ...and all other options from validate_thing()
    );
</pre>
<ul> <li>&quot;-subtest =&gt; 'subtest name...'&quot; <p>If set, all tests run will be wrapped in a subtest, the name of which will be whatever &quot;-subtest&quot; is set to.</p> </li> <li>&quot;immutable =&gt; 0|1&quot; <p>Checks the class to see if it is/isn't immutable.</p> </li> <li>&quot;class_metaroles =&gt; { $mop =&gt; [ $role, ... ], ... }&quot; <p>Checks metaclasses to ensure the given metaroles are applied. See &quot;does_metaroles_ok&quot;.</p> </li> <li>&quot;no_class_metaroles =&gt; { $mop =&gt; [ $role, ... ], ... }&quot; <p>Checks metaclasses to ensure the given metaroles are applied. See &quot;does_not_metaroles_ok&quot;.</p> </li> <li>&quot;class_metaclasses =&gt; { $mop =&gt; { ... }, ... }&quot; <p>Validates this class' metaclasses: that is, given a MOP type (e.g. role, attribute, method, ...) and a hashref, find the associated metaclass of the given type and invoke &quot;validate_thing&quot; on it, using the hashref as options for &quot;validate_thing()&quot;.</p> <p>e.g.</p>  <pre>    validate_class 'TestClass' =&gt; (
        metaclasses  =&gt; {
            attribute =&gt; {
                isa  =&gt; [ 'Moose::Meta::Attribute' ],
                does =&gt; [ 'MetaRole::attribute'    ],
            },
        },
    );
    </pre> <p>...yields:</p>  <pre>    ok 1 - TestClass has a metaclass
    ok 2 - TestClass is a Moose class
    # Subtest: Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
        ok 1 - TestClass's attribute metaclass has a metaclass
        ok 2 - TestClass's attribute metaclass is a Moose class
        ok 3 - TestClass's attribute metaclass isa Moose::Meta::Attribute
        ok 4 - TestClass's attribute metaclass does MetaRole::attribute
        1..4
    ok 3 - Checking the attribute metaclass, Moose::Meta::Class::__ANON__::SERIAL::1
    </pre> </li>
</ul> <h3>validate_attribute</h3>
<p>&quot;validate_attribute()&quot; allows you to test how an attribute looks once built and attached to a class.</p>
<p>Let's say you have an attribute defined like this:</p>

<pre>    has foo =&gt; (
        traits  =&gt; [ 'TestRole' ],
        is      =&gt; 'ro',
        isa     =&gt; 'Int',
        builder =&gt; '_build_foo',
        lazy    =&gt; 1,
    );
</pre>
<p>You can use &quot;validate_attribute()&quot; to ensure that it's built out in the way you expect:</p>

<pre>    validate_attribute TestClass =&gt; foo =&gt; (
        # tests the attribute metaclass instance to ensure it does the roles
        -does =&gt; [ 'TestRole' ],
        # tests the attribute metaclass instance's inheritance
        -isa  =&gt; [ 'Moose::Meta::Attribute' ], # for demonstration's sake
        traits   =&gt; [ 'TestRole' ],
        isa      =&gt; 'Int',
        does     =&gt; 'Bar',
        handles  =&gt; { },
        reader   =&gt; 'foo',
        builder  =&gt; '_build_foo',
        default  =&gt; undef,
        init_arg =&gt; 'foo',
        lazy     =&gt; 1,
        required =&gt; undef,
    );
</pre>
<p>Options passed to &quot;validate_attribute()&quot; prefixed with &quot;-&quot; test the attribute's metaclass instance rather than a setting on the attribute; that is, &quot;-does&quot; ensures that the metaclass does a particular role (e.g. MooseX::AttributeShortcuts), while &quot;does&quot; tests the setting of the attribute to require the value do a given role.</p>
<p>This function takes all the options &quot;attribute_options_ok&quot; takes, as well as the following:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;-subtest =&gt; 'subtest name...'&quot; <p>If set, all tests run will be wrapped in a subtest, the name of which will be whatever &quot;-subtest&quot; is set to.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>Test::Moose</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/Test-Moose-More/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Chad Granum &lt;chad.granum@dreamhost.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2016, 2015, 2014, 2013, 2012 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
