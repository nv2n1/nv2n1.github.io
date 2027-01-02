---
title: "perlrdf(1)"
name: "perlrdf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlrdf/"
description: "perlrdf – perlrdf command line utils"
---

<p>perlrdf – perlrdf command line utils</p> <h2>SYNOPSIS</h2>
<pre><code>   $ perlrdf make_store --sqlite=mystore.dat
   Initialized RDF::Trine::Store::DBI::SQLite
   $ perlrdf validate input.rdf
   1..1
   ok 1 - file:///tmp/example/input.rdf is valid RDFXML, 9 triples
   $ perlrdf store_load --autograph --sqlite=mystore.dat input.rdf
   Loading file:///tmp/example/input.rdf
   $ perlrdf store_dump --sqlite=mystore.dat output.nq
   Writing file:///tmp/example/output.nq
   $ perlrdf translate output.nq output.rdf
   $ perlrdf isomorphic input.rdf output.rdf
   graphs are isomorphic</code></pre><h2>DESCRIPTION</h2>
<p>perlrdf is a single front-end to various RDF functionality available for Perl. The core distribution includes commands for create and manipulate quad stores (i.e. databases for RDF data); and commands to parse, serialise, convert and validate RDF data in various formats.</p>
<p>However, perlrdf is pluggable and it is anticipated that plugins on CPAN will cover other tasks such as RDF querying, signing, encryption, and reasoning.</p> <h2>COMMANDS</h2>
<p>This section describes the commands included with the core App::perlrdf distribution. Others are available as plugins. Run &quot;perlrdf commands&quot; to see a list of locally installed commands.</p> <h3>Meta Commands</h3>
<p><i>&quot;perlrdf about&quot;</i><i></i></p>
<p>Shows the version numbers of all installed perlrdf commands, plus the CPAN ID of each command's author.</p>
<p><i>&quot;perlrdf aliases&quot;</i><i></i></p>
<p>Many commands have aliases or shortcuts. For example, the following two are equivalent:</p>

<pre>   $ perlrdf translate input.ttl output.rdf
   $ perlrdf tr input.ttl output.rdf
</pre>
<p>&quot;perlrdf aliases&quot; shows a list of available aliases.</p>
<p><i>&quot;perlrdf commands&quot;</i><i></i></p>
<p>Shows a list of installed perlrdf commands, along with a brief extract.</p>
<p><i>&quot;perlrdf filespec&quot;</i><i></i></p>
<p>Shows help on &quot;File Specifications&quot;. FileSpecs are an App::perlrdf-specific microsyntax for specifying a filename or URI along with a tiny bit of associated key-value metadata. The following are three examples of FileSpecs:</p>

