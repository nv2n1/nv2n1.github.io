---
title: "Tangram::Relational(3)"
name: "tangram-relational"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-relational/"
description: "Tangram::Relational – Orthogonal Object Persistence in Relational Databases"
---

<p>Tangram::Relational – Orthogonal Object Persistence in Relational Databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   $schema = Tangram::Relational-&gt;schema( $hashref );
   Tangram::Relational-&gt;deploy($schema, $dbh);
   $storage = Tangram::Relational-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Relational-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the vanilla object-relational persistence backend. Vendor-specific backends should be used when they exist. Currently Mysql, Sybase and Oracle have such backends; see Tangram::mysql, Tangram::Sybase and Tangram::Oracle.</p>
<p>More backends could be added in the future; they might implement persistence in XML documents, pure object databases, using C database libraries to bypass the need for an RDBMS, etc.</p> <h2>CLASS METHODS</h2> <h3>schema</h3>
<pre>   $schema = Tangram::Relational-&gt;schema( $hashref );
</pre>
<p>Returns a new Schema object. See Tangram::Schema.</p> <h3>deploy</h3>
<pre>   Tangram::Relational-&gt;deploy($schema);
   Tangram::Relational-&gt;deploy($schema, HANDLE);
   Tangram::Relational-&gt;deploy($schema, @dbi_args);
</pre>
<p>Writes SQL statements for preparing a database for use with the given $schema.</p>
<p>Called with a single argument, writes SQL statements to STDOUT.</p>
<p>Called with two arguments, writes SQL statements to HANDLE. HANDLE may be a DBI connection handle or a file handle.</p>
<p>Called with more than two arguments, passes all but the first to <b>DBI::connect()</b> and writes statements to the resulting DBI handle, which is automatically closed.</p>
<p>The SQL code is only guaranteed to work on newly created databases.</p> <h3>connect</h3>
<pre>   $storage = Tangram::Relational-&gt;connect( $schema,
      $data_source, $user, $password, \%options )
</pre>
<p>Connects to a storage and return a handle object. Dies in case of failure.</p>
<p>$schema is a Schema object describing the system of classes stored in the database.</p>
<p>$data_source, $user and $password are passed directly to <b>DBI::connect()</b>.</p>
<p>\%options is a reference to a hash containing connection options. See Tangram::Storage for a description of available options.</p> <h3>retreat</h3>
<pre>   Tangram::Relational-&gt;retreat($schema);
   Tangram::Relational-&gt;retreat($schema, HANDLE);
   Tangram::Relational-&gt;retreat($schema, @dbi_args);
</pre>
<p>Remove the tables created by <b>deploy()</b>. Only guaranteed to work against a database that was deployed using exactly the same schema.</p>
<p>For an explanation of the possible argument lists, see deploy.</p> <h2>WRITING A VENDOR DRIVER</h2>
<p>Like Charles Moore (inventor of Forth) used to say, &quot;standards are great, everybody should have one!&quot;.</p>
<p>Tangram can take advantage of extensions available in some SQL dialects.</p>
<p>To create a vendor-specific driver, call it &quot;Tangram::Foo&quot; (where &quot;Foo&quot; is the name of the DBI driver, as would be selected with the DBI connection string &quot;dbi:Foo:&quot;), and derive &quot;Tangram::Relational&quot;.</p>
<p>For now, the existing back-ends should be used as examples of how to extend Tangram to support different databases or utilise some of their more exotic features.</p>
