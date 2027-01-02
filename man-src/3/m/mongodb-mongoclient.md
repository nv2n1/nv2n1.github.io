---
title: "MongoDB::MongoClient(3)"
name: "mongodb-mongoclient"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-mongoclient/"
description: "MongoDB::MongoClient – A connection to a MongoDB server or multi-server deployment"
---

<p>MongoDB::MongoClient – A connection to a MongoDB server or multi-server deployment</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use MongoDB; # also loads MongoDB::MongoClient
    # connect to localhost:27017
    my $client = MongoDB::MongoClient-&gt;new;
    # connect to specific host and port
    my $client = MongoDB::MongoClient-&gt;new(
        host =&gt; "mongodb://mongo.example.com:27017"
    );
    # connect to a replica set (set name *required*)
    my $client = MongoDB::MongoClient-&gt;new(
        host =&gt; "mongodb://mongo1.example.com,mongo2.example.com",
        replica_set_name =&gt; 'myset',
    );
    # connect to a replica set with URI (set name *required*)
    my $client = MongoDB::MongoClient-&gt;new(
        host =&gt; "mongodb://mongo1.example.com,mongo2.example.com/?replicaSet=myset",
    );
    my $db = $client-&gt;get_database("test");
    my $coll = $db-&gt;get_collection("people");
    $coll-&gt;insert({ name =&gt; "John Doe", age =&gt; 42 });
    my @people = $coll-&gt;find()-&gt;all();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;MongoDB::MongoClient&quot; class represents a client connection to one or more MongoDB servers.</p>
<p>By default, it connects to a single server running on the local machine listening on the default port 27017:</p>

<pre>    # connects to localhost:27017
    my $client = MongoDB::MongoClient-&gt;new;
</pre>
<p>It can connect to a database server running anywhere, though:</p>

