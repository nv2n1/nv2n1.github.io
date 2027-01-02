---
title: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::FriendList(3)"
name: "dbix-class-schema-populatemore-test-schema-result-friendlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-populatemore-test-schema-result-friendlist/"
description: "DBIx::Class::Schema::PopulateMore::Test::Schema::Result::FriendList – An example Friends Class;"
---

<p>DBIx::Class::Schema::PopulateMore::Test::Schema::Result::FriendList – An example Friends Class;</p> <h2>DESCRIPTION</h2>
<p>Probably not the best way to do a friend list relationship.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following attributes.</p> <h2>PACKAGE METHODS</h2>
<p>This module defines the following package methods</p> <h3>table</h3>
<p>Name of the Physical table in the database</p> <h3>add_columns</h3>
<p>Add columns and meta information</p>
<p><i>fk_person_id</i></p>
<p>ID of the person with friends</p>
<p><i>fk_friend_id</i></p>
<p>Who is the friend?</p> <h3>primary_key</h3>
<p>Sets the Primary keys for this table</p> <h3>befriender</h3>
<p>The person that 'owns' the friendship (list)</p> <h3>friendee</h3>
<p>The actual friend that befriender is listing</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h2>AUTHOR</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For authorship information</p> <h2>LICENSE</h2>
<p>Please see DBIx::Class::Schema::PopulateMore For licensing terms.</p>
