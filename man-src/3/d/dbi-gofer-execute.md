---
title: "DBI::Gofer::Execute(3)"
name: "dbi-gofer-execute"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-gofer-execute/"
description: "DBI::Gofer::Execute – Executes Gofer requests and returns Gofer responses"
---

<p>DBI::Gofer::Execute – Executes Gofer requests and returns Gofer responses</p> <h2>SYNOPSIS</h2>
<pre><code>  $executor = DBI::Gofer::Execute-&gt;new( { ...config... });
  $response = $executor-&gt;execute_request( $request );</code></pre><h2>DESCRIPTION</h2>
<p>Accepts a DBI::Gofer::Request object, executes the requested DBI method calls, and returns a DBI::Gofer::Response object.</p>
<p>Any error, including any internal 'fatal' errors are caught and converted into a DBI::Gofer::Response object.</p>
<p>This module is usually invoked by a 'server-side' Gofer transport module. They usually have names in the &quot;&quot;DBI::Gofer::Transport::*&quot;&quot; namespace. Examples include: DBI::Gofer::Transport::stream and DBI::Gofer::Transport::mod_perl.</p> <h2>CONFIGURATION</h2> <h3>check_request_sub</h3>
<p>If defined, it must be a reference to a subroutine that will 'check' the request. It is passed the request object and the executor as its only arguments.</p>
<p>The subroutine can either return the original request object or die with a suitable error message (which will be turned into a Gofer response).</p>
<p>It can also construct and return a new request that should be executed instead of the original request.</p> <h3>check_response_sub</h3>
<p>If defined, it must be a reference to a subroutine that will 'check' the response. It is passed the response object, the executor, and the request object. The sub may alter the response object and return undef, or return a new response object.</p>
<p>This mechanism can be used to, for example, terminate the service if specific database errors are seen.</p> <h3>forced_connect_dsn</h3>
<p>If set, this DSN is always used instead of the one in the request.</p> <h3>default_connect_dsn</h3>
<p>If set, this DSN is used if &quot;forced_connect_dsn&quot; is not set and the request does not contain a DSN itself.</p> <h3>forced_connect_attributes</h3>
<p>A reference to a hash of <b>connect()</b> attributes. Individual attributes in &quot;forced_connect_attributes&quot; will take precedence over corresponding attributes in the request.</p> <h3>default_connect_attributes</h3>
<p>A reference to a hash of <b>connect()</b> attributes. Individual attributes in the request take precedence over corresponding attributes in &quot;default_connect_attributes&quot;.</p> <h3>max_cached_dbh_per_drh</h3>
<p>If set, the loaded drivers will be checked to ensure they don't have more than this number of cached connections. There is no default value. This limit is not enforced for every request.</p> <h3>max_cached_sth_per_dbh</h3>
<p>If set, all the cached statement handles will be cleared once the number of cached statement handles rises above this limit. The default is 1000.</p> <h3>forced_single_resultset</h3>
<p>If true, then only the first result set will be fetched and returned in the response.</p> <h3>forced_response_attributes</h3>
<p>A reference to a data structure that can specify extra attributes to be returned in responses.</p>

<pre>  forced_response_attributes =&gt; {
      DriverName =&gt; {
          dbh =&gt; [ qw(dbh_attrib_name) ],
          sth =&gt; [ qw(sth_attrib_name) ],
      },
  },
</pre>
<p>This can be useful in cases where the driver has not implemented the <b>private_attribute_info()</b> method and DBI::Gofer::Execute's own fallback list of private attributes doesn't include the driver or attributes you need.</p> <h3>track_recent</h3>
<p>If set, specifies the number of recent requests and responses that should be kept by the <b>update_stats()</b> method for diagnostics. See DBI::Gofer::Transport::mod_perl.</p>
<p>Note that this setting can significantly increase memory use. Use with caution.</p> <h3>forced_gofer_random</h3>
<p>Enable forced random failures and/or delays for testing. See &quot;DBI_GOFER_RANDOM&quot; below.</p> <h2>DRIVER-SPECIFIC ISSUES</h2>
<p>Gofer needs to know about any driver-private attributes that should have their values sent back to the client.</p>
<p>If the driver doesn't support <b>private_attribute_info()</b> method, and very few do, then the module falls back to using some hard-coded details, if available, for the driver being used. Currently hard-coded details are available for the mysql, Pg, Sybase, and SQLite drivers.</p> <h2>TESTING</h2>
<p>DBD::Gofer, DBD::Execute and related packages are well tested by executing the DBI test suite with DBI_AUTOPROXY configured to route all DBI calls via DBD::Gofer.</p>
<p>Because Gofer includes timeout and 'retry on error' mechanisms there is a need for some way to trigger delays and/or errors. This can be done via the &quot;forced_gofer_random&quot; configuration item, or else the DBI_GOFER_RANDOM environment variable.</p> <h3>DBI_GOFER_RANDOM</h3>
<p>The value of the &quot;forced_gofer_random&quot; configuration item (or else the DBI_GOFER_RANDOM environment variable) is treated as a series of tokens separated by commas.</p>
<p>The tokens can be one of three types:</p>
<dl> 
<dt>fail=R%</dt> 
<dd>Set the current failure rate to R where R is a percentage. The value R can be floating point, e.g., &quot;fail=0.05%&quot;. Negative values for R have special meaning, see below.</dd> 
<dt>err=N</dt> 
<dd>Sets the current failure err value to N (instead of the DBI's default 'standard err value' of 2000000000). This is useful when you want to simulate a specific error.</dd> 
<dt>delayN=R%</dt> 
<dd>Set the current random delay rate to R where R is a percentage, and set the current delay duration to N seconds. The values of R and N can be floating point, e.g., &quot;delay0.5=0.2%&quot;. Negative values for R have special meaning, see below. <p>If R is an odd number (R % 2 == 1) then a message is logged via <b>warn()</b> which will be returned to, and echoed at, the client.</p> </dd> 
<dt>methodname</dt> 
<dd>Applies the current fail, err, and delay values to the named method. If neither a fail nor delay have been set yet then a warning is generated.</dd>
</dl>
<p>For example:</p>

<pre>  $executor = DBI::Gofer::Execute-&gt;new( {
    forced_gofer_random =&gt; &quot;fail=0.01%,do,delay60=1%,execute&quot;,
  });
</pre>
<p>will cause the <b>do()</b> method to fail for 0.01% of calls, and the <b>execute()</b> method to fail 0.01% of calls and be delayed by 60 seconds on 1% of calls.</p>
<p>If the percentage value (&quot;R&quot;) is negative then instead of the failures being triggered randomly (via the <b>rand()</b> function) they are triggered via a sequence number. In other words &quot;&quot;fail=-20%&quot;&quot; will mean every fifth call will fail. Each method has a distinct sequence number.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
