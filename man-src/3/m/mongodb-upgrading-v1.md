---
title: "MongoDB::Upgrading::v1(3)"
name: "mongodb-upgrading-v1"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-upgrading-v1/"
description: "MongoDB::Upgrading::v1 – Deprecations and behavior changes from v0 to v1"
---

<p>MongoDB::Upgrading::v1 – Deprecations and behavior changes from v0 to v1</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>The v1 driver represents a substantial step forward in functionality and consistency. There are many areas where the old API has been deprecated or changed in a backward breaking way.</p>
<p>This document is intended to help developers update their code to take into account API changes from the v0 driver to the v1 driver.</p> <h2>RATIONALE</h2>
<p>Changes to the driver were deemed necessary to achieve certain goals:</p>
<ul> <li>consistency (intra-driver) – many parts of the v0 API were inconsistent, behaving differently from method to method; the v1 API minimizes developer surprises by improving consistency in return types and exception mechanisms.</li> <li>consistency (inter-driver) — &quot;next-generation&quot; MongoDB drivers across all languages are converging on common APIs and common behaviors; this simplifies developer education and support, as cross-language examples will be similar.</li> <li>encapsulation – too many low-level, internal operations were exposed as part of the API, which complicates maintenance work; the v1 API aims to minimize the &quot;public surface&quot; available to developers, allowing faster future development keeping up with MongoDB server enhancements with less risk of breakage.</li> <li>abstraction – many v0 methods returned raw server documents for end-user code to inspect, which is brittle in the face of changes in server responses over time; the v1 API uses result classes to abstract the details behind standardized accessors.</li> <li>server compatibility – some new features and behavior changes in the MongoDB server no longer fit the old driver design; the v1 driver transparently supports both old and new servers.</li> <li>portability – the v0 driver had a large dependency tree and substantial non-portable C code; the v1 driver removes some dependencies and uses widely-used, well-tested CPAN modules in place of custom C code where possible; it lays the groundwork for a future &quot;pure-Perl optional&quot; driver.</li> <li>round-trippable data – the v0 BSON implementation could easily change data types when round-tripping documents; the v1 driver is designed to round-trip data correctly whenever possible (within the limits of Perl's dynamic typing).</li>
</ul> <h2>INSTALLATION AND DEPENDENCY CHANGES</h2> <h3>Moo instead of Moose</h3>
<p>The v1 driver uses Moo instead of Moose. This change results in a slightly faster driver and a significantly reduced deep dependency tree.</p> <h3>SSL and SASL</h3>
<p>The v0 driver required a compiler and OpenSSL and libgsasl for SSL and SASL support, respectively. The v1 driver instead relies on CPAN modules &quot;IO::Socket::SSL&quot; and &quot;Authen::SASL&quot; for SSL and SASL support, respectively.</p>
<p>SSL configuration is now possible via the ssl attribute.</p>
<p>Authentication configuration is described in &quot;AUTHENTICATION&quot; in MongoDB::MongoClient.</p> <h2>BEHAVIOR CHANGES</h2> <h3>MongoClient configuration</h3>
<p><i>New configuration options</i></p>
<p>Several configuration options have been added, with particular emphasis on adding more granular control of timings and timeout behaviors.</p>
<ul> <li>&quot;auth_mechanism&quot;</li> <li>&quot;auth_mechanism_properties&quot;</li> <li>&quot;bson_codec&quot;</li> <li>&quot;connect_timeout_ms&quot;</li> <li>&quot;heartbeat_frequency_ms&quot;</li> <li>&quot;local_threshold_ms&quot;</li> <li>&quot;max_time_ms&quot;</li> <li>&quot;replica_set_name&quot;</li> <li>&quot;read_pref_mode&quot;</li> <li>&quot;read_pref_tag_sets&quot;</li> <li>&quot;server_selection_timeout_ms&quot;</li> <li>&quot;socket_check_interval_ms&quot;</li> <li>&quot;socket_timeout_ms&quot;</li>
</ul>
<p><i>Replica set configuration</i></p>
<p>Connecting to a replica set now requires a replica set name, given either with the &quot;replica_set_name&quot; option for MongoDB::MongoClient or with the &quot;replicaSet&quot; option in a connection string. For example:</p>

<pre>    $client = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://rs1.example.com,rs2.example.com/&quot;,
        replica_set_name =&gt; 'the_set',
    );
    $client = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://rs1.example.com,rs2.example.com/?replicaSet=the_set&quot;
    );
