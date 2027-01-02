---
title: "DBIx::Class::ResultSet::RecursiveUpdate(3)"
name: "dbix-class-resultset-recursiveupdate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultset-recursiveupdate/"
description: "DBIx::Class::ResultSet::RecursiveUpdate – like update_or_create - but recursive"
---

<p>DBIx::Class::ResultSet::RecursiveUpdate – like update_or_create - but recursive</p> <h2>VERSION</h2>
<p>version 0.45</p> <h2>SYNOPSIS</h2>
<pre><code>    # The functional interface:
    my $schema = MyDB::Schema-&gt;connect();
    my $new_item = DBIx::Class::ResultSet::RecursiveUpdate::Functions::recursive_update(
        resultset =&gt; $schema-&gt;resultset('User'),
        updates =&gt; {
            id =&gt; 1,
            owned_dvds =&gt; [
                {
                    title =&gt; "One Flew Over the Cuckoo's Nest"
                }
            ]
        },
        unknown_params_ok =&gt; 1,
    );
    # As ResultSet subclass:
    __PACKAGE__-&gt;load_namespaces( default_resultset_class =&gt; '+DBIx::Class::ResultSet::RecursiveUpdate' );
    # in the Schema file (see t/lib/DBSchema.pm).  Or appropriate 'use base' in the ResultSet classes.
    my $user = $schema-&gt;resultset('User')-&gt;recursive_update({
        id =&gt; 1,
        owned_dvds =&gt; [
            {
                title =&gt; "One Flew Over the Cuckoo's Nest"
            }
        ]
    }, {
        unknown_params_ok =&gt; 1,
    });
    # You'll get a warning if you pass non-result specific data to
    # recursive_update. See L&lt;/"Additional data in the updates hashref"&gt;
    # for more information how to prevent this.</code></pre><h2>DESCRIPTION</h2>
<p>You can feed the -&gt;create method of DBIx::Class with a recursive datastructure and have the related records created. Unfortunately you cannot do a similar thing with update_or_create. This module tries to fill that void until DBIx::Class has an api itself.</p>
<p>The functional interface can be used without modifications of the model, for example by form processors like HTML::FormHandler::Model::DBIC.</p>
<p>It is a base class for DBIx::Class::ResultSets providing the method recursive_update which works just like update_or_create but can recursively update or create result objects composed of multiple rows. All rows need to be identified by primary keys so you need to provide them in the update structure (unless they can be deduced from the parent row. For example a related row of a belongs_to relationship). If any of the primary key columns are missing, a new row will be created, with the expectation that the missing columns will be filled by it (as in the case of auto_increment primary keys).</p>
<p>If the resultset itself stores an assignment for the primary key, like in the case of:</p>

<pre>    my $restricted_rs = $user_rs-&gt;search( { id =&gt; 1 } );
</pre>
<p>you need to inform recursive_update about the additional predicate with the fixed_fields attribute:</p>

<pre>    my $user = $restricted_rs-&gt;recursive_update( {
            owned_dvds =&gt; [
            {
                title =&gt; 'One Flew Over the Cuckoo's Nest'
            }
            ]
        },
        {
            fixed_fields =&gt; [ 'id' ],
        }
    );
</pre>
<p>For a many_to_many (pseudo) relation you can supply a list of primary keys from the other table and it will link the record at hand to those and only those records identified by them. This is convenient for handling web forms with check boxes (or a select field with multiple choice) that lets you update such (pseudo) relations.</p>
<p>For a description how to set up base classes for ResultSets see &quot;load_namespaces&quot; in DBIx::Class::Schema.</p> <h3>Additional data in the updates hashref</h3>
<p>If you pass additional data to recursive_update which doesn't match a column name, column accessor, relationship or many-to-many helper accessor, it will throw a warning by default. To disable this behaviour you can set the unknown_params_ok attribute to a true value.</p>
<p>The warning thrown is: &quot;No such column, relationship, many-to-many helper accessor or generic accessor '$key'&quot;</p>
<p>When used by HTML::FormHandler::Model::DBIC this can happen if you have additional form fields that aren't relevant to the database but don't have the noupdate attribute set to a true value.</p>
<p>NOTE: in a future version this behaviour will change and throw an exception instead of a warning!</p> <h2>DESIGN CHOICES</h2>
<p>Columns and relationships which are excluded from the updates hashref aren't touched at all.</p> <h3>Treatment of belongs_to relations</h3>
<p>In case the relationship is included but undefined in the updates hashref, all columns forming the relationship will be set to null. If not all of them are nullable, DBIx::Class will throw an error.</p>
<p>Updating the relationship:</p>

<pre>    my $dvd = $dvd_rs-&gt;recursive_update( {
        id    =&gt; 1,
        owner =&gt; $user-&gt;id,
    });
</pre>
<p>Clearing the relationship (only works if cols are nullable!):</p>

<pre>    my $dvd = $dvd_rs-&gt;recursive_update( {
        id    =&gt; 1,
        owner =&gt; undef,
    });
</pre>
<p>Updating a relationship including its (full) primary key:</p>

<pre>    my $dvd = $dvd_rs-&gt;recursive_update( {
        id    =&gt; 1,
        owner =&gt; {
            id   =&gt; 2,
            name =&gt; &quot;George&quot;,
        },
    });
</pre> <h3>Treatment of might_have relationships</h3>
<p>In case the relationship is included but undefined in the updates hashref, all columns forming the relationship will be set to null.</p>
<p>Updating the relationship:</p>