<pre>    my $client = MongoDB::MongoClient-&gt;new(host =&gt; 'example.com:12345');
</pre>
<p>See the &quot;host&quot; attribute for more options for connecting to MongoDB.</p>
<p>MongoDB can be started in authentication mode &lt;http://docs.mongodb.org/manual/core/authentication/&gt;, which requires clients to log in before manipulating data. By default, MongoDB does not start in this mode, so no username or password is required to make a fully functional connection. To configure the client for authentication, see the &quot;AUTHENTICATION&quot; section.</p>
<p>The actual socket connections are lazy and created on demand. When the client object goes out of scope, all socket will be closed. Note that MongoDB::Database, MongoDB::Collection and related classes could hold a reference to the client as well. Only when all references are out of scope will the sockets be closed.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>The &quot;host&quot; attribute specifies either a single server to connect to (as &quot;hostname&quot; or &quot;hostname:port&quot;), or else a connection string URI with a seed list of one or more servers plus connection options.</p>
<p><b>NOTE</b>: Options specified in the connection string take precedence over options provided as constructor arguments.</p>
<p>Defaults to the connection string URI &quot;mongodb://localhost:27017&quot;.</p>
<p>For IPv6 support, you must have a recent version of IO::Socket::IP installed. This module ships with the Perl core since v5.20.0 and is available on CPAN for older Perls.</p> <h3>app_name</h3>
<p>This attribute specifies an application name that should be associated with this client. The application name will be communicated to the server as part of the initial connection handshake, and will appear in connection-level and operation-level diagnostics on the server generated on behalf of this client. This may be set in a connection string with the &quot;appName&quot; option.</p>
<p>The default is the empty string, which indicates a lack of an application name.</p>
<p>The application name must not exceed 128 bytes.</p> <h3>auth_mechanism</h3>
<p>This attribute determines how the client authenticates with the server. Valid values are:</p>
<ul> <li>NONE</li> <li>DEFAULT</li> <li>MONGODB-CR</li> <li>MONGODB-X509</li> <li>GSSAPI</li> <li>PLAIN</li> <li>SCRAM-SHA-1</li>
</ul>
<p>If not specified, then if no username or &quot;authSource&quot; URI option is provided, it defaults to NONE. Otherwise, it is set to DEFAULT, which chooses SCRAM-SHA-1 if available or MONGODB-CR otherwise.</p>
<p>This may be set in a connection string with the &quot;authMechanism&quot; option.</p> <h3>auth_mechanism_properties</h3>
<p>This is an optional hash reference of authentication mechanism specific properties. See &quot;AUTHENTICATION&quot; for details.</p>
<p>This may be set in a connection string with the &quot;authMechanismProperties&quot; option. If given, the value must be key/value pairs joined with a &quot;:&quot;. Multiple pairs must be separated by a comma. If &quot;: or &quot;,&quot; appear in a key or value, they must be URL encoded.</p> <h3>bson_codec</h3>
<p>An object that provides the &quot;encode_one&quot; and &quot;decode_one&quot; methods, such as from BSON. It may be initialized with a hash reference that will be coerced into a new BSON object.</p>
<p>If not provided, a BSON object with default values will be generated.</p> <h3>compressors</h3>
<p>An array reference of compression type names. Currently, &quot;zlib&quot;, &quot;zstd&quot; and &quot;snappy&quot; are supported.</p> <h3>zlib_compression_level</h3>
<p>An integer from -1 to 9 specifying the compression level to use when &quot;compression&quot; is set to &quot;zlib&quot;.</p>
<p><b>Note</b>: When the special value -1 is given, the default compression level will be used.</p> <h3>connect_timeout_ms</h3>
<p>This attribute specifies the amount of time in milliseconds to wait for a new connection to a server.</p>
<p>The default is 10,000 ms.</p>
<p>If set to a negative value, connection operations will block indefinitely until the server replies or until the operating system TCP/IP stack gives up (e.g. if the name can't resolve or there is no process listening on the target host/port).</p>
<p>A zero value polls the socket during connection and is thus likely to fail except when talking to a local process (and perhaps even then).</p>
<p>This may be set in a connection string with the &quot;connectTimeoutMS&quot; option.</p> <h3>db_name</h3>
<p>Optional. If an &quot;auth_mechanism&quot; requires a database for authentication, this attribute will be used. Otherwise, it will be ignored. Defaults to &quot;admin&quot;.</p>
<p>This may be provided in the connection string URI as a path between the authority and option parameter sections. For example, to authenticate against the &quot;admin&quot; database (showing a configuration option only for illustration):</p>

<pre>    mongodb://localhost/admin?readPreference=primary
</pre> <h3>heartbeat_frequency_ms</h3>
<p>The time in milliseconds (non-negative) between scans of all servers to check if they are up and update their latency. Defaults to 60,000 ms.</p>
<p>This may be set in a connection string with the &quot;heartbeatFrequencyMS&quot; option.</p> <h3>j</h3>
<p>If true, the client will block until write operations have been committed to the server's journal. Prior to MongoDB 2.6, this option was ignored if the server was running without journaling. Starting with MongoDB 2.6, write operations will fail if this option is used when the server is running without journaling.</p>
<p>This may be set in a connection string with the &quot;journal&quot; option as the strings 'true' or 'false'.</p> <h3>local_threshold_ms</h3>
<p>The width of the 'latency window': when choosing between multiple suitable servers for an operation, the acceptable delta in milliseconds (non-negative) between shortest and longest average round-trip times. Servers within the latency window are selected randomly.</p>
<p>Set this to &quot;0&quot; to always select the server with the shortest average round trip time. Set this to a very high value to always randomly choose any known server.</p>
<p>Defaults to 15 ms.</p>
<p>See &quot;SERVER SELECTION&quot; for more details.</p>
<p>This may be set in a connection string with the &quot;localThresholdMS&quot; option.</p> <h3>max_staleness_seconds</h3>
<p>The &quot;max_staleness_seconds&quot; parameter represents the maximum replication lag in seconds (wall clock time) that a secondary can suffer and still be eligible for reads. The default is -1, which disables staleness checks. Otherwise, it must be a positive integer.</p>
<p><b>Note</b>: this will only be used for server versions 3.4 or greater, as that was when support for staleness tracking was added.</p>
<p>If the read preference mode is 'primary', then &quot;max_staleness_seconds&quot; must not be supplied.</p>
<p>The &quot;max_staleness_seconds&quot; must be at least the &quot;heartbeat_frequency_ms&quot; plus 10 seconds (which is how often the server makes idle writes to the oplog).</p>
<p>This may be set in a connection string with the &quot;maxStalenessSeconds&quot; option.</p> <h3>max_time_ms</h3>
<p>Specifies the maximum amount of time in (non-negative) milliseconds that the server should use for working on a database command. Defaults to 0, which disables this feature. Make sure this value is shorter than &quot;socket_timeout_ms&quot;.</p>
<p><b>Note</b>: this will only be used for server versions 2.6 or greater, as that was when the $maxTimeMS meta-operator was introduced.</p>
<p>You are <b>strongly</b> encouraged to set this variable if you know your environment has MongoDB 2.6 or later, as getting a definitive error response from the server is vastly preferred over a getting a network socket timeout.</p>
<p>This may be set in a connection string with the &quot;maxTimeMS&quot; option.</p> <h3>monitoring_callback</h3>
<p>Specifies a code reference used to receive monitoring events. See MongoDB::Monitoring for more details.</p> <h3>password</h3>
<p>If an &quot;auth_mechanism&quot; requires a password, this attribute will be used. Otherwise, it will be ignored.</p>
<p>This may be provided in the connection string URI as a &quot;username:password&quot; pair in the leading portion of the authority section before a &quot;@&quot; character. For example, to authenticate as user &quot;mulder&quot; with password &quot;trustno1&quot;:</p>

<pre>    mongodb://mulder:trustno1@localhost
</pre>
<p>If the username or password have a &quot;:&quot; or &quot;@&quot; in it, they must be URL encoded. An empty password still requires a &quot;:&quot; character.</p> <h3>port</h3>
<p>If a network port is not specified as part of the &quot;host&quot; attribute, this attribute provides the port to use. It defaults to 27107.</p> <h3>read_concern_level</h3>
<p>The read concern level determines the consistency level required of data being read.</p>
<p>The default level is &quot;undef&quot;, which means the server will use its configured default.</p>
<p>If the level is set to &quot;local&quot;, reads will return the latest data a server has locally.</p>
<p>Additional levels are storage engine specific. See Read Concern &lt;http://docs.mongodb.org/manual/search/?query=readConcern&gt; in the MongoDB documentation for more details.</p>
<p>This may be set in a connection string with the the &quot;readConcernLevel&quot; option.</p> <h3>read_pref_mode</h3>
<p>The read preference mode determines which server types are candidates for a read operation. Valid values are:</p>
<ul> <li>primary</li> <li>primaryPreferred</li> <li>secondary</li> <li>secondaryPreferred</li> <li>nearest</li>
</ul>
<p>For core documentation on read preference see &lt;http://docs.mongodb.org/manual/core/read-preference/&gt;.</p>
<p>This may be set in a connection string with the &quot;readPreference&quot; option.</p> <h3>read_pref_tag_sets</h3>
<p>The &quot;read_pref_tag_sets&quot; parameter is an ordered list of tag sets used to restrict the eligibility of servers, such as for data center awareness. It must be an array reference of hash references.</p>
<p>The application of &quot;read_pref_tag_sets&quot; varies depending on the &quot;read_pref_mode&quot; parameter. If the &quot;read_pref_mode&quot; is 'primary', then &quot;read_pref_tag_sets&quot; must not be supplied.</p>
<p>For core documentation on read preference see &lt;http://docs.mongodb.org/manual/core/read-preference/&gt;.</p>
<p>This may be set in a connection string with the &quot;readPreferenceTags&quot; option. If given, the value must be key/value pairs joined with a &quot;:&quot;. Multiple pairs must be separated by a comma. If &quot;: or &quot;,&quot; appear in a key or value, they must be URL encoded. The &quot;readPreferenceTags&quot; option may appear more than once, in which case each document will be added to the tag set list.</p> <h3>replica_set_name</h3>
<p>Specifies the replica set name to connect to. If this string is non-empty, then the topology is treated as a replica set and all server replica set names must match this or they will be removed from the topology.</p>
<p>This may be set in a connection string with the &quot;replicaSet&quot; option.</p> <h3>retry_reads</h3> <h3>retry_writes</h3>
<p>Whether the client should use retryable writes for supported commands. The default value is true, which means that commands which support retryable writes will be retried on certain errors, such as &quot;not master&quot; and &quot;node is recovering&quot; errors.</p>
<p>This may be set in a connection string with the &quot;retryWrites&quot; option.</p>
<p>Note that this is only supported on MongoDB &gt; 3.6 in Replica Set or Shard Clusters, and will be ignored on other deployments.</p>
<p>Unacknowledged write operations also do not support retryable writes, even when retry_writes has been enabled.</p>
<p>The supported single statement write operations are currently as follows:</p>
<ul> <li>&quot;insert_one&quot;</li> <li>&quot;update_one&quot;</li> <li>&quot;replace_one&quot;</li> <li>&quot;delete_one&quot;</li> <li>&quot;find_one_and_delete&quot;</li> <li>&quot;find_one_and_replace&quot;</li> <li>&quot;find_one_and_update&quot;</li>
</ul>
<p>The supported multi statement write operations are as follows:</p>
<ul> <li>&quot;insert_many&quot;</li> <li>&quot;bulk_write&quot;</li>
</ul>
<p>The multi statement operations may be ether ordered or unordered. Note that for &quot;bulk_write&quot; operations, the request may not include update_many or delete_many operations.</p> <h3>server_selection_timeout_ms</h3>
<p>This attribute specifies the amount of time in milliseconds to wait for a suitable server to be available for a read or write operation. If no server is available within this time period, an exception will be thrown.</p>
<p>The default is 30,000 ms.</p>
<p>See &quot;SERVER SELECTION&quot; for more details.</p>
<p>This may be set in a connection string with the &quot;serverSelectionTimeoutMS&quot; option.</p> <h3>server_selection_try_once</h3>
<p>This attribute controls whether the client will make only a single attempt to find a suitable server for a read or write operation. The default is true.</p>
<p>When true, the client will <b>not</b> use the &quot;server_selection_timeout_ms&quot;. Instead, if the topology information is stale and needs to be checked or if no suitable server is available, the client will make a single scan of all known servers to try to find a suitable one.</p>
<p>When false, the client will continually scan known servers until a suitable server is found or the &quot;serverSelectionTimeoutMS&quot; is reached.</p>
<p>See &quot;SERVER SELECTION&quot; for more details.</p>
<p>This may be set in a connection string with the &quot;serverSelectionTryOnce&quot; option.</p> <h3>server_selector</h3>
<p>Optional. This takes a function that augments the server selection rules. The function takes as a parameter a list of server descriptions representing the suitable servers for the read or write operation, and returns a list of server descriptions that should still be considered suitable. Most users should rely on the default server selection algorithm and should not need to set this attribute.</p> <h3>socket_check_interval_ms</h3>
<p>If a socket to a server has not been used in this many milliseconds, an &quot;ismaster&quot; command will be issued to check the status of the server before issuing any reads or writes. Must be non-negative.</p>
<p>The default is 5,000 ms.</p>
<p>This may be set in a connection string with the &quot;socketCheckIntervalMS&quot; option.</p> <h3>socket_timeout_ms</h3>
<p>This attribute specifies the amount of time in milliseconds to wait for a reply from the server before issuing a network exception.</p>
<p>The default is 30,000 ms.</p>
<p>If set to a negative value, socket operations will block indefinitely until the server replies or until the operating system TCP/IP stack gives up.</p>
<p>The driver automatically sets the TCP keepalive option when initializing the socket. For keepalive related issues, check the MongoDB documentation for Does TCP keepalive time affect MongoDB Deployments? &lt;https://docs.mongodb.com/v3.2/faq/diagnostics/#does-tcp-keepalive-time-affect-mongodb-deployments&gt;.</p>
<p>A zero value polls the socket for available data and is thus likely to fail except when talking to a local process (and perhaps even then).</p>
<p>This may be set in a connection string with the &quot;socketTimeoutMS&quot; option.</p> <h3>ssl</h3>
<pre>    ssl =&gt; 1
    ssl =&gt; \%ssl_options
</pre>
<p>This tells the driver that you are connecting to an SSL mongodb instance.</p>
<p>You must have IO::Socket::SSL 1.42+ and Net::SSLeay 1.49+ installed for SSL support.</p>
<p>The &quot;ssl&quot; attribute takes either a boolean value or a hash reference of options to pass to IO::Socket::SSL. For example, to set a CA file to validate the server certificate and set a client certificate for the server to validate, you could set the attribute like this:</p>

<pre>    ssl =&gt; {
        SSL_ca_file   =&gt; &quot;/path/to/ca.pem&quot;,
        SSL_cert_file =&gt; &quot;/path/to/client.pem&quot;,
    }
</pre>
<p>If &quot;SSL_ca_file&quot; is not provided, server certificates are verified against a default list of CAs, either Mozilla::CA or an operating-system-specific default CA file. To disable verification, you can use &quot;SSL_verify_mode =&gt; 0x00&quot;.</p>
<p><b>You are strongly encouraged to use your own CA file for increased security</b>.</p>
<p>Server hostnames are also validated against the CN name in the server certificate using &quot;SSL_verifycn_scheme =&gt; 'http'&quot;. You can use the scheme 'none' to disable this check.</p>
<p><b>Disabling certificate or hostname verification is a security risk and is not</b> <b>recommended</b>.</p>
<p>This may be set to the string 'true' or 'false' in a connection string with the &quot;ssl&quot; option, which will enable ssl with default configuration. (See connection string URI for additional TLS configuration options.)</p> <h3>username</h3>
<p>Optional username for this client connection. If this field is set, the client will attempt to authenticate when connecting to servers. Depending on the &quot;auth_mechanism&quot;, the &quot;password&quot; field or other attributes will need to be set for authentication to succeed.</p>
<p>This may be provided in the connection string URI as a &quot;username:password&quot; pair in the leading portion of the authority section before a &quot;@&quot; character. For example, to authenticate as user &quot;mulder&quot; with password &quot;trustno1&quot;:</p>

<pre>    mongodb://mulder:trustno1@localhost
</pre>
<p>If the username or password have a &quot;:&quot; or &quot;@&quot; in it, they must be URL encoded. An empty password still requires a &quot;:&quot; character.</p> <h3>w</h3>
<p>The client <i>write concern</i>.</p>
<ul> <li>0 Unacknowledged. MongoClient will <b>NOT</b> wait for an acknowledgment that the server has received and processed the request. Older documentation may refer to this as &quot;fire-and-forget&quot; mode. This option is not recommended.</li> <li>1 Acknowledged. MongoClient will wait until the primary MongoDB acknowledges the write.</li> <li>2 Replica acknowledged. MongoClient will wait until at least two replicas (primary and one secondary) acknowledge the write. You can set a higher number for more replicas.</li> <li>&quot;all&quot; All replicas acknowledged.</li> <li>&quot;majority&quot; A majority of replicas acknowledged.</li>
</ul>
<p>If not set, the server default is used, which is typically &quot;1&quot;.</p>
<p>In MongoDB v2.0+, you can &quot;tag&quot; replica members. With &quot;tagging&quot; you can specify a custom write concern For more information see Data Center Awareness &lt;http://docs.mongodb.org/manual/data-center-awareness/&gt;</p>
<p>This may be set in a connection string with the &quot;w&quot; option.</p> <h3>wtimeout</h3>
<p>The number of milliseconds an operation should wait for &quot;w&quot; secondaries to replicate it.</p>
<p>Defaults to 1000 (1 second). If you set this to undef, it could block indefinitely (or until socket timeout is reached).</p>
<p>See &quot;w&quot; above for more information.</p>
<p>This may be set in a connection string with the &quot;wTimeoutMS&quot; option.</p> <h2>METHODS</h2> <h3>read_preference</h3>
<p>Returns a MongoDB::ReadPreference object constructed from &quot;read_pref_mode&quot; and &quot;read_pref_tag_sets&quot;</p>
<p><b>The use of </b><b>&quot;read_preference&quot;</b><b> as a mutator has been removed.</b> Read preference is read-only. If you need a different read preference for a database or collection, you can specify that in &quot;get_database&quot; or &quot;get_collection&quot;.</p> <h3>write_concern</h3>
<p>Returns a MongoDB::WriteConcern object constructed from &quot;w&quot;, &quot;write_concern&quot; and &quot;j&quot;.</p> <h3>read_concern</h3>
<p>Returns a MongoDB::ReadConcern object constructed from &quot;read_concern_level&quot;.</p> <h3>topology_type</h3>
<p>Returns an enumerated topology type. If the &quot;replica_set_name&quot; is set, the value will be either 'ReplicaSetWithPrimary' or 'ReplicaSetNoPrimary' (if the primary is down or not yet discovered). Without &quot;replica_set_name&quot;, if there is more than one server in the list of hosts, the type will be 'Sharded'.</p>
<p>With only a single host and no replica set name, the topology type will start as 'Direct' until the server is contacted the first time, after which the type will be 'Sharded' for a mongos or 'Single' for standalone server or direct connection to a replica set member.</p> <h3>connect</h3>
<pre>    $client-&gt;connect;
</pre>
<p>Calling this method is unnecessary, as connections are established automatically as needed. It is kept for backwards compatibility. Calling it will check all servers in the deployment which ensures a connection to any that are available.</p>
<p>See &quot;reconnect&quot; for a method that is useful when using forks or threads.</p> <h3>disconnect</h3>
<pre>    $client-&gt;disconnect;
</pre>
<p>Drops all connections to servers.</p> <h3>reconnect</h3>
<pre>    $client-&gt;reconnect;
</pre>
<p>This method closes all connections to the server, as if &quot;disconnect&quot; were called, and then immediately reconnects. It also clears the session cache. Use this after forking or spawning off a new thread.</p> <h3>topology_status</h3>
<pre>    $client-&gt;topology_status;
    $client-&gt;topology_status( refresh =&gt; 1 );
</pre>
<p>Returns a hash reference with server topology information like this:</p>

<pre>    {
        'topology_type' =&gt; 'ReplicaSetWithPrimary'
        'replica_set_name' =&gt; 'foo',
        'last_scan_time'   =&gt; '1433766895.183241',
        'servers'          =&gt; [
            {
                'address'     =&gt; 'localhost:50003',
                'ewma_rtt_ms' =&gt; '0.223462326',
                'type'        =&gt; 'RSSecondary'
            },
            {
                'address'     =&gt; 'localhost:50437',
                'ewma_rtt_ms' =&gt; '0.268435456',
                'type'        =&gt; 'RSArbiter'
            },
            {
                'address'     =&gt; 'localhost:50829',
                'ewma_rtt_ms' =&gt; '0.737782272',
                'type'        =&gt; 'RSPrimary'
            }
        },
    }
</pre>
<p>If the 'refresh' argument is true, then the topology will be scanned to update server data before returning the hash reference.</p> <h3>start_session</h3>
<pre>    $client-&gt;start_session;
    $client-&gt;start_session( $options );
</pre>
<p>Returns a new MongoDB::ClientSession with the supplied options.</p>
<p>will throw a &quot;MongoDB::ConfigurationError&quot; if sessions are not supported by the connected MongoDB deployment.</p>
<p>the options hash is an optional hash which can have the following keys:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;causalConsistency&quot; - Enable Causally Consistent reads for this session. Defaults to true.</dd>
</dl>
<p>for more information see &quot;options&quot; in MongoDB::ClientSession.</p> <h3>list_databases</h3>
<pre>    # get all information on all databases
    my @dbs = $client-&gt;list_databases;
    # get only the foo databases
    my @foo_dbs = $client-&gt;list_databases({ filter =&gt; { name =&gt; qr/^foo/ } });
</pre>
<p>Lists all databases with information on each database. Supports filtering by any of the output fields under the &quot;filter&quot; argument, such as:</p>
<ul> <li>&quot;name&quot;</li> <li>&quot;sizeOnDisk&quot;</li> <li>&quot;empty&quot;</li> <li>&quot;shards&quot;</li>
</ul> <h3>database_names</h3>
<pre>    my @dbs = $client-&gt;database_names;
    # get only the foo database names
    my @foo_dbs = $client-&gt;database_names({ filter =&gt; { name =&gt; qr/^foo/ } });
</pre>
<p>List of all database names on the MongoDB server. Supports filters in the same way as &quot;list_databases&quot;.</p> <h3>get_database, db</h3>
<pre>    my $database = $client-&gt;get_database('foo');
    my $database = $client-&gt;get_database('foo', $options);
    my $database = $client-&gt;db('foo', $options);
</pre>
<p>Returns a MongoDB::Database instance for the database with the given $name.</p>
<p>It takes an optional hash reference of options that are passed to the MongoDB::Database constructor.</p>
<p>The &quot;db&quot; method is an alias for &quot;get_database&quot;.</p> <h3>get_namespace, ns</h3>
<pre>    my $collection = $client-&gt;get_namespace('test.foo');
    my $collection = $client-&gt;get_namespace('test.foo', $options);
    my $collection = $client-&gt;ns('test.foo', $options);
</pre>
<p>Returns a MongoDB::Collection instance for the given namespace. The namespace has both the database name and the collection name separated with a dot character.</p>
<p>This is a quick way to get a collection object if you don't need the database object separately.</p>
<p>It takes an optional hash reference of options that are passed to the MongoDB::Collection constructor. The intermediate MongoDB::Database object will be created with default options.</p>
<p>The &quot;ns&quot; method is an alias for &quot;get_namespace&quot;.</p> <h3>fsync(\%args)</h3>
<pre>    $client-&gt;fsync();
</pre>
<p>A function that will forces the server to flush all pending writes to the storage layer.</p>
<p>The fsync operation is synchronous by default, to run fsync asynchronously, use the following form:</p>

<pre>    $client-&gt;fsync({async =&gt; 1});
</pre>
<p>The primary use of fsync is to lock the database during backup operations. This will flush all data to the data storage layer and block all write operations until you unlock the database. Note: you can still read while the database is locked.</p>

<pre>    $conn-&gt;fsync({lock =&gt; 1});
</pre> <h3>fsync_unlock</h3>
<pre>    $conn-&gt;fsync_unlock();
</pre>
<p>Unlocks a database server to allow writes and reverses the operation of a $conn-&gt;fsync({lock =&gt; 1}); operation.</p> <h3>watch</h3>
<p>Watches for changes on the cluster.</p>
<p>Perform an aggregation with an implicit initial $changeStream stage and returns a MongoDB::ChangeStream result which can be used to iterate over the changes in the cluster. This functionality is available since MongoDB 4.0.</p>

<pre>    my $stream = $client-&gt;watch();
    my $stream = $client-&gt;watch( \@pipeline );
    my $stream = $client-&gt;watch( \@pipeline, \%options );
    while (1) {
        # This inner loop will only run until no more changes are
        # available.
        while (my $change = $stream-&gt;next) {
            # process $change
        }
    }
</pre>
<p>The returned stream will not block forever waiting for changes. If you want to respond to changes over a longer time use &quot;maxAwaitTimeMS&quot; and regularly call &quot;next&quot; in a loop.</p>
<p>See &quot;watch&quot; in MongoDB::Collection for details on usage and available options.</p> <h2>DEPLOYMENT TOPOLOGY</h2>
<p>MongoDB can operate as a single server or as a distributed system. One or more servers that collectively provide access to a single logical set of MongoDB databases are referred to as a &quot;deployment&quot;.</p>
<p>There are three types of deployments:</p>
<ul> <li>Single server – a stand-alone mongod database</li> <li>Replica set – a set of mongod databases with data replication and fail-over capability</li> <li>Sharded cluster – a distributed deployment that spreads data across one or more shards, each of which can be a replica set. Clients communicate with a mongos process that routes operations to the correct share.</li>
</ul>
<p>The state of a deployment, including its type, which servers are members, the server types of members and the round-trip network latency to members is referred to as the &quot;topology&quot; of the deployment.</p>
<p>To the greatest extent possible, the MongoDB driver abstracts away the details of communicating with different deployment types. It determines the deployment topology through a combination of the connection string, configuration options and direct discovery communicating with servers in the deployment.</p> <h2>CONNECTION STRING URI</h2>
<p>MongoDB uses a pseudo-URI connection string to specify one or more servers to connect to, along with configuration options.</p>
<p>NOTE: any non-printable ASCII characters should be UTF-8 encoded and converted URL-escaped characters.</p>
<p>To connect to more than one database server, provide host or host:port pairs as a comma separated list:</p>

<pre>    mongodb://host1[:port1][,host2[:port2],...[,hostN[:portN]]]
</pre>
<p>This list is referred to as the &quot;seed list&quot;. An arbitrary number of hosts can be specified. If a port is not specified for a given host, it will default to 27017.</p>
<p>If multiple hosts are given in the seed list or discovered by talking to servers in the seed list, they must all be replica set members or must all be mongos servers for a sharded cluster.</p>
<p>A replica set <b>MUST</b> have the &quot;replicaSet&quot; option set to the replica set name.</p>
<p>If there is only single host in the seed list and &quot;replicaSet&quot; is not provided, the deployment is treated as a single server deployment and all reads and writes will be sent to that host.</p>
<p>Providing a replica set member as a single host without the set name is the way to get a &quot;direct connection&quot; for carrying out administrative activities on that server.</p>
<p>The connection string may also have a username and password:</p>

<pre>    mongodb://username:password@host1:port1,host2:port2
</pre>
<p>The username and password must be URL-escaped.</p>
<p>A optional database name for authentication may be given:</p>

<pre>    mongodb://username:password@host1:port1,host2:port2/my_database
</pre>
<p>Finally, connection string options may be given as URI attribute pairs in a query string:</p>

<pre>    mongodb://host1:port1,host2:port2/?ssl=1&amp;wtimeoutMS=1000
    mongodb://username:password@host1:port1,host2:port2/my_database?ssl=1&amp;wtimeoutMS=1000
</pre>
<p>The currently supported connection string options are:</p>
<ul> <li>&quot;appName&quot;</li> <li>&quot;authMechanism&quot;</li> <li>&quot;authMechanismProperties&quot;</li> <li>&quot;authSource&quot;</li> <li>&quot;compressors&quot;</li> <li>&quot;connect&quot;</li> <li>&quot;connectTimeoutMS&quot;</li> <li>&quot;heartbeatFrequencyMS&quot;</li> <li>&quot;journal&quot;</li> <li>&quot;localThresholdMS&quot;</li> <li>&quot;maxStalenessSeconds&quot;</li> <li>&quot;maxTimeMS&quot;</li> <li>&quot;readConcernLevel&quot;</li> <li>&quot;readPreference&quot;</li> <li>&quot;readPreferenceTags&quot;</li> <li>&quot;replicaSet&quot;</li> <li>&quot;retryReads&quot;</li> <li>&quot;retryWrites&quot;</li> <li>&quot;serverSelectionTimeoutMS&quot;</li> <li>&quot;serverSelectionTryOnce&quot;</li> <li>&quot;socketCheckIntervalMS&quot;</li> <li>&quot;socketTimeoutMS&quot;</li> <li>&quot;ssl&quot;</li> <li>&quot;tls&quot; (an alias for &quot;ssl&quot;)</li> <li>&quot;tlsAllowInvalidCertificates&quot;</li> <li>&quot;tlsAllowInvalidHostnames&quot;</li> <li>&quot;tlsCAFile&quot;</li> <li>&quot;tlsCertificateKeyFile&quot;</li> <li>&quot;tlsCertificateKeyFilePassword&quot;</li> <li>&quot;tlsInsecure&quot;</li> <li>&quot;w&quot;</li> <li>&quot;wTimeoutMS&quot;</li> <li>&quot;zlibCompressionLevel&quot;</li>
</ul>
<p><b>NOTE</b>: Options specified in the connection string take precedence over options provided as constructor arguments.</p>
<p>See the official MongoDB documentation on connection strings for more on the URI format and connection string options: &lt;http://docs.mongodb.org/manual/reference/connection-string/&gt;.</p> <h2>SERVER SELECTION</h2>
<p>For a single server deployment or a direct connection to a mongod or mongos, all reads and writes are sent to that server. Any read-preference is ignored.</p>
<p>When connected to a deployment with multiple servers, such as a replica set or sharded cluster, the driver chooses a server for operations based on the type of operation (read or write), application-provided server selector, the types of servers available and a read preference.</p>
<p>For a replica set deployment, writes are sent to the primary (if available) and reads are sent to a server based on the &quot;read_preference&quot; attribute, which defaults to sending reads to the primary. See MongoDB::ReadPreference for more.</p>
<p>For a sharded cluster reads and writes are distributed across mongos servers in the seed list. Any read preference is passed through to the mongos and used by it when executing reads against shards.</p>
<p>If multiple servers can service an operation (e.g. multiple mongos servers, or multiple replica set members), one is chosen by filtering with server selector and then at random from within the &quot;latency window&quot;. The server with the shortest average round-trip time (RTT) is always in the window. Any servers with an average round-trip time less than or equal to the shortest RTT plus the &quot;local_threshold_ms&quot; are also in the latency window.</p>
<p>If a suitable server is not immediately available, what happens next depends on the &quot;server_selection_try_once&quot; option.</p>
<p>If that option is true, a single topology scan will be performed. Afterwards if a suitable server is available, it will be returned; otherwise, an exception is thrown.</p>
<p>If that option is false, the driver will do topology scans repeatedly looking for a suitable server. When more than &quot;server_selection_timeout_ms&quot; milliseconds have elapsed since the start of server selection without a suitable server being found, an exception is thrown.</p>
<p><b>Note</b>: the actual maximum wait time for server selection could be as long &quot;server_selection_timeout_ms&quot; plus the amount of time required to do a topology scan.</p> <h2>SERVER MONITORING AND FAILOVER</h2>
<p>When the client first needs to find a server for a database operation, all servers from the &quot;host&quot; attribute are scanned to determine which servers to monitor. If the deployment is a replica set, additional hosts may be discovered in this process. Invalid hosts are dropped.</p>
<p>After the initial scan, whenever the servers have not been checked in &quot;heartbeat_frequency_ms&quot; milliseconds, the scan will be repeated. This amortizes monitoring time over many of operations. Additionally, if a socket has been idle for a while, it will be checked before being used for an operation.</p>
<p>If a server operation fails because of a &quot;not master&quot; or &quot;node is recovering&quot; error, or if there is a network error or timeout, then the server is flagged as unavailable and exception will be thrown. See MongoDB::Errors for exception types.</p>
<p>If the error is caught and handled, the next operation will rescan all servers immediately to update its view of the topology. The driver can continue to function as long as servers are suitable per &quot;SERVER SELECTION&quot;.</p>
<p>When catching an exception, users must determine whether or not their application should retry an operation based on the specific operation attempted and other use-case-specific considerations. For automating retries despite exceptions, consider using the Try::Tiny::Retry module.</p> <h2>TRANSPORT LAYER SECURITY</h2>
<p><b>Warning</b>: industry best practices, and some regulations, require the use of TLS 1.1 or newer.</p>
<p>Some operating systems or versions may not provide an OpenSSL version new enough to support the latest TLS protocols. If your OpenSSL library version number is less than 1.0.1, then support for TLS 1.1 or newer is not available. Contact your operating system vendor for a solution or upgrade to a newer operating system distribution.</p>
<p>See also the documentation for Net::SSLeay for details on installing and compiling against OpenSSL.</p>
<p>TLS connections in the driver rely on the default settings provided by IO::Socket::SSL, but allow you to pass custom configuration to it. Please read its documentation carefully to see how to control your TLS configuration.</p> <h2>AUTHENTICATION</h2>
<p>The MongoDB server provides several authentication mechanisms, though some are only available in the Enterprise edition.</p>
<p>MongoDB client authentication is controlled via the &quot;auth_mechanism&quot; attribute, which takes one of the following values:</p>
<p><b>NOTE</b>: MONGODB-CR was deprecated with the release of MongoDB 3.6 and is no longer supported by MongoDB 4.0.</p>
<ul> <li>MONGODB-CR -- legacy username-password challenge-response (&lt; 4.0)</li> <li>SCRAM-SHA-1 -- secure username-password challenge-response (3.0+)</li> <li>MONGODB-X509 -- SSL client certificate authentication (2.6+)</li> <li>PLAIN -- LDAP authentication via SASL PLAIN (Enterprise only)</li> <li>GSSAPI -- Kerberos authentication (Enterprise only)</li>
</ul>
<p>The mechanism to use depends on the authentication configuration of the server. See the core documentation on authentication: &lt;http://docs.mongodb.org/manual/core/access-control/&gt;.</p>
<p>Usage information for each mechanism is given below.</p> <h3>MONGODB-CR and SCRAM-SHA-1 (for username/password)</h3>
<p>These mechanisms require a username and password, given either as constructor attributes or in the &quot;host&quot; connection string.</p>
<p>If a username is provided and an authentication mechanism is not specified, the client will use SCRAM-SHA-1 for version 3.0 or later servers and will fall back to MONGODB-CR for older servers.</p>

<pre>    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://mongo.example.com/&quot;,
        username =&gt; &quot;johndoe&quot;,
        password =&gt; &quot;trustno1&quot;,
    );
    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://johndoe:trustno1@mongo.example.com/&quot;,
    );