<pre>   {format:RDFXML}C:\Data\contacts.xml
   http://www.example.com/mydata.ttl
   {format:Turtle,base:&quot;http://example.net/&quot;}stdin:
</pre>
<p>Running the &quot;perlrdf filespec&quot; command on its own shows some help on using FileSpecs. If you run it with additional arguments, these are parsed as FileSpecs with debugging information shown.</p>

<pre>   $ perlrdf filespec /tmp/foo.rdf
   {
      &quot;base&quot; : &quot;file:///tmp/foo.rdf&quot;,
      &quot;format&quot; : &quot;RDF::Trine::Parser::RDFXML&quot;,
      &quot;uri&quot; : &quot;file:///tmp/foo.rdf&quot;
   }
</pre>
<p><i>&quot;perlrdf help&quot;</i><i></i></p>
<p>Running the &quot;perlrdf help&quot; command on its own shows a list of commands with their abstracts. Detailed help for a particular command can be shown by providing that as an argument. For example, for help on the &quot;perlrdf translate&quot; command, run:</p>

<pre>   $ perlrdf help translate
</pre> <h3>Parsing and Serialization</h3>
<p>In general, parsing and serialization commands take one or more FileSpecs as arguments. These can be provided as options, as in:</p>

<pre>   $ perlrdf translate --input-spec=&quot;in.nt&quot; --output-spec=&quot;out.rdf&quot;
</pre>
<p>Alternatively the first &quot;positional argument&quot; will usually be treated as an input FileSpec, and the second as an output FileSpec:</p>

<pre>   $ perlrdf translate in.nt out.rdf
</pre>
<p>Using options rather than positional parameters can often be clearer, and is the recommended way of passing parameters, especially when you need to pass multiple input files or multiple output files as parameters.</p>
<p>When no inputs are provided as named or positional arguments, STDIN is normally used. When no outputs are provided, output normally goes to STDOUT.</p>
<p><i>&quot;perlrdf canonicalize&quot;</i><i></i></p>
<p>Given a single FileSpec as input, serializes as canonical N-Triples, which is a useful format for SHA1/MD5 digests, graph signing, etc, because it means that incidental features of serialization (blank node identifiers, whitespace, order of statements) don't affect the output. If no input FileSpec is provided, then defaults to STDIN.</p>
<p>A filename or URL (but not a full FileSpec) may be provided for output. Otherwise defaults to STDOUT.</p>
<p><i>&quot;perlrdf translate&quot;</i><i></i></p>
<p>Parses one or more input FileSpecs into a single RDF graph and serializes them to one or more output FileSpecs. Thus this command can be used as a translator between different RDF serializations, and also as a graph concatenator.</p>

<pre>   $ perlrdf translate \
      --skolem \
      -i &quot;{format:RDFXML}/tmp/contacts.xml&quot; \
      -i &quot;http://www.example.com/employees.ttl&quot; \
      -o &quot;merged-contacts.nt&quot; \
      -o &quot;merged-contacts.rdf&quot;
</pre>
<p>The 'skolem' option allows you to generate URIs for any blank nodes in the graph. (Not especially fantastic URIs, but URIs all the same.)</p>
<p><i>&quot;perlrdf validate&quot;</i><i></i></p>
<p>Parses one or more input FileSpecs (doing nothing with the results), and makes sure that each file parses without croaking. Writes output to STDOUT in TAP format.</p>

<pre>   $ perlrdf validate &quot;foo.ttl&quot; &quot;ftp://acme.example.com/pub/bar.rdf&quot;
</pre>
<p>It's often a good idea to validate RDF before attempting to load it into a store.</p> <h3>Quad Store Management</h3>
<p>RDF::Trine stores can be connected to using DSN-like configuration strings such as:</p>

<pre>   DBI;mymodel;DBI:mysql:database=rdf;user;password
</pre>
<p>These configuration strings are passed to the App::perlrdf tool using the 'store' option:</p>

<pre>   $ perlrdf make_store \
      --store=&quot;DBI;mymodel;DBI:mysql:database=rdf;user;password&quot;
</pre>
<p>For the common case of DBI-backed stores, App::perlrdf offers the ability to avoid configuration strings and just specify database type, name, etc:</p>

<pre>   $ perlrdf make_store \
      --database=mysql \
      --dbname=rdf \
      --username=user \
      --password=password \
      --model=contacts_db
</pre>
<p>SQLite-backed stores are particularly easy to work with:</p>

<pre>   $ perlrdf make_store --sqlite=/tmp/mydatabase.sqlite
</pre>
<p>If no store is specified on the command line, the &quot;PERLRDF_STORE&quot; environment variable is consulted.</p>

<pre>        $ setenv PERLRDF_STORE &quot;DBI;xyz;DBI:mysql:database=rdf;un;pw&quot;
   $ perlrdf make_store
</pre>
<p><i>&quot;perlrdf make_store&quot;</i><i></i></p>
<p>Initializes the store, creating empty data structures, etc.</p>
<p>If the store already exists this <i>should</i> be non-destructive.</p>
<p><i>&quot;perlrdf store_describe&quot;</i><i></i></p>
<p>Describes a resource in the database.</p>

<pre>   $ perlrdf store_describe --sqlite=/tmp/mydatabase.sqlite \
      --output-format=RDFXML \
      &quot;http://www.example.com/id/alice&quot;
</pre>
<p><i>&quot;perlrdf store_dump&quot;</i><i></i></p>
<p>Dumps the contents of a store to a FileSpec, or to STDOUT. As with the &quot;translate&quot; command, this may take multiple output filenames.</p>
<p>With the 'graph' option, you can limit the dump to specific graphs.</p>
<p><i>&quot;perlrdf store_load&quot;</i><i></i></p>
<p>Loads one or more FileSpecs into the store. By default, data is loaded as triples (in no graph). You can specify a graph URI for the data using the 'graph' option; or use the 'autograph' option to indicate that you wish to use the FileSpec URIs as graph URIs.</p>
<p><i>&quot;perlrdf store_truncate&quot;</i><i></i></p>
<p>Deletes all data from a store.</p>
<p>With the 'graph' option, you can delete specific graphs.</p> <h3>Other</h3>
<p><i>&quot;perlrdf isomorphic&quot;</i><i></i></p>
<p>Given two input FileSpecs, checks whether they are isomorphic (i.e. the same graph after mapping blank node identifiers). If they are non-isomorphic, it will also inform you about them differing in &quot;interesting&quot; ways - i.e. one graph being an exact subgraph of the other.</p>
<p><i>&quot;perlrdf prefix&quot;</i><i></i></p>
<p>Looks up one or more prefixes using RDF::NS.</p>

<pre>   $ perlrdf prefix rdf,rdfs,owl,xsd
   owl     http://www.w3.org/2002/07/owl#
   rdf     http://www.w3.org/1999/02/22-rdf-syntax-ns#
   rdfs    http://www.w3.org/2000/01/rdf-schema#
   xsd     http://www.w3.org/2001/XMLSchema#
   $ perlrdf prefix --format=turtle foaf,dc
   @prefix dc: &lt;http://purl.org/dc/elements/1.1/&gt; .
   @prefix foaf: &lt;http://xmlns.com/foaf/0.1/&gt; .
</pre> <h2>SEE ALSO</h2>
<p>RDF::Trine, RDF::TriN3, RDF::Query, RDF::Query::Client, RDF::NS.</p>
<p>Find App::perlrdf plugins on MetaCPAN: &lt;https://metacpan.org/search?q=App::perlrdf::Command&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
