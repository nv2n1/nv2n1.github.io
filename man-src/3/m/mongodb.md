---
title: "MongoDB(3)"
name: "mongodb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb/"
description: "MongoDB – Official MongoDB Driver for Perl (EOL)"
---

<p>MongoDB – Official MongoDB Driver for Perl (EOL)</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>END OF LIFE NOTICE</h2>
<p>Version v2.2.0 was the final feature release of the MongoDB Perl driver and version v2.2.2 is the final patch release.</p>
<p><b>As of August 13, 2020, the MongoDB Perl driver and related libraries have</b> <b>reached end of life and are no longer supported by MongoDB.</b> See the August 2019 deprecation notice &lt;https://www.mongodb.com/blog/post/the-mongodb-perl-driver-is-being-deprecated&gt; for rationale.</p>
<p>If members of the community wish to continue development, they are welcome to fork the code under the terms of the Apache 2 license and release it under a new namespace. Specifications and test files for MongoDB drivers and libraries are published in an open repository: mongodb/specifications &lt;https://github.com/mongodb/specifications/tree/master/source&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use MongoDB;
    my $client     = MongoDB-&gt;connect('mongodb://localhost');
    my $collection = $client-&gt;ns('foo.bar'); # database foo, collection bar
    my $result     = $collection-&gt;insert_one({ some =&gt; 'data' });
    my $data       = $collection-&gt;find_one({ _id =&gt; $result-&gt;inserted_id });</code></pre><h2>DESCRIPTION</h2>
<p>This is the official Perl driver for MongoDB &lt;http://www.mongodb.com&gt;. MongoDB is an open-source document database that provides high performance, high availability, and easy scalability.</p>
<p>A MongoDB server (or multi-server deployment) hosts a number of databases. A database holds a set of collections. A collection holds a set of documents. A document is a set of key-value pairs. Documents have dynamic schema. Using dynamic schema means that documents in the same collection do not need to have the same set of fields or structure, and common fields in a collection's documents may hold different types of data.</p>
<p>Here are some resources for learning more about MongoDB:</p>
<ul> <li>MongoDB Manual &lt;http://docs.mongodb.org/manual/contents/&gt;</li> <li>MongoDB CRUD Introduction &lt;http://docs.mongodb.org/manual/core/crud-introduction/&gt;</li> <li>MongoDB Data Modeling Introductions &lt;http://docs.mongodb.org/manual/core/data-modeling-introduction/&gt;</li>
</ul>
<p>To get started with the Perl driver, see these pages:</p>
<ul> <li>MongoDB Perl Driver Tutorial</li> <li>MongoDB Perl Driver Examples</li>
</ul>
<p>Extensive documentation and support resources are available via the MongoDB community website &lt;http://www.mongodb.org/&gt;.</p> <h2>USAGE</h2>
<p>The MongoDB driver is organized into a set of classes representing different levels of abstraction and functionality.</p>
<p>As a user, you first create and configure a MongoDB::MongoClient object to connect to a MongoDB deployment. From that client object, you can get a MongoDB::Database object for interacting with a specific database.</p>
<p>From a database object, you can get a MongoDB::Collection object for CRUD operations on that specific collection, or a MongoDB::GridFSBucket object for working with an abstract file system hosted on the database. Each of those classes may return other objects for specific features or functions.</p>
<p>See the documentation of those classes for more details or the MongoDB Perl Driver Tutorial for an example.</p>
<p>MongoDB::ClientSession objects are generated from a MongoDB::MongoClient and allow for advanced consistency options, like causal-consistency and transactions.</p> <h3>Error handling</h3>
<p>Unless otherwise documented, errors result in fatal exceptions. See MongoDB::Error for a list of exception classes and error code constants.</p> <h2>METHODS</h2> <h3>connect</h3>
<pre>    $client = MongoDB-&gt;connect(); # localhost, port 27107
    $client = MongoDB-&gt;connect($host_uri);
    $client = MongoDB-&gt;connect($host_uri, $options);
