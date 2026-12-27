---
title: "mongoc_auto_encryption_opts_set_extra(3)"
name: "mongoc_auto_encryption_opts_set_extra"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_extra/"
description: "mongoc_auto_encryption_opts_set_extra"
---

<pre><code>void
mongoc_auto_encryption_opts_set_extra (mongoc_auto_encryption_opts_t *opts,
                                       const bson_t *extra);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>extra</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; of additional options.</li>
</ul><p><b>extra</b> is a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing any of the following optional fields:</p> <ul> <li><b>mongocryptdURI</b> set to a URI to connect to the mongocryptd process (default is &quot;mongodb://localhost:27020&quot;).</li> <li><b>mongocryptdBypassSpawn</b> set to true to prevent the driver from spawning the mongocryptd process (default behavior is to spawn).</li> <li><b>mongocryptdSpawnPath</b> set to a path (with trailing slash) to search for mongocryptd (defaults to empty string and uses default system paths).</li> <li><b>mongocryptdSpawnArgs</b> set to an array of string arguments to pass to <b>mongocryptd</b> when spawning (defaults to <b>[ &quot;--idleShutdownTimeoutSecs=60&quot; ]</b>).</li> <li><b>cryptSharedLibPath</b> - Set a filepath string referring to a <b>crypt_shared</b> library file. Unset by default.</li>
</ul> <ul> <li>If not set (the default), <b>libmongocrypt</b> will attempt to load <b>crypt_shared</b> using the host system's default dynamic-library-search system.</li> <li>If set, the given path should identify the <b>crypt_shared</b> dynamic library file itself, not the directory that contains it.</li> <li>If the given path is a relative path and the first path component is <b>$ORIGIN</b>, the <b>$ORIGIN</b> component will be replaced with the absolute path to the directory containing the <b>libmongocrypt</b> library in use by the application. <p><b>Note:</b></p> </li>
</ul> <p>No other <b>RPATH</b>/<b>RUNPATH</b>-style substitutions are available.</p><ul> <li>If the given path is a relative path, the path will be resolved relative to the working directory of the operating system process.</li> <li>If this option is set and <b>libmongocrypt</b> fails to load <b>crypt_shared</b> from the given filepath, <b>libmongocrypt</b> will fail to initialize and will not attempt to search for <b>crypt_shared</b> in any other locations.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>cryptSharedLibRequired</b> - If set to <b>true</b>, and <b>libmongocrypt</b> fails to load a <b>crypt_shared</b> library, initialization of auto-encryption will fail immediately and will not attempt to spawn <b>mongocryptd</b>. <p>If set to <b>false</b> (the default), <b>cryptSharedLibPath</b> is not set, <i>and</i> <b>libmongocrypt</b> fails to load <b>crypt_shared</b>, then <b>libmongocrypt</b> will proceed without <b>crypt_shared</b> and fall back to using <b>mongocryptd</b>.</p> </dd>
</dl><p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<pre>MongoDB Manual documentation for <b>crypt_shared</b>: Automatic Encryption Shared Library &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/&gt;</pre>

<pre>MongoDB Manual documentation for <b>mongocryptd</b>: Install and Configure mongocryptd &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/mongocryptd/&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