</pre>
<p>Usernames and passwords will be UTF-8 encoded before use. The password is never sent over the wire -- only a secure digest is used. The SCRAM-SHA-1 mechanism is the Salted Challenge Response Authentication Mechanism defined in RFC 5802 &lt;http://tools.ietf.org/html/rfc5802&gt;.</p>
<p>The default database for authentication is 'admin'. If another database name should be used, specify it with the &quot;db_name&quot; attribute or via the connection string.</p>

<pre>    db_name =&gt; auth_db
    mongodb://johndoe:trustno1@mongo.example.com/auth_db
</pre> <h3>MONGODB-X509 (for SSL client certificate)</h3>
<p>X509 authentication requires SSL support (IO::Socket::SSL), requires that a client certificate be configured in the ssl parameters, and requires specifying the &quot;MONGODB-X509&quot; authentication mechanism.</p>

<pre>    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://sslmongo.example.com/&quot;,
        ssl =&gt; {
            SSL_ca_file   =&gt; &quot;certs/ca.pem&quot;,
            SSL_cert_file =&gt; &quot;certs/client.pem&quot;,
        },
        auth_mechanism =&gt; &quot;MONGODB-X509&quot;,
    );
</pre>
<p><b>Note</b>: Since MongoDB Perl driver v1.8.0, you no longer need to specify a &quot;username&quot; parameter for X509 authentication; the username will be extracted automatically from the certificate.</p> <h3>PLAIN (for LDAP)</h3>
<p>This mechanism requires a username and password, which will be UTF-8 encoded before use. The &quot;auth_mechanism&quot; parameter must be given as a constructor attribute or in the &quot;host&quot; connection string:</p>

