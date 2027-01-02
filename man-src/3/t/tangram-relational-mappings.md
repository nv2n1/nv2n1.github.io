---
title: "Tangram::Relational::Mappings(3)"
name: "tangram-relational-mappings"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-relational-mappings/"
description: "Tangram::Relational::Mappings – Mapping inheritance"
---

<p>Tangram::Relational::Mappings – Mapping inheritance</p> <h2>DESCRIPTION</h2>
<p>There are many ways of representing inheritance relationships in a relational database. This document describes three popular ways and how Tangram supports them.</p> <h2>STRATEGIES FOR MAPPING INHERITANCE</h2>
<p>Inheritance is a concept that has no equivalent in the relational world. However, it is possible to implement it by using strict disciplines and a combination of relational features like tables and foreign keys.</p>
<p>One of the paramount issues about mapping inheritance is how well the mapping supports polymorphism. Any Object-Oriented persistence facility that deserves its name needs to allow the retrieval of all the Fruits, and return a heterogeneous collection of Apples, Oranges and Bananas. Also, it must perform this operation in an efficient manner. In particular, polymorphic retrieval should not cost one SELECT per retrieved object.</p>
<p>A secondary - yet important - issue is how well the mapping plays by the rules of orthogonal orthodoxy.</p>
<p>Another issue we'll examine is how well the mapping supports 'complex' queries, that is, queries that involve several objects.</p>
<p>Three strategies are in common use, that go by the name Vertical, Horizontal and Filtered mapping. They all have advantages and disadvantages.</p>
<p>The following sections describe the three strategies in details. They make use of a simple object model to illustrate the mappings.</p>

<pre>                          +---------------------+
                          |        Person       |
                          |      {abstract}     |
     +---------&lt;------- 1 +---------------------+
     |                    | name: string        |
     |                    +---------------------+
     |                               |
     |                               ^
     |                               |
     |            +------------------+---------------------+
     |            |                                        |
     |   +---------------+                        +-----------------+
     V   | NaturalPerson |                        |    LegalPerson  |
     |   +---------------+                        +-----------------+
     |   |  age: integer |                        | form: string    |
     |   +---------------+                        +-----------------+
     |
     |
     |
     |                    +---------------------+
     +--------&gt;-------- * |        Vehicle      |
                          |       {abstract}    |
                          +---------------------+
                          | make: string        |
                          +---------------------+
                                     |
                                     ^
                                     |
                  +------------------+-------------------+
                  |                                      |
         +---------------+                      +-----------------+
         |      Car      |                      |      Plane      |
         +---------------+                      +-----------------+
         | plate: string |                      | ident: string   |
         +---------------+                      +-----------------+
</pre>  <h2>description</h2>
<p>Each <i>concrete</i> class is mapped onto a single table. Each row in the table describes the persistent state of one object.</p>
<p>The attributes are mapped onto columns, usually one column per attribute but not necessarily. For example, collections may be stored elsewhere (for example on a link table) and thus require no column on the class' table.</p>
<p>In effect, the database looks like this:</p>

<pre>         +---------------+
         | NaturalPerson |
         +------+--------+-------+------+
         |  id  |  name          | age  |
         ================================
         |  17  | Bill Gates     |  46  |
         +------+----------------+------+
         |  23  | Georges Bush   |  50  |
         +------+----------------+------+
         +-------------+
         | LegalPerson |
         +------+------+---------+------+
         |  id  |  name          | form |
         ================================
         |  36  |  Microsoft     |  Inc |
         +------+----------------+------+
         +------+
         | Car  |
         +------+-------+----------------+--------+
         |  id  | owner |  make          | plate  |
         ==========================================
         |  12  |  17   | Saab           | BILL-1 |
         +------+-------+----------------+--------+
         |  50  |  36   | Miata          | MS-001 |
         +------+-------+----------------+--------+
         |  51  |  36   | Miata          | MS-002 |
         +------+-------+----------------+--------+
         +-------+
         | Plane |
         +------++-----+----------------+--------+
         |  id  | owner|  make          | ident  |
         =========================================
         |  29  |  23  |  Boeing        | AF-001 |
         +------+------+----------------+--------+
