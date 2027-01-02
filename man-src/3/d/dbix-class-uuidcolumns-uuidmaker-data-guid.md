---
title: "DBIx::Class::UUIDColumns::UUIDMaker::Data::GUID(3)"
name: "dbix-class-uuidcolumns-uuidmaker-data-guid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-uuidcolumns-uuidmaker-data-guid/"
description: "DBIx::Class::UUIDColumns::UUIDMaker::Data::GUID – Create uuids using Data::GUID"
---

<p>DBIx::Class::UUIDColumns::UUIDMaker::Data::GUID – Create uuids using Data::GUID</p> <h2>SYNOPSIS</h2>
<pre><code>  package Artist;
  __PACKAGE__-&gt;load_components(qw/UUIDColumns Core DB/);
  __PACKAGE__-&gt;uuid_columns( 'artist_id' );
  __PACKAGE__-&gt;uuid_class('::Data::GUID');</code></pre><h2>DESCRIPTION</h2>
<p>This DBIx::Class::UUIDColumns::UUIDMaker subclass uses Data::GUID to generate uuid strings in the following format:</p>

<pre>  098f2470-bae0-11cd-b579-08002b30bfeb
</pre> <h2>METHODS</h2> <h3>as_string</h3>
<p>Returns the new uuid as a string.</p> <h2>SEE ALSO</h2>
<p>Data::GUID</p> <h2>AUTHOR</h2>
<p>Chris Laco &lt;claco@chrislaco.com&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
