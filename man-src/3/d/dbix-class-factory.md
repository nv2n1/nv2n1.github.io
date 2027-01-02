---
title: "DBIx::Class::Factory(3)"
name: "dbix-class-factory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-factory/"
description: "DBIx::Class::Factory – factory-style fixtures for DBIx::Class"
---

<p>DBIx::Class::Factory – factory-style fixtures for DBIx::Class</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<p>Create factory:</p><pre><code>    package My::UserFactory;
    use base qw(DBIx::Class::Factory);
    __PACKAGE__-&gt;resultset(My::Schema-&gt;resultset('User'));
    __PACKAGE__-&gt;fields({
        name =&gt; __PACKAGE__-&gt;seq(sub {'User #' . shift}),
        status =&gt; 'new',
    });
    package My::SuperUserFactory;
    use base qw(DBIx::Class::Factory);
    __PACKAGE__-&gt;base_factory('My::UserFactory');
    __PACKAGE__-&gt;field(superuser =&gt; 1);</code></pre><p>Use factory:</p><pre><code>    my $user = My::UserFactory-&gt;create();
    my @verified_users = @{ My::UserFactory-&gt;create_batch(3, {status =&gt; 'verified'}) };
    my $superuser = My::SuperUserFactory-&gt;build();
    $superuser-&gt;insert();</code></pre><h2>DESCRIPTION</h2>
<p>Ruby has &quot;factory_girl&quot;, Python has &quot;factory_boy&quot;. Now Perl has &quot;DBIx::Class::Factory&quot;.</p>
<p>Creating big fixture batches may be a pain. This module provides easy way of creating data in database via DBIx::Class.</p>
<p>To create a factory just derive from DBIx::Class::Factory and apply some settings. You can also add some data at the moment of creating instance, redefining factory defaults.</p>
<p>Tests for this module contains a bunch of useful examples.</p> <h2>METHODS</h2> <h3>Factory settings</h3>
<dl> 
<dt><b>base_factory</b></dt> 
<dd>Use this to create one factory derived from another. Don't use direct inheritance.</dd> 
<dt><b>resultset</b></dt> 
<dd>Set resultset this factory is going to work with.</dd> 
<dt><b>fields</b></dt> 
<dd>Accept hashref as an argument. Add fields to factory. See &quot;field&quot; for more details.</dd> 
<dt><b>field</b></dt> 
<dd> <pre>    __PACKAGE__-&gt;field($name =&gt; $value);
    </pre> <p>Add field to the factory. $name is directly used in resultset's &quot;new&quot; method. $value must be any value or helper result (see &quot;Helpers&quot;). &quot;CODEREF&quot; as a value will be used as callback. However, you must not rely on this, it can be changed in future releases — use &quot;callback&quot; helper instead.</p> </dd> 
<dt><b>exclude</b></dt> 
<dd>Sometimes you want some fields to be in the factory but not in the created object. <p>You can use &quot;exclude&quot; to exclude them. Both arrayref and scalar are accepted.</p>  <pre>    {
        package My::UserFactory;
        use base qw(DBIx::Class::Factory);
        __PACKAGE__-&gt;resultset(My::Schema-&gt;resultset('User'));
        __PACKAGE__-&gt;exclude('all_names');
        __PACKAGE__-&gt;fields({
            first_name =&gt; __PACKAGE__-&gt;callback(sub {shift-&gt;get('all_names')}),
            last_name =&gt; __PACKAGE__-&gt;callback(sub {shift-&gt;get('all_names')}),
        });
    }
    My::UserFactory-&gt;create({all_names =&gt; 'Bond'});
    </pre> </dd>
</dl> <h3>Helpers</h3>
<p>Sometimes you want the value of the field to be not just static value but something special. Helpers are here for that.</p>
<dl> 
<dt><b>callback</b></dt> 
<dd>Sometimes you want field value to be calculated every time fields for object are created. Just provide &quot;callback&quot; as a value in that case. <p>It will be called with the DBIx::Class::Factory::Fields instance as an argument.</p>  <pre>    __PACKAGE__-&gt;fields({
        status =&gt; __PACKAGE__-&gt;callback(sub {
            my ($fields) = @_;
    
            return $fields-&gt;get('superuser') ? 3 : 5;
        }),
    });
    </pre> </dd> 
<dt><b>seq</b></dt> 
<dd>Same as &quot;callback&quot;, but the callback is called with an additional first argument: the iterating counter. <p>You can also provide the initial value of the counter (0 is default).</p>  <pre>    __PACKAGE__-&gt;field(id =&gt; __PACKAGE__-&gt;seq(sub {shift}, 1));
    </pre> </dd> 
<dt><b>related_factory</b></dt> 
<dd>This helper just calls another factory's &quot;get_fields&quot; method. Thanks to &quot;DBIx::Class&quot;, the returned data will be used to create a related object.  <pre>    package My::UserFactory;
    use base qw(DBIx::Class::Factory);
    __PACKAGE__-&gt;resultset(My::Schema-&gt;resultset('User'));
    __PACKAGE__-&gt;fields({
        # create a new city if it's not specified
        city =&gt; __PACKAGE__-&gt;related_factory('My::CityFactory'),
    });
    </pre> </dd> 
<dt><b>related_factory_batch</b></dt> 
<dd>Same as &quot;related_factory&quot;, but calls &quot;get_fields_batch&quot; method.  <pre>    __PACKAGE__-&gt;fields({
        # Add three accounts to the user
        accounts =&gt; __PACKAGE__-&gt;related_factory_batch(3, 'My::AccountFactory')
    });
    </pre> </dd>
</dl> <h3>Factory actions</h3>
<dl> 
<dt><b>get_fields</b></dt> 
<dd>Returns fields that will be used to create object without creating something.</dd> 
<dt><b>build</b></dt> 
<dd>Creates DBIx::Class::Row object without saving it to a database.</dd> 
<dt><b>create</b></dt> 
<dd>Creates DBIx::Class::Row object and saves it to a database. <p>&quot;discard_changes&quot; in DBIx::Class::Row is also called on the created object.</p> </dd> 
<dt><b>get_fields_batch</b></dt> 
<dd>Runs &quot;get_fields&quot; &quot;n&quot; times and returns arrayref of results.</dd> 
<dt><b>build_batch</b></dt> 
<dd>Runs &quot;build&quot; &quot;n&quot; times and returns arrayref of results.</dd> 
<dt><b>create_batch</b></dt> 
<dd>Runs &quot;create&quot; &quot;n&quot; times and returns arrayref of results.</dd>
</dl> <h3>Hooks</h3>
<p>You can define the following methods in your factory to be executed after corresponding methods.</p>
<p>They take result of the corresponding methods as an argument and must return the new one.</p>
<dl> 
<dt><b>after_get_fields</b></dt> 
 
<dt><b>after_build</b></dt> 
 
<dt><b>after_create</b></dt> 
<dd> <pre>    sub after_create {
        my ($class, $user_row) = @_;
        $user_row-&gt;auth();
        return $user_row;
    }
    </pre> </dd>
</dl> <h2>DEDICATION</h2>
<p>This module is lovingly dedicated to my wife Catherine.</p> <h2>AUTHOR</h2>
<p>Vadim Pushtaev, &quot;pushtaev@cpan.org&quot;</p> <h2>BUGS AND FEATURES</h2>
<p>Bugs are possible, feature requests are welcome. Write me as soon as possible.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Vadim Pushtaev.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