</pre> <h3>advantages</h3>
<p>Polymorphic retrieval costs one SELECT per concrete conforming class; retrieving all the Persons costs two SELECTs. These SELECTs, however, don't use joins - an expensive operation. In our example, retrieving all the Persons requires the following two SELECTs:</p>

<pre>   SELECT id, name, age FROM NaturalPerson
   SELECT id, name, form FROM LegalPerson
</pre> <h3>disadvantages</h3>
<p>This mapping is reasonable with regard to relational orthodoxy, but not perfect: the 'name' column is present on two different tables, with the same semantic.</p>
<p>The biggest drawback, however, happens when you try to perfrom complex queries. Suppose oyu want to retrieve all the Persons (Natural- or Legal-) that own a Vehicle of make 'Saab' (be it a Car or a Plane). Sticking with equijoins, the cost of the operation is four SELECTs:</p>

<pre>   SELECT NaturalPerson.id, NaturalPerson.name, NaturalPerson.age
      FROM NaturalPerson, Car
      WHERE Car.owner = NaturalPerson.id
   SELECT NaturalPerson.id, NaturalPerson.name, NaturalPerson.age
      FROM NaturalPerson, Plane
      WHERE Plane.owner = NaturalPerson.id
   SELECT LegalPerson.id, LegalPerson.name, LegalPerson.form
      FROM LegalPerson, Car
      WHERE Car.owner = LegalPerson.id
   SELECT LegalPerson.id, LegalPerson.name, LegalPerson.form
      FROM LegalPerson, Plane
      WHERE Plane.owner = LegalPerson.id
</pre>
<p>When the depth of the hierarchies increase, the combinatory explosion makes complex queries prohibitive.</p> <h2>Vertical Mapping</h2> <h3>description</h3>
<p>Each class has its corresponding table, which contains only the class' direct fields. In other words, the table doesn't store the inherited fields. Both concrete and abstract classes get a table. The state of an object is thus scattered over several tables.</p>
<p>For example:</p>

<pre>         +--------+
         | Person |
         +------+-+------+-------+
         |  id  |  name          |
         =========================
         |  17  | Bill Gates     |
         +------+----------------+
         |  23  | Georges Bush   |
         +------+----------------+
         |  36  | Microsoft      |
         +------+----------------+
         +---------------+     +-------------+
         | NaturalPerson |     | LegalPerson |
         +------+--------+     +-------+-----++
         |  id  | age    |     |  id   | form |
         =================     ================
         |  17  |  46    |     |  36   |  Inc |
         +------+--------+     +-------+------+
         |  23  |  50    |
         +------+--------+
         +---------+
         | Vehicle |
         +------+--+----+----------------+
         |  id  | owner |  make          |
         =================================
         |  12  | 17    | Saab           |
         +------+-------+----------------+
         |  29  | 23    | AF-001         |
         +------+-------+----------------+
         |  50  | 36    | Miata          |
         +------+-------+----------------+
         |  51  | 36    | Miata          |
         +------+-------+----------------+
         +------+              +-------+
         | Car  |              | Plane |
         +------++--------+    +-------+--------+
         |  id   | plate  |    |  id   | ident  |
         ==================    ==================
         |  12   | BILL-1 |    |  29   | AF-001 |
         +-------+--------+    +-------+--------+
         |  50   | MS-001 |
         +-------+--------+
         |  51   | MS-002 |
         +-------+--------+
</pre>
<p>Polymorphic retrieval is achieved by issuing one SELECT per concrete conforming class; retrieving In our example, retrieving all the Persons requires the following two SELECTs:</p>

<pre>   SELECT Person.id, Person.name, NaturalPerson.age
      FROM Person, NaturalPerson
      WHERE Person.id = NaturalPerson.id
   SELECT Person.id, Person.name, LegalPerson.form
      FROM Person, LegalPerson
      WHERE Person.id = LegalPerson.id
</pre>
<p>This mapping sometimes needs an extra column that carries a type identifier. In our example, we take the very resonable assumption that Person is an abstract class. Had we decided to allow 'pure' Persons, we would have been faced with the following problem: the Person table would contain rows that describe pure Persons, but also rows that describe the Person part of Natural- and LegalPersons. We would need to filter those incomplete objects out when retrieving the pure Persons. Thus the Person table would look like this:</p>

