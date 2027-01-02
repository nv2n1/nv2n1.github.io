---
title: "Tangram(3)"
name: "tangram"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram/"
description: "Tangram – Store pure objects in standard relational databases"
---

<p>Tangram – Store pure objects in standard relational databases</p> <h2>SYNOPSIS</h2>
<pre><code>See Tangram::Tour</code></pre><h2>DESCRIPTION</h2>
<p>Tangram is an <i>object-relational mapper</i>. It is <i>orthogonal</i>, meaning that it does not require anything of the objects stored in it (other than the common convention that base objects be based upon HASHes; individual columns can be anything).</p>
<p>It consists of a <i>schema language</i> that can describe or be built around an object structure, or so as to closely match an existing SQL schema (with some limitations). This schema language is rich enough to express such common RDBMS features as links, foreign keys, and link tables.</p>
<p>It also consists of a <i>relational database storage</i> engine, which based on the schema structure, will make Perl structures persist in a relational (SQL compliant) database. References to other objects (or collections, as represented with foreign keys and link tables) may be loaded using <i>on demand references</i> that `lazily' load data when it is needed.</p>
<p>As of Tangram 2.08, the schema need not describe every single object property, so that you can map only the columns you intend to query. The rest of the object is then stored in a column via a serialiser, like Data::Dumper, YAML or Storable. These structures themselves may contain arbitrary references to other objects in storage.</p>
<p>Tangram has soundly engineered transaction support, without sacrificing excellent data caching abilities. The general optimisation strategy of the code makes it most suited for OLTP (aka application servers) and other situations where it is better to select and update whole rows than to worry about which columns to retrieve/update or not retrieve/update.</p>
<p>Once your object are persistent, you can build query expressions to find them in terms of the schema language that you used to put them in. Therefore, the schema data structure does not describe a data structure, it describes a <i>data access pattern</i>.</p>
<p>If you are not picky about which accessor module to use, preferring to specify the schema once only, then you can use the separately distributed Class::Tangram::Generator to make a set of classes from a Tangram schema structure.</p>
<p>If you are looking for a tool that implements <i>SQL abstraction</i> only, you have probably missed the point (of this module, anyway), and a well-supported module like Class::DBI, or an interactive SQL modeller like Alzabo will likely suit your needs better.</p>
<p>Tangram is beginning to include preliminary support for aggregation functions, and currently supports grouping, summing and counting. Joins must currently be in terms of integer primary key columns, to extend past this would require extra mapping types to be developed. Basic support for alternative join types is present, but in its infancy.</p>
<p>Tangram currently contains no support for database-side updates (ie, &quot;UPDATE foo SET bar = 'baz' where frop = 'blarg'&quot;), but support is planned.</p>
<p>There is no support for creating views based on existing classes to make new derived classes; you have to use your database SQL and create corresponding Tangram classes manually to do that.</p>
<p>Tangram has a web site at &lt;http://tangram.utsl.gen.nz/&gt;, currently sponsored by MarketView (New Zealand) Ltd.</p>  <h2>CONTENTS</h2>
<dl> 
<dt>Tangram::Tour</dt> 
<dd>The original &quot;Guided Tour&quot; of the features of Tangram, by Jean-Louis Leroy.</dd> 
<dt>Tangram::Intro</dt> 
<dd>The humble beginnings of a new guided tour, based on the next-generation features found in Tangram 2.08.</dd> 
<dt>Tangram::Springfield</dt> 
<dd>The classes and schema used in the Guided Tour(s).</dd> 
<dt>Tangram::Storage</dt> 
<dd>The main database handle class. Includes details on query syntax.</dd> 
<dt>Tangram::Cursor</dt> 
<dd>Return an iterator that retrieves persistent objects in a result set one by one.</dd> 
<dt>Tangram::Schema</dt> 
<dd>The Tangram schema structure - representing your data model so that Tangram can map it.</dd> 
<dt>Tangram::Relational::Mappings</dt> 
<dd>An informative text on exactly how Object Relational Mapping is accomplished by the Tangram::Relational back-end, what the different styles of mapping are, and how each is selected.</dd> 
<dt>Tangram::Type</dt> 
<dd>What Tangram types are available. This page is an index of other manual pages that express the data and relationship types available in Tangram.</dd> 
<dt>Tangram::Type::Extending</dt> 
<dd>How to write your own custom types for Tangram.</dd> 
<dt>Tangram::Dialect</dt> 
<dd>Database-specific extensions to Tangram, such as Tangram::mysql and Tangram::Sybase. These extensions only add functionality, and are not required for core operation of Tangram.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Tangram has been known to run in the following environments, however, Tangram uses standard SQL and should be usable with any SQL-83 compliant database. Most of the requirements are simply avoiding the worst bugs.</p>
<p>Note that some functions (e.g. transactions and subselects) may not be available in some environments. This is reported during the test suite.</p>
<ul> <li>Perl 5.005_03+, 5.6.1+, 5.8.1+ (5.8.0 had a nasty bug and doesn't work with Tangram)</li> <li>Set::Object 1.04 (though the latest version is highly recommended)</li> <li>DBI 1.14</li> <li>DBD::mysql 2.0402</li> <li>DBD::Oracle 1.06</li> <li>DBD::Sybase 0.21</li> <li>DBD::SQLite 1.07</li> <li>DBD::Pg 0.93</li>
</ul> <h2>LICENSE &amp; WARRANTY</h2>
<p>You may use Tangram, free of charge, under the terms of the GPL. This notice applies to the entire distribution and all of its parts.</p>
<p>You can obtain a commercial license for old (2.04 and earlier) versions of Tangram from Sound Object Logic, see http://www.soundobjectlogic.com/tangram/licenses.html.</p>
<p>TANGRAM COMES WITHOUT ANY WARRANTY OF ANY KIND. IT DOES NOT EVEN COME WITH ANY KIND OF VAGUE IMPLICATION THAT IT DOES ANYTHING MORE THAN GIVE YOUR COMPUTER HINTS ABOUT HOW TO TRY STIRRING ITS ELECTRONS. THE AUTHORS ARE NOT RESPONSIBLE FOR THE RESULTANT ELECTRON CONFIGURATION IN ANY WAY INCLUDING TRANSMUTATIONS OF ELECTRONS INTO OTHER FIELDS SUCH AS MAGNETIC MEDIA OR PUNCH CARDS.</p> <h2>SUPPORT</h2>
<p>Please send bug reports directly to the Tangram 2 maintainer's mailing list &lt;t2-users@lists.utsl.gen.nz&gt;, and please CC: &lt;bug-Tangram@rt.cpan.org&gt; so your fault can be tracked accurately.</p>
<p>Whenever possible, include a short yet complete script demonstrating the problem. (read: if you want it fixed quicker, demonstrate it)</p>
<p>Questions of general interest should should be posted to the mailing list, but not sent to rt.cpan.org.</p> <h2>AUTHORS</h2>
<p>All the code and documentation for versions 2.04 and earlier, as well as some changes in the 2.05 release, were written by Jean-Louis Leroy (jll@soundobjectlogic.com) and Sound Object Logic.</p>
<p>Sam Vilain &lt;sam@vilain.net&gt; is the author of the derived work that is Tangram 2.05 and later.</p>
<p>Andres Kievsky &lt;ank@cpan.org&gt; has contributed to the Tangram code starting with Tangram 2.08.</p>
