---
title: "DBD::FirebirdEmbedded(3)"
name: "dbd-firebirdembedded"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-firebirdembedded/"
description: "DBD::FirebirdEmbedded – embedded Firebird server (and client)"
---

<p>DBD::FirebirdEmbedded – embedded Firebird server (and client)</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  $dbh = DBI-&gt;connect("dbi:FirebirdEmbedded:db=$dbname", undef, undef);
  # See the DBI module documentation for full details</code></pre><h2>DESCRIPTION</h2>
<p><b>DBD::FirebirdEmbedded</b> is a variant of DBD::Firebird, linked with the Firebird embedded library, <i>libfbembed</i>. In addition to the ability to work with remote Firebird servers (which DBD::FirebirdEmbedded has, being linked with the Firebird client library, <i>libfbclient</i>), DBD::FirebirdEmbedded can be used to work with Firebird databases without the need of a dedicated Firebird server.</p>
<p>The following things should be set up first:</p>
<dl> 
<dt>Username/password</dt> 
<dd>These should be unset. Both in the &quot;DBI-&gt;connection(...)&quot; call and in the environment (&quot;ISC_USER&quot;, &quot;ISC_PASSWORD&quot;, &quot;DBI_USER&quot;, &quot;DBI_PASSWORD&quot; variables).</dd> 
<dt>Firebird lock directory</dt> 
<dd>The &quot;FIREBIRD_LOCK&quot; environment variable should be set to some place where the process can write. Note that if you plan for several processes to access the database file directly, they all should have &quot;FIREBIRD_LOCK&quot; set to the same directory, or else database corruption will occur.</dd> 
<dt>No &quot;host&quot; in the DSN</dt> 
<dd>Obviously, do not set any host when calling &quot;DBI-&gt;connection(...)&quot;, not even &quot;localhost&quot;.</dd> 
<dt>Permissions to read/write the database</dt> 
<dd>Obviously, the process needs to be able to read/write the database file.</dd>
</dl> <h2>COMPARISON WITH DBD::FIREBIRD</h2>
<p>DBD::FirebirdEmbedded provides exactly the same functionality as the Firebird server of the same version as the <i>libfbembed</i> library. It still can work with remote datases, in which case the use is exactly the same (DSN, environment) as with the regular DBD::Firebird.</p> <h3>Pros</h3>
<dl> 
<dt>Standalone work with Firebird databases</dt> 
<dd>No need to setup/administer a Firebird server. All the server functionality is available via the <i>libfbembed</i> library. Shared access to databases is still possible (but read &quot;Firebird lock directory&quot; above).</dd> 
<dt>No network latency</dt> 
<dd>Working directly with the database file eliminates possible network delays (even if the server is on the local host).</dd>
</dl> <h3>Cons</h3>
<dl> 
<dt>Memory footprint</dt> 
<dd>The <i>libfbembed</i> library contains a fully functional Firebird server and is therefore bigger than the ordinary client library, <i>libfbclient</i>.</dd> 
<dt>Setup complexity</dt> 
<dd>It is very important to make sure that all processes that access a given database use the same lock directory. See &quot;Firebird lock directory&quot; above.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>DBD::Firebird</dt> 

</dl>
