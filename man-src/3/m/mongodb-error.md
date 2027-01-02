---
title: "MongoDB::Error(3)"
name: "mongodb-error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-error/"
description: "MongoDB::Error – MongoDB Driver Error classes"
---

<p>MongoDB::Error – MongoDB Driver Error classes</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use MongoDB::Error;
    MongoDB::Error-&gt;throw("a generic error");
    MongoDB::DatabaseError-&gt;throw(
        message =&gt; $string,
        result =&gt; $hashref,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class defines a hierarchy of exception objects.</p> <h2>USAGE</h2>
<p>Unless otherwise explicitly documented, all driver methods throw exceptions if an error occurs.</p>
<p>To catch and handle errors, the Try::Tiny and Safe::Isa modules are recommended:</p>

<pre>    use Try::Tiny;
    use Safe::Isa; # provides $_isa
    try {
        $coll-&gt;insert( $doc )
    }
    catch {
        if ( $_-&gt;$_isa(&quot;MongoDB::DuplicateKeyError&quot; ) ) {
            ...
        }
        else {
            ...
        }
    };
</pre>
<p>To retry failures automatically, consider using Try::Tiny::Retry.</p> <h2>EXCEPTION HIERARCHY</h2>
<pre>    MongoDB::Error
        |
        |-&gt;MongoDB::AuthError
        |
        |-&gt;MongoDB::ConnectionError
        |   |
        |   |-&gt;MongoDB::HandshakeError
        |   |
        |   |-&gt;MongoDB::NetworkError
        |
        |-&gt;MongoDB::ConfigurationError
        |
        |-&gt;MongoDB::DatabaseError
        |   |
        |   |-&gt;MongoDB::CursorNotFoundError
        |   |
        |   |-&gt;MongoDB::DuplicateKeyError
        |   |
        |   |-&gt;MongoDB::NotMasterError
        |   |
        |   |-&gt;MongoDB::WriteError
        |   |
        |   |-&gt;MongoDB::WriteConcernError
        |
        |-&gt;MongoDB::DecodingError
        |
        |-&gt;MongoDB::DocumentError
        |
        |-&gt;MongoDB::GridFSError
        |
        |-&gt;MongoDB::InternalError
        |
        |-&gt;MongoDB::InvalidOperationError
        |
        |-&gt;MongoDB::ProtocolError
        |
        |-&gt;MongoDB::SelectionError
        |
        |-&gt;MongoDB::TimeoutError
        |   |
        |   |-&gt;MongoDB::ExecutionTimeout
        |   |
        |   |-&gt;MongoDB::NetworkTimeout
        |
        |-&gt;MongoDB::UsageError
</pre>
<p>All classes inherit from &quot;MongoDB::Error&quot;.</p>
<p>All error classes have the attribute:</p>
<dl> 
<dt>•</dt> 
<dd>message — a text representation of the error</dd>
</dl> <h3>MongoDB::AuthError</h3>
<p>This error indicates a problem with authentication, either in the underlying mechanism or a problem authenticating with the server.</p> <h3>MongoDB::ConnectionError</h3>
<p>Errors related to network connections.</p>
<p><i>MongoDB::HandshakeError</i></p>
<p>This error is thrown when a connection has been made, but SSL or authentication handshakes fail.</p>
<p><i>MongoDB::NetworkError</i></p>
<p>This error is thrown when a socket error occurs, when the wrong number of bytes are read, or other wire-related errors occur.</p> <h3>MongoDB::ConfigurationError</h3>
<p>This error is thrown when there is a configuration error between the MongoDB deployment and the configuration of the client, such as when trying to use explicit sessions on a MongoDB &lt; 3.6</p> <h3>MongoDB::CursorNotFoundError</h3>
<p>This error indicates that a cursor timed out on a server.</p> <h3>MongoDB::DatabaseError</h3>
<p>Errors related to database operations. Specifically, when an error of this type occurs, the driver has received an error condition from the server.</p>
<p>Attributes include:</p>
<ul> <li>result — response from a database command; this must implement the &quot;last_errmsg&quot; method</li> <li>code — numeric error code; see &quot;ERROR CODES&quot;; if no code was provided by the database, the &quot;UNKNOWN_ERROR&quot; code will be substituted instead</li>
</ul>
<p><i>MongoDB::DuplicateKeyError</i></p>
<p>This error indicates that a write attempted to create a document with a duplicate key in a collection with a unique index. The &quot;result&quot; attribute is a result object.</p>
<p><i>MongoDB::NotMasterError</i></p>
<p>This error indicates that a write or other state-modifying operation was attempted on a server that was not a primary. The &quot;result&quot; attribute is a MongoDB::CommandResult object.</p>
<p><i>MongoDB::WriteError</i></p>
<p>Errors indicating failure of a write command. The &quot;result&quot; attribute is a result object.</p>
<p><i>MongoDB::WriteConcernError</i></p>
<p>Errors indicating failure of a write concern. The &quot;result&quot; attribute is a result object.</p> <h3>MongoDB::DecodingError</h3>
<p>This error indicates a problem during BSON decoding; it wraps the error provided by the underlying BSON encoder. Note: Encoding errors will be thrown as a &quot;MongoDB::DocumentError&quot;.</p> <h3>MongoDB::DocumentError</h3>
<p>This error indicates a problem with a document to be inserted or replaced into the database, or used as an update document.</p>
<p>Attributes include:</p>
<dl> 
<dt>•</dt> 
<dd>document — the document that caused the error</dd>
</dl> <h3>MongoDB::GridFSError</h3>
<p>Errors related to GridFS operations, such a corrupted file.</p> <h3>MongoDB::InternalError</h3>
<p>Errors that indicate problems in the driver itself, typically when something unexpected is detected. These should be reported as potential bugs.</p> <h3>MongoDB::ProtocolError</h3>
<p>Errors related to the MongoDB wire protocol, typically problems parsing a database response packet.</p> <h3>MongoDB::SelectionError</h3>
<p>When server selection fails for a given operation, this is thrown. For example, attempting a write when no primary is available or reading with a specific mode and tag set and no servers match.</p> <h3>MongoDB::TimeoutError</h3>
<p>These errors indicate a user-specified timeout has been exceeded.</p>
<p><i>MongoDB::ExecutionTimeout</i></p>
<p>This error is thrown when a query or command fails because &quot;max_time_ms&quot; has been reached. The &quot;result&quot; attribute is a MongoDB::CommandResult object.</p>
<p><i>MongoDB::NetworkTimeout</i></p>
<p>This error is thrown when a network operation exceeds a timeout, typically &quot;connect_timeout_ms&quot; or &quot;socket_timeout_ms&quot;.</p> <h3>MongoDB::UsageError</h3>
<p>Indicates invalid arguments or configuration options. Not all usage errors will throw this — only ones originating directly from the MongoDB::* library files. Some type and usage errors will originate from the Type::Tiny library if the objects are used incorrectly.</p>
<p>Also used to indicate usage errors for transaction commands.</p> <h2>ERROR CODES</h2>
<p>The following error code constants are automatically exported by this module.</p>

<pre>        BAD_VALUE                 =&gt; 2,
        UNKNOWN_ERROR             =&gt; 8,
        NAMESPACE_NOT_FOUND       =&gt; 26,
        EXCEEDED_TIME_LIMIT       =&gt; 50,
        COMMAND_NOT_FOUND         =&gt; 59,
        WRITE_CONCERN_ERROR       =&gt; 64,
        NOT_MASTER                =&gt; 10107,
        DUPLICATE_KEY             =&gt; 11000,
        DUPLICATE_KEY_UPDATE      =&gt; 11001, # legacy before 2.6
        DUPLICATE_KEY_CAPPED      =&gt; 12582, # legacy before 2.6
        UNRECOGNIZED_COMMAND      =&gt; 13390, # mongos error before 2.4
        NOT_MASTER_NO_SLAVE_OK    =&gt; 13435,
        NOT_MASTER_OR_SECONDARY   =&gt; 13436,
        CANT_OPEN_DB_IN_READ_LOCK =&gt; 15927,
</pre>
<p>This is a very, very small subset of error codes possible from the server, but covers some of the more common ones seen by drivers.</p>
<p><b>Note</b>:</p>
<ul> <li>Only &quot;MongoDB::DatabaseError&quot; objects have a &quot;code&quot; attribute.</li> <li>The database uses multiple write concern error codes. The driver maps them all to WRITE_CONCERN_ERROR for consistency and convenience.</li>
</ul> <h2>ERROR LABELS</h2>
<p>From MongoDB 4.0 onwards, errors may contain an error labels field. This field is populated for extra information from either the server or the driver, depending on the error.</p>
<p>Known error labels include (but are not limited to):</p>
<ul> <li>&quot;TransientTransactionError&quot; - added when network errors are encountered inside a transaction.</li> <li>&quot;UnknownTransactionCommitResult&quot; - added when a transaction commit may not have been able to satisfy the provided write concern.</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
