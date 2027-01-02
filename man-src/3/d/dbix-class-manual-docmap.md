---
title: "DBIx::Class::Manual::DocMap(3)"
name: "dbix-class-manual-docmap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-docmap/"
description: "DBIx::Class::Manual::DocMap – What documentation do we have?"
---

<p>DBIx::Class::Manual::DocMap – What documentation do we have?</p> <h2>Manuals</h2>
<dl> 
<dt>DBIx::Class::Manual - User's Manual overview.</dt> 
 
<dt>DBIx::Class::Manual::QuickStart - Up and running with DBIC in 10 minutes.</dt> 
 
<dt>DBIx::Class::Manual::Intro - More detailed introduction to setting up and using DBIx::Class.</dt> 
 
<dt>DBIx::Class::Manual::SQLHackers - How to use DBIx::Class if you know SQL (external, available on CPAN)</dt> 
 
<dt>DBIx::Class::Manual::Joining - Joining tables with DBIx::Class.</dt> 
 
<dt>DBIx::Class::Manual::Features - A boatload of DBIx::Class features with links to respective documentation.</dt> 
 
<dt>DBIx::Class::Manual::Glossary - What do all those terms mean?</dt> 
 
<dt>DBIx::Class::Manual::Cookbook - Various short recipes on how to do things.</dt> 
 
<dt>DBIx::Class::Manual::FAQ - Frequently Asked Questions, gathered from IRC and the mailing list.</dt> 
 
<dt>DBIx::Class::Manual::Troubleshooting - What to do if things go wrong (diagnostics of known error messages).</dt> 

</dl> <h2>Some essential reference documentation</h2>
<p>The first two list items are the most important.</p>
<dl> 
<dt>&quot;search&quot; in DBIx::Class::ResultSet - Selecting and manipulating sets.</dt> 
<dd>The DSL (mini-language) for query composition is only partially explained there, see &quot;WHERE CLAUSES&quot; in SQL::Abstract::Classic for the complete details.</dd> 
<dt>$schema::Result::$resultclass - Classes representing a single result (row) from a DB query.</dt> 
<dd>Such classes normally subclass DBIx::Class::Core, the methods inherited from DBIx::Class::Row and DBIx::Class::Relationship::Base are used most often.</dd> 
<dt>DBIx::Class::ResultSetColumn - Perform operations on a single column of a ResultSet.</dt> 
 
<dt>DBIx::Class::ResultSource - Source/Table definition functions.</dt> 
 
<dt>DBIx::Class::Schema - Overall sources, and connection container.</dt> 
 
<dt>DBIx::Class::Relationship - Simple relationship declarations.</dt> 
 
<dt>DBIx::Class::Relationship::Base - Relationship declaration details.</dt> 
 
<dt>DBIx::Class::InflateColumn - Making objects out of your column values.</dt> 

</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
