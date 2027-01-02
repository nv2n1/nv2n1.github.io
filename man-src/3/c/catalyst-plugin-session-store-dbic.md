---
title: "Catalyst::Plugin::Session::Store::DBIC(3)"
name: "catalyst-plugin-session-store-dbic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-store-dbic/"
description: "Catalyst::Plugin::Session::Store::DBIC – Store your sessions via DBIx::Class"
---

<p>Catalyst::Plugin::Session::Store::DBIC – Store your sessions via DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a table in your database for sessions
    CREATE TABLE sessions (
        id           CHAR(72) PRIMARY KEY,
        session_data TEXT,
        expires      INTEGER
    );
    # Create the corresponding table class
    package MyApp::Schema::Session;
    use base qw/DBIx::Class/;
    __PACKAGE__-&gt;load_components(qw/Core/);
    __PACKAGE__-&gt;table('sessions');
    __PACKAGE__-&gt;add_columns(qw/id session_data expires/);
    __PACKAGE__-&gt;set_primary_key('id');
    1;
    # In your application
    use Catalyst qw/Session Session::Store::DBIC Session::State::Cookie/;
    __PACKAGE__-&gt;config(
        # ... other items ...
        'Plugin::Session' =&gt; {
            dbic_class =&gt; 'DBIC::Session',  # Assuming MyApp::Model::DBIC
            expires    =&gt; 3600,
        },
    );
    # Later, in a controller action
    $c-&gt;session-&gt;{foo} = 'bar';</code></pre><h2>DESCRIPTION</h2>
<p>This Catalyst::Plugin::Session storage module saves session data in your database via DBIx::Class. It's actually just a wrapper around Catalyst::Plugin::Session::Store::Delegate; if you need complete control over how your sessions are stored, you probably want to use that instead.</p> <h2>METHODS</h2> <h3>setup_finished</h3>
<p>Hook into the configured session class.</p> <h3>session_store_dbic_class</h3>
<p>Return the DBIx::Class class name to be passed to &quot;$c-&gt;model&quot;. Defaults to &quot;DBIC::Session&quot;.</p> <h3>session_store_dbic_id_field</h3>
<p>Return the configured ID field name. Defaults to &quot;id&quot;.</p> <h3>session_store_dbic_data_field</h3>
<p>Return the configured data field name. Defaults to &quot;session_data&quot;.</p> <h3>session_store_dbic_expires_field</h3>
<p>Return the configured expires field name. Defaults to &quot;expires&quot;.</p> <h3>session_store_model</h3>
<p>Return the model used to find a session.</p> <h3>get_session_store_delegate</h3>
<p>Load the row corresponding to the specified session ID. If none is found, one is automatically created.</p> <h3>session_store_delegate_key_to_accessor</h3>
<p>Match the specified key and operation to the session ID and field name.</p> <h3>delete_session_data</h3>
<p>Delete the specified session from the backend store.</p> <h3>delete_expired_sessions</h3>
<p>Delete all expired sessions.</p> <h2>CONFIGURATION</h2>
<p>The following parameters should be placed in your application configuration under the &quot;Plugin::Session&quot; key.</p> <h3>dbic_class</h3>
<p>(Required) The name of the DBIx::Class that represents a session in the database. It is recommended that you provide only the part after &quot;MyApp::Model&quot;, e.g. &quot;DBIC::Session&quot;.</p>
<p>If you are using Catalyst::Model::DBIC::Schema, the following layout is recommended:</p>
<ul> <li>&quot;MyApp::Schema&quot; - your DBIx::Class::Schema class</li> <li>&quot;MyApp::Schema::Session&quot; - your session table class</li> <li>&quot;MyApp::Model::DBIC&quot; - your Catalyst::Model::DBIC::Schema class</li>
</ul>
<p>This module will then use &quot;$c-&gt;model&quot; to access the appropriate result source from the composed schema matching the &quot;dbic_class&quot; name.</p>
<p>For more information, please see Catalyst::Model::DBIC::Schema.</p> <h3>expires</h3>
<p>Number of seconds for which sessions are active.</p>
<p>Note that no automatic cleanup is done on your session data. To delete expired sessions, you can use the &quot;delete_expired_sessions&quot; method with Catalyst::Plugin::Scheduler.</p> <h3>id_field</h3>
<p>The name of the field on your sessions table which stores the session ID. Defaults to &quot;id&quot;.</p> <h3>data_field</h3>
<p>The name of the field on your sessions table which stores session data. Defaults to &quot;session_data&quot; for compatibility with Catalyst::Plugin::Session::Store::DBI.</p> <h3>expires_field</h3>
<p>The name of the field on your sessions table which stores the expiration time of the session. Defaults to &quot;expires&quot;.</p> <h2>SCHEMA</h2>
<p>Your sessions table should contain the following columns:</p>

<pre>    id           CHAR(72) PRIMARY KEY
    session_data TEXT
    expires      INTEGER
</pre>
<p>The &quot;id&quot; column should probably be 72 characters. It needs to handle the longest string that can be returned by &quot;generate_session_id&quot; in Catalyst::Plugin::Session, plus another eight characters for internal use. This is less than 72 characters when SHA-1 or MD5 is used, but SHA-256 will need all 72 characters.</p>
<p>The &quot;session_data&quot; column should be a long text field. Session data is encoded using MIME::Base64 before being stored in the database.</p>
<p>Note that MySQL &quot;TEXT&quot; fields only store 64 kB, so if your session data will exceed that size you'll want to use &quot;MEDIUMTEXT&quot;, &quot;MEDIUMBLOB&quot;, or larger. If you configure your DBIx::Class::ResultSource to include the size of the column, you will receive warnings for this problem:</p>

<pre>    This session requires 1180 bytes of storage, but your database
    column 'session_data' can only store 200 bytes. Storing this
    session may not be reliable; increase the size of your data field
</pre>
<p>See &quot;add_columns&quot; in DBIx::Class::ResultSource for more information.</p>
<p>The &quot;expires&quot; column stores the future expiration time of the session. This may be null for per-user and flash sessions.</p>
<p>Note that you can change the column names using the &quot;id_field&quot;, &quot;data_field&quot;, and &quot;expires_field&quot; configuration parameters. However, the column types must match the above.</p> <h2>AUTHOR</h2>
<p>Daniel Westermann-Clark &lt;danieltwc@cpan.org&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>Andy Grundman, for Catalyst::Plugin::Session::Store::DBI</li> <li>David Kamholz, for most of the testing code (from <br/> Catalyst::Plugin::Authentication::Store::DBIC)</li> <li>Yuval Kogman, for assistance in converting to <br/> Catalyst::Plugin::Session::Store::Delegate</li> <li>Jay Hannah, for tests and warning when session size <br/> exceeds DBIx::Class storage size.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 - 2009 the Catalyst::Plugin::Session::Store::DBIC &quot;AUTHOR&quot; as listed above.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
