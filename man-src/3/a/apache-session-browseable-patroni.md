---
title: "Apache::Session::Browseable::Patroni(3)"
name: "apache-session-browseable-patroni"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-patroni/"
description: "Apache::Session::Browseable::Patroni – PostgreSQL/Patroni cluster support for Apache::Session::Browseable::PgJSON"
---

<p>Apache::Session::Browseable::Patroni – PostgreSQL/Patroni cluster support for Apache::Session::Browseable::PgJSON</p> <h2>SYNOPSIS</h2>
<pre><code>  CREATE UNLOGGED TABLE sessions (
      id varchar(64) not null primary key,
      a_session jsonb,
  );</code></pre><p>Optionally, add indexes on some fields. Example for Lemonldap::NG:</p><pre><code>  CREATE INDEX uid1 ON sessions USING BTREE ( (a_session -&gt;&gt; '_whatToTrace') );
  CREATE INDEX  s1  ON sessions ( (a_session -&gt;&gt; '_session_kind') );
  CREATE INDEX  u1  ON sessions ( ( cast(a_session -&gt;&gt; '_utime' AS bigint) ) );
  CREATE INDEX ip1  ON sessions USING BTREE ( (a_session -&gt;&gt; 'ipAddr') );</code></pre><p>Use it with Perl:</p><pre><code>  use Apache::Session::Browseable::Patroni;
  my $args = {
       DataSource =&gt; 'dbi:Pg:dbname=sessions',
       UserName   =&gt; $db_user,
       Password   =&gt; $db_pass,
       Commit     =&gt; 1,
       # List Patroni API endpoints (comma or space separated)
       # Put preferred (local) endpoints first
       PatroniUrl =&gt; 'http://1.2.3.4:8008/cluster, http://2.3.4.5:8008/cluster',
       # Optional parameters with defaults:
       # PatroniTimeout             =&gt; 3,   # API request timeout in seconds
       # PatroniCacheTTL            =&gt; 60,  # Leader cache TTL in seconds
       # PatroniCircuitBreakerDelay =&gt; 30,  # Delay before retrying failed API
       # SSL options (verification enabled by default):
       # PatroniVerifySSL           =&gt; 1,   # Verify SSL certificates (default: 1)
       # PatroniSSLCAFile           =&gt; '/path/to/ca.pem',  # Custom CA file
       # PatroniSSLCAPath           =&gt; '/path/to/certs/',  # Custom CA directory
  };
  # Use it like L&lt;Apache::Session::Browseable::PgJSON&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>Apache::Session::Browseable::Patroni implements it for PostgreSQL databases using &quot;json&quot; or &quot;jsonb&quot; type to be able to browse sessions and is able to dial directly with Patroni API to find the master node of PostgreSQL cluster in case of error.</p> <h3>Resilience features</h3>
<ul> <li><b>Circuit breaker</b>: Avoids hammering the Patroni API when it's failing. After a failure, the API won't be queried again for &quot;PatroniCircuitBreakerDelay&quot; seconds (default: 30).</li> <li><b>Leader caching</b>: The discovered leader is cached for &quot;PatroniCacheTTL&quot; seconds (default: 60). This cache is used as fallback when the API is unavailable.</li> <li><b>Split-brain detection</b>: Refuses to use a cluster that reports multiple leaders.</li> <li><b>Leader health check</b>: Verifies that the leader is in &quot;running&quot; state before using it.</li> <li><b>Multi-source support</b>: Each DataSource maintains its own independent cache, allowing multiple Patroni clusters to be used simultaneously.</li>
</ul> <h3>SSL/TLS Configuration</h3>
<p>By default, SSL certificate verification is <b>enabled</b> when connecting to HTTPS Patroni endpoints. This protects against man-in-the-middle attacks.</p>
<p>Available SSL options:</p>
<ul> <li>&quot;PatroniVerifySSL&quot; (default: 1) <p>Set to 0 to disable SSL certificate verification. <b>Warning</b>: This makes HTTPS connections vulnerable to MITM attacks. Only use in development or when you have other network-level protections.</p>  <pre>  PatroniVerifySSL =&gt; 0,  # INSECURE - disable SSL verification
    </pre> </li> <li>&quot;PatroniSSLCAFile&quot; <p>Path to a custom CA certificate file (PEM format) for verifying the Patroni API server certificate.</p>  <pre>  PatroniSSLCAFile =&gt; '/etc/ssl/certs/patroni-ca.pem',
    </pre> </li> <li>&quot;PatroniSSLCAPath&quot; <p>Path to a directory containing CA certificates for verification.</p>  <pre>  PatroniSSLCAPath =&gt; '/etc/ssl/certs/',
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org&gt;, Apache::Session::Browseable::PgJSON</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