<pre>         +--------+
         | Person |
         +-----+--+---+----------------+
         | id  | type |  name          |
         ===============================
         | 13  | 1    | Pure Person    |
         +-----+------+----------------+
         | 17  | 2    | Bill Gates     |
         +-----+------+----------------+
         | 23  | 2    | Georges Bush   |
         +-----+------+----------------+
         | 36  | 3    | Microsoft      |
         +-----+------+----------------+
</pre>
<p>In this case, we need an extra SELECT for retrieving pure Persons:</p>

<pre>   SELECT Person.id, Person.name
      FROM Person
      WHERE Person.type IN (1)
</pre> <h3>advantages</h3>
<p>From the relational point of view, this mapping is excellent: the resulting database is in third normal form.</p>
<p>This mapping also supports complex queries very well. Take the Saab owners example again: we don't need to involve the Car nor Plane tables in the query. As a result, two SELECTs suffice:</p>

<pre>   SELECT Person.id, Person.name, NaturalPerson.age
      FROM Person, NaturalPerson, Vehicle
      WHERE Person.id = NaturalPerson.id AND Vehicle.owner = Person.id
   SELECT Person.id, Person.name, LegalPerson.form
      FROM Person, LegalPerson, Vehicle
      WHERE Person.id = LegalPerson.id AND Vehicle.owner = Person.id
</pre> <h3>disadvantages</h3>
<p>The mapping potentially has the highest performance cost: it requires multiple SELECTs like the horizontal mapping, but in addition, these SELECTs use joins.</p> <h2>Filtered Mapping</h2> <h3>description</h3>
<p>Entire hierarchies are mapped onto a single table. Two rows may describe objects of different types, maybe completely unrelated. The set of columns is the uperset of all the columns needed by all the attributes of any of the classes involved in the mapping.</p>
<p>A special 'type' column contains an value that uniquely identifies the concrete class of the object described by the row.</p>
<p>All the columns related to attributes that don't occur in all the classes must be declared as NULLABLE. Indeed, the table may contain mostly NULL values.</p>
<p>In our example, the database may look either like this:</p>

<pre>         +---------+
         | Persons |
         +-----+---+--+----------------+------+------+
         | id  | type |  name          | age  | form |
         =============================================
         | 17  |  1   | Bill Gates     |  46  | NULL |
         +-----+------+----------------+------+------+
         | 23  |  1   | Georges Bush   |  50  | NULL |
         +-----+------+----------------+------+------+
         | 36  |  2   | Microsoft      | NULL |  Inc |
         +-----+------+----------------+------+------+
         +---------+
         | Persons |
         +-----+---+--+----------------+------+------+
         | id  | type |  name          | age  | form |
         =============================================
         | 17  |  1   | Bill Gates     |  46  | NULL |
         +-----+------+----------------+------+------+
         | 23  |  1   | Georges Bush   |  50  | NULL |
         +-----+------+----------------+------+------+
         | 36  |  2   | Microsoft      | NULL |  Inc |
         +-----+------+----------------+------+------+
         | 36  |  2   | Microsoft      | NULL |  Inc |
         +-----+------+----------------+------+------+
         +----------+
         | Vehicles |
         +-----+----+-+-------+----------------+--------+--------+
         | id  | type | owner |  make          | plate  | ident  |
         =========================================================
         | 12  |  3   |  17   | Saab           | BILL-1 | NULL   |
         +-----+------+-------+----------------+--------+--------+
         | 29  |  4   |  23   | Boeing         | NULL   | AF-001 |
         +-----+------+-------+----------------+--------+--------+
         | 50  |  3   |  36   | Miata          | MS-001 | NULL   |
         +-----+------+-------+----------------+--------+--------+
         | 51  |  3   |  36   | Miata          | MS-002 | NULL   |
         +-----+------+-------+----------------+--------+--------+
</pre>
<p>Retrieving all the Persons requires only one SELECT:</p>

<pre>   SELECT id, name, age, form FROM Persons
</pre>
<p>When retrieving NaturalPersons we must take care to filter out the rows that belog to LegalPersons:</p>

<pre>   SELECT id, name, age FROM Persons WHERE type = 1
</pre>
<p>We may even decide to place unrelated hierarchies on the same table:</p>

