---
title: "DBIx::Class::Schema::PopulateMore(3)"
name: "dbix-class-schema-populatemore"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore/"
description: "DBIx::Class::Schema::PopulateMore – An enhanced populate method"
---

<p>DBIx::Class::Schema::PopulateMore – An enhanced populate method</p> <h2>VERSION</h2>
<p>Version 0.19</p> <h2>SYNOPSIS</h2>
<p>The following is example usage for this component.</p><pre><code>        package Myapp::Schema;
        use base qw/DBIx::Class::Schema/;
        
        __PACKAGE__-&gt;load_components(qw/Schema::PopulateMore/);
        __PACKAGE__-&gt;load_namespaces();
        
        ## All the rest of your setup</code></pre><p>Then assuming you have ResultSources of Gender, Person and FriendList:</p><pre><code>        my $setup_rows = [
        
                {Gender =&gt; {
                        fields =&gt; 'label',
                        data =&gt; {
                                male =&gt; 'male',
                                female =&gt; 'female',
                        }}},
                        
                {Person =&gt; {
                        fields =&gt; ['name', 'age', 'gender'],
                        data =&gt; {
                                john =&gt; ['john', 38, "!Index:Gender.male"],
                                jane =&gt; ['jane', 40, '!Index:Gender.female'],
                        }}},
                
                {FriendList =&gt; {
                        fields =&gt; ['person', 'friend', 'created_date'],
                        data =&gt; {
                                john_jane =&gt; [
                                        '!Index:Person.john',
                                        '!Index:Person.jane'
                                        '!Date: March 30, 1996',
                                ],
                        }}},
        ];
        
        $schema-&gt;populate_more($setup_rows);</code></pre><p>Please see the test cases for more detailed examples.</p><h2>DESCRIPTION</h2>
<p>This is a DBIx::Class::Schema component that provides an enhanced version of the builtin method &quot;populate&quot; in DBIx::Class::Schema. What it does is make it easier when you are doing a first time setup and need to insert a bunch of rows, like the first time you deploy a new database, or after you update it.</p>
<p>It's not as full featured as DBIx::Class::Fixtures but is targeted more directly at making it easier to just take a prewritten perl structure --or one loaded from a configuration file-- and setup your database.</p>
<p>Most of us using DBIx::CLass have written a version of this at one time or another. What is special to this component is the fact that unlike the normal populate method you can insert to multiple result_sources in one go. While doing this, we index the created rows so as to make it easy to reference them in relationships. I did this because I think it's very ugly to have to type in all the primary keys by hand, particularly if your PK is multi column, or is using some lengthy format such as uuid. Also, we can embed expansion commands in the row values to do inflation for us. For example, any value starting with &quot;!Index:&quot; will substitute it's value for that of the relating fields in the named row.</p>
<p>This distribution supplies three expansion commands:</p>
<dl> 
<dt>Index</dt> 
<dd>Use for creating relationships. This is a string in the form of &quot;Source.Label&quot; where the Source is the name of the result source that you are creating rows in and Label is a key name from the key part of the data hash.</dd> 
<dt>Env</dt> 
<dd>Get's it's value from %ENV. Typically this will be setup in your shell or at application runtime. This is a string in the form of &quot;!Env:MY_ENV_VAR&quot;</dd> 
<dt>Date</dt> 
<dd>converts it's value to a DateTime object. Will use a various methods to try and coerce a string, like &quot;today&quot;, or &quot;January 6, 1974&quot;. Makes it easier to insert dates into your database without knowing or caring about the expected format. For this to work correctly, you need to use the class component DBIx::Class::InflateColumn::DateTime and mark your column data type as 'datetime' or similar.</dd> 
<dt>Find</dt> 
<dd>Used for when you want the value of something that you expect already exists in the database (but for which you didn't just populatemore for, use 'Index' for that case.) Use cases for this include lookup style tables, like 'Status' or 'Gender', 'State', etc. which you may already have installed. This is a string in the form of '!Find:Source.[key1=val1,key2=val2,...'. <p>If your find doesn't return a single result, expect an error.</p> <p>It's trivial to write more; please feel free to post me your contributions.</p> </dd>
</dl>
<p>Please note the when inserting rows, we are actually calling &quot;create_or_update&quot; on each data item, so this will not be as fast as using $schema-&gt;bulk_insert.</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>populate_more ($ArrayRef||@Array)</h3>
<p>Given an arrayref formatted as in the &quot;SYNOPSIS&quot; example, populate a rows in a database. Confesses on errors.</p>
<p>We allow a few different inputs to make it less verbose to use under different situations, as well as format nicely using your configuration format of choice.</p>
<p>The $ArrayRef contains one or more elements in the following pattern;</p>

<pre>        $schema-&gt;populate_more([
                {Source1 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                }}},
                {Source2 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                }}},
        ]);
</pre>
<p>The @Array version can be one of the following:</p>

<pre>        ## Option One
        $schema-&gt;populate_more(
                {Source1 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                }}},
                {Source2 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                }}},
        );
        ## Option Two
        $schema-&gt;populate_more(
                Source1 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                        }
                },
                Source2 =&gt; {
                        fields =&gt; [qw/ column belongs_to has_many/],
                        data =&gt; {
                                key_1 =&gt; ['value', $row, \@rows ],
                        }
                },
        );
</pre>
<p>The last option is probably your choice if you are building a Perl structure directly, since it's the least verbose.</p>
<p>'SourceX' is the name of a DBIC source (as in $schema-&gt;resultset($Source)-&gt;...) while fields is an arrayref of either columns or named relationships and data is a hashref of rows that you will insert into the Source.</p>
<p>See &quot;SYNOPSIS&quot; for more.</p> <h2>ARGUMENT NOTES</h2>
<p>The perl structure used in &quot;populate_more&quot; was designed to be reasonable friendly to type in most of the popular configuration formats. For example, the above serialized to YAML would look like:</p>

<pre>        - Gender:
                fields: label   
                data:
                  female: female
                  male: male
        - Person:
                fields:
                  - name
                  - age
                  - gender
                data:
                  jane:
                        - jane
                        - 40
                        - '!Index:Gender.female'
                  john:
                        - john
                        - 38
                        - !Index:Gender.male'
        - FriendList:
                fields:
                  - person
                  - friend      
                  - created_date
                data:
                  john_jane:
                        - '!Index:Person.john'
                        - '!Index:Person.jane'
                        - '!Date: March 30, 1996'
</pre>
<p>Since the argument is an arrayref or an array, the same base result source can appear as many times as you like. This could be useful when a second insert to a given source requires completion of other inserts. The insert order follows the index of the arrayref you create.</p> <h2>AUTHOR</h2>
<p>John Napiorkowski, &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to:</p>

<pre>        C&lt;bug-DBIx-Class-Schema-PopulateMore at rt.cpan.org&gt;
</pre>
<p>or through the web interface at:</p>

<pre>        L&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=DBIx-Class-Schema-PopulateMore&gt;
</pre>
<p>I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc DBIx::Class::Schema::PopulateMore
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=DBIx-Class-Schema-PopulateMore&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/DBIx-Class-Schema-PopulateMore&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/DBIx-Class-Schema-PopulateMore&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/DBIx-Class-Schema-PopulateMore&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the entire DBIx::Class team for providing such a useful and extensible ORM. Also thanks to the Moose developers for making it fun and easy to write beautiful Perl.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011, John Napiorkowski</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