<pre>    my $user = $user_rs-&gt;recursive_update( {
        id =&gt; 1,
        address =&gt; {
            street =&gt; &quot;101 Main Street&quot;,
            city   =&gt; &quot;Podunk&quot;,
            state  =&gt; &quot;New York&quot;,
        }
    });
</pre>
<p>Clearing the relationship:</p>

<pre>    my $user = $user_rs-&gt;recursive_update( {
        id =&gt; 1,
        address =&gt; undef,
    });
</pre> <h3>Treatment of has_many relations</h3>
<p>If a relationship key is included in the data structure with a value of undef or an empty array, all existing related rows will be deleted, or their foreign key columns will be set to null.</p>
<p>The exact behaviour depends on the nullability of the foreign key columns and the value of the &quot;if_not_submitted&quot; parameter. The parameter defaults to undefined which neither nullifies nor deletes.</p>
<p>When the array contains elements they are updated if they exist, created when not and deleted if not included.</p>
<p><i>All foreign table columns are nullable</i></p>
<p>In this case recursive_update defaults to nullifying the foreign columns.</p>
<p><i>Not all foreign table columns are nullable</i></p>
<p>In this case recursive_update deletes the foreign rows.</p>
<p>Updating the relationship:</p>

<pre>    Passing ids:
    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; [1, 2],
    });
    Passing hashrefs:
    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; [
            {
                name =&gt; 'temp name 1',
            },
            {
                name =&gt; 'temp name 2',
            },
        ],
    });
    Passing objects:
    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; [ $dvd1, $dvd2 ],
    });
    You can even mix them:
    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; [ 1, { id =&gt; 2 } ],
    });
</pre>
<p>Clearing the relationship:</p>

<pre>    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; undef,
    });
    This is the same as passing an empty array:
    my $user = $user_rs-&gt;recursive_update( {
        id         =&gt; 1,
        owned_dvds =&gt; [],
    });
</pre> <h3>Treatment of many-to-many pseudo relations</h3>
<p>If a many-to-many accessor key is included in the data structure with a value of undef or an empty array, all existing related rows are unlinked.</p>
<p>When the array contains elements they are updated if they exist, created when not and deleted if not included.</p>
<p>RecursiveUpdate defaults to calling 'set_$rel' to update many-to-many relationships. See &quot;many_to_many&quot; in DBIx::Class::Relationship for details. set_$rel effectively removes and re-adds all relationship data, even if the set of related items did not change at all.</p>
<p>If DBIx::Class::IntrospectableM2M is in use, RecursiveUpdate will look up the corresponding has_many relationship and use this to recursively update the many-to-many relationship.</p>
<p>While both mechanisms have the same final result, deleting and re-adding all relationship data can have unwanted consequences if triggers or method modifiers are defined or logging modules like DBIx::Class::AuditLog are in use.</p>
<p>The traditional &quot;set_$rel&quot; behaviour can be forced by passing &quot;m2m_force_set_rel =&gt; 1&quot; to recursive_update.</p>
<p>See &quot;is_m2m&quot; for many-to-many pseudo relationship detection.</p>
<p>Updating the relationship:</p>

<pre>    Passing ids:
    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [1, 2],
    });
    Passing hashrefs:
    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [
            {
                id   =&gt; 1,
                file =&gt; 'file0'
            },
            {
                id   =&gt; 2,
                file =&gt; 'file1',
            },
        ],
    });
    Passing objects:
    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [ $tag1, $tag2 ],
    });
    You can even mix them:
    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [ 2, { id =&gt; 3 } ],
    });
</pre>
<p>Clearing the relationship:</p>

<pre>    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; undef,
    });
    This is the same as passing an empty array:
    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [],
    });
</pre>
<p>Make sure that set_$rel used to update many-to-many relationships even if IntrospectableM2M is loaded:</p>

<pre>    my $dvd = $dvd_rs-&gt;recursive_update( {
        id   =&gt; 1,
        tags =&gt; [1, 2],
    },
    { m2m_force_set_rel =&gt; 1 },
    );
</pre>  <h2>METHODS</h2> <h3>recursive_update</h3>
<p>The method that does the work here.</p> <h3>is_m2m</h3>
<dl> 
<dt>Arguments: $name</dt> 
 
<dt>Return Value: true, if $name is a many to many pseudo-relationship</dt> 

</dl>
<p>The function gets the information about m2m relations from DBIx::Class::IntrospectableM2M. If it isn't loaded in the ResultSource class, the code relies on the fact:</p>

<pre>    if($object-&gt;can($name) and
             !$object-&gt;result_source-&gt;has_relationship($name) and
             $object-&gt;can( 'set_' . $name )
         )
</pre>
<p>to identify a many to many pseudo relationship. In a similar ugly way the ResultSource of that many to many pseudo relationship is detected.</p>
<p>So if you need many to many pseudo relationship support, it's strongly recommended to load DBIx::Class::IntrospectableM2M in your ResultSource class!</p> <h3>get_m2m_source</h3>
<dl> 
<dt>Arguments: $name</dt> 
 
<dt>Return Value: $result_source</dt> 

</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>DBIx::Class::RecursiveUpdate requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<pre>    DBIx::Class
</pre>
<p>optional but recommended: <br/> DBIx::Class::IntrospectableM2M</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The list of reported bugs can be viewed at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=DBIx-Class-ResultSet-RecursiveUpdate&gt;.</p>
<p>Please report any bugs or feature requests to &quot;bug-DBIx-Class-ResultSet-RecursiveUpdate@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Zbigniew Lukasiak &lt;zby@cpan.org&gt;</li> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</li> <li>Gerda Shank &lt;gshank@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Zbigniew Lukasiak, John Napiorkowski, Alexander Hartmaier.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