<pre>   +---------+
   | Objects |
   +-----+---+--+---------------+------+------+--------+--------+--------+
   | id  | type |  name         | age  | form | make   | plate  | ident  |
   =======================================================================
   | 17  |  1   | Bill Gates    |  46  | NULL | NULL   | NULL   | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 23  |  1   | Georges Bush  |  50  | NULL | NULL   | NULL   | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 36  |  2   | Microsoft     | NULL | Inc  | NULL   | NULL   | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 12  |  3   | NULL          | NULL | NULL | Saab   | BILL-1 | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 29  |  4   | NULL          | NULL | NULL | Boeing | NULL   | AF-001 |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 50  |  3   | NULL          | NULL | NULL | Miata  | MS-001 | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
   | 51  |  3   | NULL          | NULL | NULL | Miata  | MS-002 | NULL   |
   +-----+------+---------------+------+------+--------+--------+--------+
</pre> <h3>advantages</h3>
<p>Polymorphic retrieval costs exactly one SELECT, regardless of the number of conforming types. Thus this mapping potentially is the most efficient.</p> <h3>disadvantages</h3>
<p>This mapping is very questionable according to relational orthodoxy. Even if one decides to forgo these rules, using such a mapping takes away many of the interesting features offered by modern RDBM systems. Because nearly all the columns must allow NULL values, we cannot take advantage of features like referential integrity constraints, domain constraints, indexes, etc.</p>
<p>Also, as the table becomes cluttered with NULL values, the relative number of significant columns in any given row tends towards zero: we may end up retrieving rows consisting of a little information swimming in a sea of NULLs.</p>
<p>In effect, this mapping may end up hindering performance instead of improving it in presence of deep hierarchies with many attributes.</p> <h2>MAPPINGS SUPPORTED BY TANGRAM</h2>
<p>Tangram supports both vertical mapping and filtered mapping, and any hybrid of the two.</p>
<p>The 'table' attribute in the class description in the Schema can be used to put the state of several classes on the same table. The table name defaults to the class name, resulting in a vertical mapping.</p>
<p>For example, the following schema:</p>

<pre>   Tangram::Relational-&gt;schema( {
        classes =&gt;
          [ Person =&gt;
            {
             table =&gt; 'Persons',
             fields =&gt; { string =&gt; [ qw( name ) ] }
            },
            
            NaturalPerson =&gt;
            {
             table =&gt; 'Persons',
             fields =&gt; { int =&gt; [ qw( age ) ] }
            },
            
            LegalPerson =&gt;
            {
             table =&gt; 'Persons',
             fields =&gt; { string =&gt; [ qw( form ) ] }
            }
          ] } );
</pre>
<p>...specifies a pure filtered mapping for the Person hierarchy:</p>

<pre>   CREATE TABLE Persons
   (
     id INTEGER NOT NULL,
     PRIMARY KEY( id ),
     type INTEGER NOT NULL,
     form VARCHAR(255) NULL,
     age INT NULL,
     name VARCHAR(255) NULL
   );
</pre>
<p>The following schema:</p>

<pre>   Tangram::Relational-&gt;schema( {
        classes =&gt;
          [ Person =&gt;
            {
             table =&gt; 'Person',
             fields =&gt; { string =&gt; [ qw( name ) ] }
            },
            
            NaturalPerson =&gt;
            {
             table =&gt; 'NaturalPerson',
             fields =&gt; { int =&gt; [ qw( age ) ] }
            },
            
            LegalPerson =&gt;
            {
             table =&gt; 'Person',
             fields =&gt; { string =&gt; [ qw( form ) ] }
            }
          ] } );
</pre>
<p>...gives NaturalPerson its own table, but LegalPerson shares the Person table:</p>

<pre>   CREATE TABLE Person
   (
     id INTEGER NOT NULL,
     PRIMARY KEY( id ),
     type INTEGER NOT NULL,
     form VARCHAR(255) NULL,
     name VARCHAR(255) NULL
   );
   CREATE TABLE NaturalPerson
   (
     id INTEGER NOT NULL,
     PRIMARY KEY( id ),
     type INTEGER NOT NULL,
     age INT NULL
   );
</pre>