<pre>    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://mongo.example.com/&quot;,
        username =&gt; &quot;johndoe&quot;,
        password =&gt; &quot;trustno1&quot;,
        auth_mechanism =&gt; &quot;PLAIN&quot;,
    );
    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; &quot;mongodb://johndoe:trustno1@mongo.example.com/authMechanism=PLAIN&quot;,
    );
</pre> <h3>GSSAPI (for Kerberos)</h3>
<p>Kerberos authentication requires the CPAN module Authen::SASL and a GSSAPI-capable backend.</p>
<p>On Debian systems, Authen::SASL may be available as &quot;libauthen-sasl-perl&quot;; on RHEL systems, it may be available as &quot;perl-Authen-SASL&quot;.</p>
<p>The Authen::SASL::Perl backend comes with Authen::SASL and requires the GSSAPI CPAN module for GSSAPI support. On Debian systems, this may be available as &quot;libgssapi-perl&quot;; on RHEL systems, it may be available as &quot;perl-GSSAPI&quot;.</p>
<p>Installing the GSSAPI module from CPAN rather than an OS package requires &quot;libkrb5&quot; and the &quot;krb5-config&quot; utility (available for Debian/RHEL systems in the &quot;libkrb5-dev&quot; package).</p>
<p>Alternatively, the Authen::SASL::XS or Authen::SASL::Cyrus modules may be used. Both rely on Cyrus &quot;libsasl&quot;. Authen::SASL::XS is preferred, but not yet available as an OS package. Authen::SASL::Cyrus is available on Debian as &quot;libauthen-sasl-cyrus-perl&quot; and on RHEL as &quot;perl-Authen-SASL-Cyrus&quot;.</p>
<p>Installing Authen::SASL::XS or Authen::SASL::Cyrus from CPAN requires &quot;libsasl&quot;. On Debian systems, it is available from &quot;libsasl2-dev&quot;; on RHEL, it is available in &quot;cyrus-sasl-devel&quot;.</p>
<p>To use the GSSAPI mechanism, first run &quot;kinit&quot; to authenticate with the ticket granting service:</p>

