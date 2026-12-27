---
title: "DBD::Gofer::Transport::Base(3)"
name: "dbd-gofer-transport-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-transport-base/"
description: "DBD::Gofer::Transport::Base – base class for DBD::Gofer client transports"
---

<p>DBD::Gofer::Transport::Base – base class for DBD::Gofer client transports</p> <h2>SYNOPSIS</h2>
<pre><code>  my $remote_dsn = "..."
  DBI-&gt;connect("dbi:Gofer:transport=...;url=...;timeout=...;retry_limit=...;dsn=$remote_dsn",...)</code></pre><p>or, enable by setting the DBI_AUTOPROXY environment variable:</p><pre><code>  export DBI_AUTOPROXY='dbi:Gofer:transport=...;url=...'</code></pre><p>which will force all DBI connections to be made via that Gofer server.</p><h2>DESCRIPTION</h2>
<p>This is the base class for all DBD::Gofer client transports.</p> <h2>ATTRIBUTES</h2>
<p>Gofer transport attributes can be specified either in the attributes parameter of the <b>connect()</b> method call, or in the DSN string. When used in the DSN string, attribute names don't have the &quot;go_&quot; prefix.</p> <h3>go_dsn</h3>
<p>The full DBI DSN that the Gofer server should connect to on your behalf.</p>
<p>When used in the DSN it must be the last element in the DSN string.</p> <h3>go_timeout</h3>
<p>A time limit for sending a request and receiving a response. Some drivers may implement sending and receiving as separate steps, in which case (currently) the timeout applies to each separately.</p>
<p>If a request needs to be resent then the timeout is restarted for each sending of a request and receiving of a response.</p> <h3>go_retry_limit</h3>
<p>The maximum number of times an request may be retried. The default is 2.</p> <h3>go_retry_hook</h3>
<p>This subroutine reference is called, if defined, for each response received where $response-&gt;err is true.</p>
<p>The subroutine is pass three parameters: the request object, the response object, and the transport object.</p>
<p>If it returns an undefined value then the default retry behaviour is used. See &quot;RETRY ON ERROR&quot; below.</p>
<p>If it returns a defined but false value then the request is not resent.</p>
<p>If it returns true value then the request is resent, so long as the number of retries does not exceed &quot;go_retry_limit&quot;.</p> <h2>RETRY ON ERROR</h2>
<p>The default retry on error behaviour is:</p>

<pre> - Retry if the error was due to DBI_GOFER_RANDOM. See L&lt;DBI::Gofer::Execute&gt;.
 - Retry if $request-&gt;is_idempotent returns true. See L&lt;DBI::Gofer::Request&gt;.
</pre>
<p>A retry won't be allowed if the number of previous retries has reached &quot;go_retry_limit&quot;.</p> <h2>TRACING</h2>
<p>Tracing of gofer requests and responses can be enabled by setting the &quot;DBD_GOFER_TRACE&quot; environment variable. A value of 1 gives a reasonably compact summary of each request and response. A value of 2 or more gives a detailed, and voluminous, dump.</p>
<p>The trace is written using DBI-&gt;<b>trace_msg()</b> and so is written to the default DBI trace output, which is usually STDERR.</p> <h2>METHODS</h2>
<p><i>This section is currently far from complete.</i></p> <h3>response_retry_preference</h3>
<pre>  $retry = $transport-&gt;response_retry_preference($request, $response);
</pre>
<p>The response_retry_preference is called by DBD::Gofer when considering if a request should be retried after an error.</p>
<p>Returns true (would like to retry), false (must not retry), undef (no preference).</p>
<p>If a true value is returned in the form of a CODE ref then, if DBD::Gofer does decide to retry the request, it calls the code ref passing $retry_count, $retry_limit. Can be used for logging and/or to implement exponential back-off behaviour. Currently the called code must return using &quot;return;&quot; to allow for future extensions.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2008, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>SEE ALSO</h2>
<p>DBD::Gofer, DBI::Gofer::Request, DBI::Gofer::Response, DBI::Gofer::Execute.</p>
<p>and some example transports:</p>
<p>DBD::Gofer::Transport::stream</p>
<p>DBD::Gofer::Transport::http</p>
<p>DBI::Gofer::Transport::mod_perl</p>