</pre>
<p>This function returns a MongoDB::MongoClient object. The first parameter is used as the &quot;host&quot; argument and must be a host name or connection string URI. The second argument is optional. If provided, it must be a hash reference of constructor arguments for MongoDB::MongoClient::new.</p>
<p>If an error occurs, a MongoDB::Error object will be thrown.</p>
<p><b>NOTE</b>: To connect to a replica set, a replica set name must be provided. For example, if the set name is &quot;setA&quot;:</p>

<pre>    $client = MongoDB-&gt;connect(&quot;mongodb://example.com/?replicaSet=setA&quot;);
</pre> <h2>SUPPORTED MONGODB VERSIONS</h2>
<p>The driver has been tested against MongoDB versions 2.6 through 4.2. All features of these versions are supported, except for field-level encryption. The driver may work with future versions of MongoDB, but will not include support for new MongoDB features and should be <b>thoroughly</b> <b>tested</b> within applications before deployment.</p> <h2>SEMANTIC VERSIONING SCHEME</h2>
<p>Starting with MongoDB &quot;v1.0.0&quot;, the driver reverts to the more familiar three-part version-tuple numbering scheme used by both Perl and MongoDB: &quot;vX.Y.Z&quot;</p>
<ul> <li>&quot;X&quot; will be incremented for incompatible API changes.</li> <li>Even-value increments of &quot;Y&quot; indicate stable releases with new functionality. &quot;Z&quot; will be incremented for bug fixes.</li> <li>Odd-value increments of &quot;Y&quot; indicate unstable (&quot;development&quot;) releases that should not be used in production. &quot;Z&quot; increments have no semantic meaning; they indicate only successive development releases.</li>
</ul>
<p>See the Changes file included with releases for an indication of the nature of changes involved.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>If the &quot;PERL_MONGO_WITH_ASSERTS&quot; environment variable is true before the MongoDB module is loaded, then its various classes will be generated with internal type assertions enabled. This has a severe performance cost and is not recommended for production use. It may be useful in diagnosing bugs.</p>
<p>If the &quot;PERL_MONGO_NO_DEP_WARNINGS&quot; environment variable is true, then deprecated methods will not issue warnings when used. (Normally, a deprecation warning is issued once per call-site for deprecated methods.)</p> <h2>THREADS</h2>
<p>Per threads documentation, use of Perl threads is discouraged by the maintainers of Perl and the MongoDB Perl driver does not test or provide support for use with threads.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Page &lt;andrew@infosiftr.com&gt;</li> <li>Andrey Khozov &lt;avkhozov@gmail.com&gt;</li> <li>Ashley Willis &lt;ashleyw@cpan.org&gt;</li> <li>Ask Bjørn Hansen &lt;ask@develooper.com&gt;</li> <li>Bernard Gorman &lt;bernard.gorman@mongodb.com&gt;</li> <li>Brendan W. McAdams &lt;brendan@mongodb.com&gt;</li> <li>Brian Moss &lt;kallimachos@gmail.com&gt;</li> <li>Casey Rojas &lt;casey.j.rojas@gmail.com&gt;</li> <li>Christian Hansen &lt;chansen@cpan.org&gt;</li> <li>Christian Sturm &lt;kind@gmx.at&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Colin Cyr &lt;ccyr@sailingyyc.com&gt;</li> <li>Danny Raetzsch &lt;danny@paperskymedia.com&gt;</li> <li>David Morrison &lt;dmorrison@venda.com&gt;</li> <li>David Nadle &lt;david@nadle.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>David Storch &lt;david.storch@mongodb.com&gt;</li> <li>diegok &lt;diego@freekeylabs.com&gt;</li> <li>D. Ilmari Mannsåker &lt;ilmari.mannsaker@net-a-porter.com&gt;</li> <li>Eric Daniels &lt;eric.daniels@mongodb.com&gt;</li> <li>Finn Kempers (Shadowcat Systems Ltd) &lt;toyou1995@gmail.com&gt;</li> <li>Gerard Goossen &lt;gerard@ggoossen.net&gt;</li> <li>Glenn Fowler &lt;cebjyre@cpan.org&gt;</li> <li>Graham Barr &lt;gbarr@pobox.com&gt;</li> <li>Hao Wu &lt;echowuhao@gmail.com&gt;</li> <li>Harish Upadhyayula &lt;hupadhyayula@dealersocket.com&gt;</li> <li>Jason Carey &lt;jason.carey@mongodb.com&gt;</li> <li>Jason Toffaletti &lt;jason@topsy.com&gt;</li> <li>Johann Rolschewski &lt;rolschewski@gmail.com&gt;</li> <li>John A. Kunze &lt;jak@ucop.edu&gt;</li> <li>Joseph Harnish &lt;bigjoe1008@gmail.com&gt;</li> <li>Josh Matthews &lt;joshua.matthews@mongodb.com&gt;</li> <li>Joshua Juran &lt;jjuran@metamage.com&gt;</li> <li>J. Stewart &lt;jstewart@langley.theshire&gt;</li> <li>Kamil Slowikowski &lt;kslowikowski@gmail.com&gt;</li> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Matthew Shopsin &lt;matt.shopsin@mongodb.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Michael Langner &lt;langner@fch.de&gt;</li> <li>Michael Rotmanov &lt;rotmanov@sipgate.de&gt;</li> <li>Mike Dirolf &lt;mike@mongodb.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Nickola Trupcheff &lt;n.trupcheff@gmail.com&gt;</li> <li>Nigel Gregoire &lt;nigelg@airg.com&gt;</li> <li>Niko Tyni &lt;ntyni@debian.org&gt;</li> <li>Nuno Carvalho &lt;mestre.smash@gmail.com&gt;</li> <li>Orlando Vazquez &lt;ovazquez@gmail.com&gt;</li> <li>Othello Maurer &lt;omaurer@venda.com&gt;</li> <li>Pan Fan &lt;nightsailer@gmail.com&gt;</li> <li>Pavel Denisov &lt;pavel.a.denisov@gmail.com&gt;</li> <li>Rahul Dhodapkar &lt;rahul@mongodb.com&gt;</li> <li>Robert Sedlacek (Shadowcat Systems Ltd) &lt;phaylon@cpan.org&gt;</li> <li>Robin Lee &lt;cheeselee@fedoraproject.org&gt;</li> <li>Roman Yerin &lt;kid@cpan.org&gt;</li> <li>Ronald J Kimball &lt;rkimball@pangeamedia.com&gt;</li> <li>Ryan Chipman &lt;ryan@ryanchipman.com&gt;</li> <li>Slaven Rezic &lt;slaven.rezic@idealo.de&gt;</li> <li>Slaven Rezic &lt;srezic@cpan.org&gt;</li> <li>Stephen Oberholtzer &lt;stevie@qrpff.net&gt;</li> <li>Steve Sanbeg &lt;stevesanbeg@buzzfeed.com&gt;</li> <li>Stuart Watt &lt;stuart@morungos.com&gt;</li> <li>Thomas Bloor (Shadowcat Systems Ltd) &lt;tbsliver@cpan.org&gt;</li> <li>Tobias Leich &lt;email@froggs.de&gt;</li> <li>Uwe Voelker &lt;uwe.voelker@xing.com&gt;</li> <li>Wallace Reis &lt;wallace@reis.me&gt;</li> <li>Wan Bachtiar &lt;sindbach@gmail.com&gt;</li> <li>Whitney Jackson &lt;whjackson@gmail.com&gt;</li> <li>Xavier Guimard &lt;x.guimard@free.fr&gt;</li> <li>Xtreak &lt;tirkarthi@users.noreply.github.com&gt;</li> <li>Zhihong Zhang &lt;zzh_621@yahoo.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