</pre>
<p><i>Configuration options changed to read-only</i></p>
<p>Configuration options are changing to be immutable to prevent surprising action-at-a-distance. (E.g. changing an attribute value in some part of the code changes it for other parts of the code that didn't expect it.) Going forward, options may be set at MongoDB::MongoClient construction time only.</p>
<p>The following options have changed to be read-only:</p>
<ul> <li>&quot;db_name&quot;</li> <li>&quot;j&quot;</li> <li>&quot;password&quot;</li> <li>&quot;ssl&quot;</li> <li>&quot;username&quot;</li> <li>&quot;w&quot;</li> <li>&quot;wtimeout&quot;</li>
</ul>
<p>Write concern may be overridden at the MongoDB::Database and MongoDB::Collection level during construction of those objects. For more details, see the later section on write concern changes.</p>
<p><i>Mapping between connection string and configuration options</i></p>
<p>Many configuration options may be set via a connection string URI in the &quot;host&quot; option. In the v0 driver, the precedence between the connection string and constructor options was completely inconsistent. In the v1 driver, options set via a connection string URI will take precedence over options passed to the constructor. This is consistent with with other MongoDB drivers (as well as how DBI treats Data Source Names).</p>
<p>The list of servers and ports as well as the optional &quot;username&quot;, &quot;password&quot; and &quot;db_name&quot; options come directly from URI structure. Other options are parsed as key-value parameters at the end of the connection string. The following table shows how connection string keys map to configuration options in the MongoDB::MongoClient:</p>

<pre>    Connection String Key           MongoClient option
    ---------------------------     -----------------------------
    authMechanism                   auth_mechanism
    authMechanismProperties         auth_mechanism_properties
    connectTimeoutMS                connect_timeout_ms
    heartbeatFrequencyMS            heartbeat_frequency_ms
    journal                         j
    localThresholdMS                local_threshold_ms
    maxTimeMS                       max_time_ms
    readPreference                  read_pref_mode
    readPreferenceTags              read_pref_tag_sets
    replicaSet                      replica_set_name
    serverSelectionTimeoutMS        server_selection_timeout_ms
    socketCheckIntervalMS           socket_check_interval_ms
    socketTimeoutMS                 socket_timeout_ms
    ssl                             ssl
    w                               w
    wTimeoutMS                      wtimeout
</pre>
<p>The &quot;readPreferenceTags&quot; and &quot;authMechanismProperties&quot; keys take colon-delimited, comma-separated pairs:</p>

<pre>    readPreferenceTags=dc:nyeast,rack:1
    authMechanismProperties=SERVICE_NAME:mongodb
</pre>
<p>The &quot;readPreferenceTags&quot; option may be repeated to build up a list of tag set documents:</p>

<pre>    readPreferenceTags=dc:nyc,rack:1&amp;readPreferenceTags=dc:nyc
</pre>
<p><i>Deprecated configuration options</i></p>
<p>Several options have been superseded, replaced or renamed for clarity and are thus deprecated and undocumented. They are kept for a limited degree of backwards compatibility. They will be generally be used as fallbacks for other options. If any were read-write, they have also been changed to read-only.</p>
<ul> <li>&quot;dt_type&quot; — see &quot;BSON encoding changes&quot; for details.</li> <li>&quot;query_timeout&quot; — replaced by &quot;socket_timeout_ms&quot;; if set, this will be used as a fallback default for &quot;socket_timeout_ms&quot;.</li> <li>&quot;sasl&quot; — superseded by &quot;auth_mechanism&quot;; if set, this will be used along with &quot;sasl_mechanism&quot; as a fallback default for &quot;auth_mechanism&quot;.</li> <li>&quot;sasl_mechanism&quot; — superseded by &quot;auth_mechanism&quot;; if set, this will be used as a fallback default for &quot;auth_mechanism&quot;.</li> <li>&quot;timeout&quot; — replaced by &quot;connect_timeout_ms&quot;; if set, this will be used as a fallback default for &quot;connect_timeout_ms&quot;.</li>
</ul>
<p>These will be removed in a future major release.</p>
<p><i>Configuration options removed</i></p>
<p>Some configuration options have been removed entirely, as they no longer serve any purpose given changes to server discovery, server selection and connection handling:</p>
<ul> <li>&quot;auto_connect&quot;</li> <li>&quot;auto_reconnect&quot;</li> <li>&quot;find_master&quot;</li> <li>&quot;max_bson_size&quot;</li>
</ul>
<p>As described further below in the &quot;BSON encoding changes&quot; section, these BSON encoding configuration options have been removed as well:</p>
<ul> <li>&quot;inflate_dbrefs&quot;</li> <li>&quot;inflate_regexps&quot;</li>
</ul>
<p>Removed configuration options will be ignored if passed to the MongoDB::MongoClient constructor.</p> <h3>Lazy connections and reconnections on demand</h3>
<p>The improved approach to server monitoring and selection allows all connections to be lazy. When the client is constructed, no connections are made until the first network operation is needed. At that time, the client will scan all servers in the seed list and begin regular monitoring. Connections that drop will be re-established when needed.</p>
<p><b>IMPORTANT:</b> Code that used to rely on a fatal exception from &quot;MongoDB::MongoClient-&gt;new&quot; when no mongod is available will break. Instead, users are advised to just conduct their operations and be prepared to handle errors.</p>
<p>For testing, users may wish to run a simple command to check that a mongod is ready:</p>

<pre>    use Test::More;
    # OLD WAY: BROKEN
    plan skip_all =&gt; 'no mongod' unless eval {
        MongoDB::MongoClient-&gt;new
    };
    # NEW WAY 1: with MongoDB::MongoClient
    plan skip_all =&gt; 'no mongod' unless eval {
        MongoDB::MongoClient-&gt;new-&gt;db('admin')-&gt;run_command(
            [ ismaster =&gt; 1 ]
        )
    };
    # NEW WAY 2: with MongoDB and connect
    plan skip_all =&gt; 'no mongod' unless eval {
        MongoDB-&gt;connect-&gt;db('admin')-&gt;run_command([ ismaster =&gt; 1 ])
    };
</pre>
<p>See SERVER SELECTION and SERVER MONITORING AND FAILOVER in MongoDB::MongoClient for details.</p> <h3>Exceptions are the preferred error handling approach</h3>
<p>In the v0 driver, errors could be indicated in various ways:</p>
<ul> <li>boolean return value</li> <li>string return value is an error; hash ref is success</li> <li>document that might contain an 'err', 'errmsg' or '$err' field</li> <li>thrown string exception</li>
</ul>
<p>Regardless of the documented error handling, every method that involved a network operation would throw an exception on various network errors.</p>
<p>In the v1 driver, exceptions objects are the standard way of indicating errors. The exception hierarchy is described in MongoDB::Error.</p> <h3>Cursors and query responses</h3>
<p>In v0, MongoDB::Cursor objects were used for ordinary queries as well as the query-like commands aggregation and parallel scan. However, only cursor iteration commands worked for aggregation and parallel scan &quot;cursors&quot;; the rest of the MongoDB::Cursor API didn't apply and was fatal.</p>
<p>In v1, all result iteration is done via the new MongoDB::QueryResult class. MongoDB::Cursor is now just a thin wrapper that holds query parameters, instantiates a MongoDB::QueryResult on demand, and passes iteration methods through to the query result object.</p>
<p>This significantly simplifies the code base and should have little end-user visibility unless users are specifically checking the return type of queries and query-like methods.</p>
<p>The &quot;explain&quot; cursor method no longer resets the cursor.</p>
<p>The &quot;slave_okay&quot; cursor method now sets the &quot;read_preference&quot; to 'secondaryPreferred' or clears it to 'primary'.</p>
<p>The &quot;snapshot&quot; cursor method now requires a boolean argument, allowing it to be turned on or off before executing the query. Calling it without an argument (as it was in v0) is a fatal exception.</p>
<p>Parallel scan &quot;cursors&quot; are now QueryResult objects, with the same iteration methods as in v0.</p>
<p>The $MongoDB::Cursor::slave_okay global variable has been removed as part of the revision to read preference handling. See the read preferences section below for more details.</p>
<p>The $MongoDB::Cursor::timeout global variable has also been removed. Timeouts are set during MongoDB::MongoClient configuration and are immutable. See the section on configuration changes for more.</p> <h3>Aggregation API</h3>
<p>On MongoDB 2.6 or later, &quot;aggregate&quot; always uses a cursor to execute the query. The &quot;batchSize&quot; option has been added (but has no effect prior to 2.6). The &quot;cursor&quot; option is deprecated.</p>
<p>The return types for the &quot;aggregate&quot; method are now <b>always</b> QueryResult objects, regardless of whether the aggregation uses a cursor internally or is an 'explain'.</p>
<p><b>NOTE</b>: To help users with a 2.6 mongos and mixed version shards with versions before 2.6, passing the deprecated 'cursor' option with a false value will disable the use of a cursor. This workaround is provided for convenience and will be removed when 2.4 is no longer supported.</p> <h3>Read preference objects and the read_preference method</h3>
<p>A new MongoDB::ReadPreference class is used to encapsulate read preference attributes. In the v1 driver, it is constructed from the &quot;read_pref_mode&quot; and &quot;read_pref_tag_sets&quot; attributes on MongoDB::MongoClient:</p>

<pre>    MongoDB::MongoClient-&gt;new(
        read_pref_mode =&gt; 'primaryPreferred',
        read_pref_tag_sets =&gt; [ { dc =&gt; 'useast' }, {} ],
    );
</pre>
<p>The old &quot;read_preference&quot; method to change the read preference has been removed and trying to set a read preference after the client has been created is a fatal error. The old mode constants PRIMARY, SECONDARY, etc. have been removed.</p>
<p>The &quot;read_preference&quot; method now returns the MongoDB::ReadPreference object generated from &quot;read_pref_mode&quot; and &quot;read_pref_tag_sets&quot;.</p>
<p>It is inherited by MongoDB::Database, MongoDB::Collection, and MongoDB::GridFS objects unless provided as an option to the relevant factory methods:</p>

<pre>    my $coll = $db-&gt;get_collection(
        &quot;foo&quot;, { read_preference =&gt; 'secondary' }
    );
</pre>
<p>Such &quot;read_preference&quot; arguments may be a MongoDB::ReadPreference object, a hash reference of arguments to construct one, or a string that represents the read preference mode.</p>
<p>MongoDB::Database and MongoDB::Collection also have &quot;clone&quot; methods that allow easy alteration of a read preference for a limited scope.</p>

<pre>    my $coll2 = $coll-&gt;clone( read_preference =&gt; 'secondaryPreferred' );
</pre>
<p>For MongoDB::Cursor, the &quot;read_preference&quot; method sets a hidden read preference attribute that is used for the query in place of the MongoDB::MongoClient default &quot;read_preference&quot; attribute. This means that calling &quot;read_preference&quot; on a cursor object no longer changes the read preference globally on the client – the read preference change is scoped to the cursor object only.</p> <h3>Write concern objects and removing the safe argument</h3>
<p>A new MongoDB::WriteConcern class is used to encapsulate write concern attributes. In the v1 driver, it is constructed from the &quot;w&quot;, &quot;wtimeout&quot; and &quot;j&quot; attributes on MongoDB::MongoClient:</p>

<pre>    MongoDB::MongoClient-&gt;new( w =&gt; 'majority', wtimeout =&gt; 1000 );
</pre>
<p>The &quot;write_concern&quot; method now returns the MongoDB::WriteConcern object generated from &quot;w&quot;, &quot;wtimeout&quot; and &quot;j&quot;.</p>
<p>It is inherited by MongoDB::Database, MongoDB::Collection, and MongoDB::GridFS objects unless provided as an option to the relevant factory methods:</p>

<pre>    $db = $client-&gt;get_database(
        &quot;test&quot;, { write_concern =&gt; { w =&gt; 'majority' } }
    );
</pre>
<p>Such &quot;write_concern&quot; arguments may be a MongoDB::WriteConcern object, a hash reference of arguments to construct one, or a string that represents the &quot;w&quot; mode.</p>
<p>MongoDB::Database and MongoDB::Collection also have &quot;clone&quot; methods that allow easy alteration of a write concern for a limited scope.</p>

<pre>    my $coll2 = $coll-&gt;clone( write_concern =&gt; { w =&gt; 1 } );
</pre>
<p>The &quot;safe&quot; argument is no longer used in the new CRUD API.</p> <h3>Authentication based only on configuration options</h3>
<p>Authentication now happens automatically on connection during the &quot;handshake&quot; with any given server based on the auth_mechanism attribute.</p>
<p>The old &quot;authenticate&quot; method in MongoDB::MongoClient has been removed.</p> <h3>Bulk API</h3>
<p><i>Bulk method names changed to match CRUD API</i></p>
<p>Method names match the new CRUD API, e.g. &quot;insert_one&quot; instead of &quot;insert&quot; and so one. The legacy names are deprecated.</p>
<p><i>Bulk insertion</i></p>
<p>Insertion via the bulk API will <b>NOT</b> insert an &quot;_id&quot; into the original document if one does not exist. Previous documentation was not specific whether this was the case or if the &quot;_id&quot; was added to the document sent to the server.</p>
<p><i>Bulk write results</i></p>
<p>The bulk write results class has been renamed to MongoDB::BulkWriteResult. It keeps &quot;MongoDB::WriteResult&quot; as an empty superclass for some backwards compatibility so that &quot;$result-&gt;isa(&quot;MongoDB::WriteResult&quot;)&quot; will continue to work as expected.</p>
<p>The attributes have been renamed to be consistent with the new CRUD API. The legacy names are deprecated, but are available as aliases.</p> <h3>GridFS</h3>
<p>The MongoDB::GridFS class now has explicit read preference and write concern attributes inherited from MongoDB::MongoClient or MongoDB::Database, just like MongoDB::Collection. This means that GridFS operations now default to an acknowledged write concern, just like collection operations have been doing since v0.502.0 in 2012.</p>
<p>The use of &quot;safe&quot; is deprecated.</p>
<p>Support for ancient, undocumented positional parameters circa 2010 has been removed.</p> <h3>Low-level functions removed</h3>
<p>Low-level driver functions have been removed from the public API.</p> <h3>MongoDB::Connection removed</h3>
<p>The &quot;MongoDB::Connection&quot; module was deprecated in v0.502.0 and has been removed.</p> <h3>BSON encoding changes</h3>
<p>In the v1 driver, BSON encoding and decoding have been encapsulated into a MongoDB::BSON codec object. This can be provided at any level, from MongoDB::MongoClient to MongoDB::Collection. If not provided, a default will be created that behaves similarly to the v0 encoding/decoding functions, except for the following changes.</p>
<p><i>$MongoDB::BSON::use_binary</i><i> removed</i></p>
<p>Historically, this defaulted to false, which corrupts binary data when round tripping. Retrieving a binary data element and re-inserting it would have resulted in a field with UTF-8 encoded string of binary data.</p>
<p>Going forward, binary data will be returned as a MongoDB::BSON::Binary object. A future driver may add the ability to control decoding to allow alternative representations.</p>
<p><i>$MongoDB::BSON::use_boolean</i><i> removed</i></p>
<p>This global variable never worked. BSON booleans were always deserialized as boolean objects. A future driver may add the ability to control boolean representation.</p>
<p><i>$MongoDB::BSON::utf8_flag_on</i><i> removed</i></p>
<p>In order to ensure round-tripping of string data, this variable is removed. BSON strings will always be decoded to Perl character strings. Anything else risks double-encoding a round-trip.</p>
<p><i>$MongoDB::BSON::looks_like_number</i><i> and </i><i>$MongoDB::BSON::char</i><i> deprecated and re-scoped</i></p>
<p>In order to allow a future driver to provide more flexible user-customized encoding and decoding, these global variables are deprecated. If set, they will be examined during &quot;MongoDB::MongoClient-&gt;new()&quot; to set the configuration of a default MongoDB::BSON codec (if one is not provided). Changing them later will <b>NOT</b> change the behavior of the codec object.</p>
<p><i>&quot;MongoDB::MongoClient&quot;</i><i> option </i><i>&quot;inflate_regexps&quot;</i><i> removed</i></p>
<p>Previously, BSON regular expressions decoded to &quot;qr{}&quot; references by default and the &quot;MongoDB::MongoClient&quot; &quot;inflate_regexps&quot; option was available to decode instead to MongoDB::BSON::Regexps.</p>
<p>Going forward in the v1.0.0 driver, for safety and consistency with other drivers, BSON regular expressions <b>always</b> decode to MongoDB::BSON::Regexp objects.</p>
<p><i>&quot;MongoDB::MongoClient&quot;</i><i> option </i><i>&quot;inflate_dbrefs&quot;</i><i> removed</i></p>
<p>The &quot;inflate_dbrefs&quot; configuration option has been removed and replaced with a &quot;dbref_callback&quot; option in MongoDB::BSON.</p>
<p>By default, the &quot;MongoDB::MongoClient&quot; will create a MongoDB::BSON codec that will construct MongoDB::DBRef objects. This ensures that DBRefs properly round-trip.</p>
<p><i>&quot;MongoDB::MongoClient&quot;</i><i> option </i><i>&quot;dt_type&quot;</i><i> deprecated and changed to read-only</i></p>
<p>The &quot;dt_type&quot; option is now only takes effect if &quot;MongoDB::MongoClient&quot; constructs a MongoDB::BSON codec object. It has been changed to a read-only attribute so that any code that relied on changing &quot;dt_type&quot; after constructing a &quot;MongoDB::MongoClient&quot; object will fail instead of being silently ignored.</p>
<p><i>Int32 vs Int64 encoding changes</i></p>
<p>On 64-bit Perls, integers that fit in 32-bits will be encoded as BSON Int32 (whereas previously these were always encoded as BSON Int64).</p>
<p>Math::BigInt objects will always be encoded as BSON Int64, which allows users to force 64-bit encoding if desired.</p>
<p><i>Added support for Time::Moment</i></p>
<p>Time::Moment is a much faster replacement for the venerable DateTime module. The BSON codec will serialize Time::Moment objects correctly and can use that module as an argument for the &quot;dt_type&quot; codec attribute.</p>
<p><i>Added support for encoding common JSON boolean classes</i></p>
<p>Most JSON libraries on CPAN implement their own boolean classes. The following libraries boolean types will now encode correctly as BSON booleans:</p>
<ul> <li>JSON::XS</li> <li>Cpanel::JSON::XS</li> <li>JSON::PP</li> <li>JSON::Tiny</li> <li>Mojo::JSON</li>
</ul> <h3>DBRef objects</h3>
<p>The &quot;fetch&quot; method and related attributes &quot;client&quot;, &quot;verify_db&quot;, and &quot;verify_coll&quot; have been removed from MongoDB::DBRef.</p>
<p>Providing a &quot;fetch&quot; method was inconsistent with other MongoDB drivers, which either never provided it, or have dropped it in the next-generation drivers. It requires a &quot;client&quot; attribute, which tightly couples BSON decoding to the client model, causing circular reference issues and triggering Perl memory bugs under threads. Therefore, the v1.0.0 driver no longer support fetching directly from MongoDB::DBRef; users will need to implement their own methods for dereferencing.</p>
<p>Additionally, the &quot;db&quot; attribute is now optional, consistent with the specification for DBRefs.</p>
<p>Also, all attributes (&quot;ref&quot;, &quot;id&quot; and &quot;db&quot;) are now read-only, consistent with the move toward immutable objects throughout the driver.</p>
<p>To support round-tripping DBRefs with additional fields other than $ref, $id and $db, the DBRef class now has an attribute called &quot;extra&quot;. As not all drivers support this feature, using it for new DBRefs is not recommended.</p> <h2>DEPRECATED METHODS</h2>
<p>Deprecated options and methods may be removed in a future release. Their documentation has been removed to discourage ongoing use. Unless otherwise stated, they will continue to behave as they previously did, allowing a degree of backwards compatibility until code is updated to the new MongoDB driver API.</p> <h3>MongoDB::Database</h3>
<ul> <li>eval – MongoDB 3.0 deprecated the '$eval' command, so this helper method is deprecated as well.</li> <li>last_error — Errors are now indicated via exceptions at the time database commands are executed.</li>
</ul> <h3>MongoDB::Collection</h3>
<ul> <li>insert, batch_insert, remove, update, save, query and find_and_modify — A new common driver CRUD API replaces these legacy methods.</li> <li>get_collection — This method implied that collections could be contained inside collection. This doesn't actually happen so it's confusing to have a Collection be a factory for collections. Users who want nested namespaces should be explicit and create them off Database objects instead.</li> <li>ensure_index, drop_indexes, drop_index, get_index — A new MongoDB::IndexView class is accessible through the &quot;indexes&quot; method, offering greater consistency in behavior across drivers.</li> <li>validate — The return values have changed over different server versions, so this method is risky to use; it has more use as a one-off tool, which can be accomplished via &quot;run_command&quot;.</li>
</ul> <h3>MongoDB::CommandResult</h3>
<dl> 
<dt>•</dt> 
<dd>result — has been renamed to 'output' for clarity</dd>
</dl> <h3>MongoDB::Cursor</h3>
<ul> <li>slave_ok — this modifier method is superseded by the 'read_preference' modifier method</li> <li>count — this is superseded by the &quot;MongoDB::Collection#count&quot; in MongoDB::Collection count method. Previously, this ignored skip/limit unless a true argument was passed, which was a bizarre, non-intuitive and inconsistent API.</li>
</ul> <h3>MongoDB::BulkWrite and MongoDB::BulkWriteView</h3>
<ul> <li>insert — renamed to 'insert_one' for consistency with CRUD API</li> <li>update — renamed to 'update_many' for consistency with CRUD API</li> <li>remove — renamed to 'delete_many' for consistency with CRUD API</li> <li>remove_one — renamed to 'delete_one' for consistency with CRUD API</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