<pre>    $ kinit johndoe@EXAMPLE.COM
</pre>
<p>Configure MongoDB::MongoClient with the principal name as the &quot;username&quot; parameter and specify 'GSSAPI' as the &quot;auth_mechanism&quot;:</p>

<pre>    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt; 'mongodb://mongo.example.com',
        username =&gt; 'johndoe@EXAMPLE.COM',
        auth_mechanism =&gt; 'GSSAPI',
    );
</pre>
<p>Both can be specified in the &quot;host&quot; connection string, keeping in mind that the '@' in the principal name must be encoded as &quot;%40&quot;:</p>

<pre>    my $mc = MongoDB::MongoClient-&gt;new(
        host =&gt;
          'mongodb://johndoe%40EXAMPLE.COM@mongo.example.com/?authMechanism=GSSAPI',
    );
</pre>
<p>The default service name is 'mongodb'. It can be changed with the &quot;auth_mechanism_properties&quot; attribute or in the connection string.</p>

<pre>    auth_mechanism_properties =&gt; { SERVICE_NAME =&gt; 'other_service' }
    mongodb://.../?authMechanism=GSSAPI&amp;authMechanismProperties=SERVICE_NAME:other_service
</pre> <h2>THREAD-SAFETY AND FORK-SAFETY</h2>
<p>You <b>MUST</b> call the &quot;reconnect&quot; method on any MongoDB::MongoClient objects after forking or spawning a thread.</p>
<p><b>NOTE</b>: Per threads documentation, use of Perl threads is discouraged by the maintainers of Perl and the MongoDB Perl driver does not test or provide support for use with threads.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
