---
title: "Monitoring::Livestatus(3)"
name: "monitoring-livestatus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-livestatus/"
description: "Monitoring::Livestatus – Perl API for check_mk livestatus to access runtime data from Nagios and Icinga"
---

<p>Monitoring::Livestatus – Perl API for check_mk livestatus to access runtime data from Nagios and Icinga</p> <h2>SYNOPSIS</h2>
<pre><code>    use Monitoring::Livestatus;
    my $ml = Monitoring::Livestatus-&gt;new(
      socket =&gt; '/var/lib/livestatus/livestatus.sock'
    );
    my $hosts = $ml-&gt;selectall_arrayref("GET hosts");</code></pre><h2>DESCRIPTION</h2>
<p>This module connects via socket/tcp to the livestatus addon for Naemon, Nagios, Icinga and Shinken. You first have to install and activate the livestatus addon in your monitoring installation.</p> <h2>CONSTRUCTOR</h2> <h3>new ( [ARGS] )</h3>
<p>Creates an &quot;Monitoring::Livestatus&quot; object. &quot;new&quot; takes at least the socketpath. Arguments are in key-value pairs.</p>
<dl> 
<dt>socket</dt> 
<dd>path to the UNIX socket of check_mk livestatus</dd> 
<dt>server</dt> 
<dd>server address when using a TCP connection</dd> 
<dt>peer</dt> 
<dd>alternative way to set socket or server, if value contains ':' server is used, else socket</dd> 
<dt>name</dt> 
<dd>human readable name for this connection, defaults to the the socket/server address</dd> 
<dt>verbose</dt> 
<dd>verbose mode</dd> 
<dt>line_separator</dt> 
<dd>ascii code of the line separator, defaults to 10, (newline)</dd> 
<dt>column_separator</dt> 
<dd>ascii code of the column separator, defaults to 0 (null byte)</dd> 
<dt>list_separator</dt> 
<dd>ascii code of the list separator, defaults to 44 (comma)</dd> 
<dt>host_service_separator</dt> 
<dd>ascii code of the host/service separator, defaults to 124 (pipe)</dd> 
<dt>keepalive</dt> 
<dd>enable keepalive. Default is off</dd> 
<dt>errors_are_fatal</dt> 
<dd>errors will die with an error message. Default: on</dd> 
<dt>warnings</dt> 
<dd>show warnings currently only querys without Columns: Header will result in a warning</dd> 
<dt>timeout</dt> 
<dd>set a general timeout. Used for connect and querys, no default</dd> 
<dt>query_timeout</dt> 
<dd>set a query timeout. Used for retrieving querys, Default 60sec</dd> 
<dt>connect_timeout</dt> 
<dd>set a connect timeout. Used for initial connections, default 5sec</dd>
</dl>
<p>If the constructor is only passed a single argument, it is assumed to be a the &quot;peer&quot; specification. Use either socker OR server.</p> <h2>METHODS</h2> <h3>do</h3>
<pre> do($statement)
 do($statement, %opts)
</pre>
<p>Send a single statement without fetching the result. Always returns true.</p> <h3>selectall_arrayref</h3>
<pre> selectall_arrayref($statement)
 selectall_arrayref($statement, %opts)
 selectall_arrayref($statement, %opts, $limit )
</pre>
<p>Sends a query and returns an array reference of arrays</p>

<pre>    my $arr_refs = $ml-&gt;selectall_arrayref(&quot;GET hosts&quot;);
</pre>
<p>to get an array of hash references do something like</p>

<pre>    my $hash_refs = $ml-&gt;selectall_arrayref(
      &quot;GET hosts&quot;, { Slice =&gt; {} }
    );
</pre>
<p>to get an array of hash references from the first 2 returned rows only</p>

<pre>    my $hash_refs = $ml-&gt;selectall_arrayref(
      &quot;GET hosts&quot;, { Slice =&gt; {} }, 2
    );
</pre>
<p>you may use limit to limit the result to this number of rows</p>
<p>column aliases can be defined with a rename hash</p>

<pre>    my $hash_refs = $ml-&gt;selectall_arrayref(
      &quot;GET hosts&quot;, {
        Slice =&gt; {},
        rename =&gt; {
          'name' =&gt; 'host_name'
        }
      }
    );
</pre> <h3>selectall_hashref</h3>
<pre> selectall_hashref($statement, $key_field)
 selectall_hashref($statement, $key_field, %opts)
</pre>
<p>Sends a query and returns a hashref with the given key</p>

<pre>    my $hashrefs = $ml-&gt;selectall_hashref(&quot;GET hosts&quot;, &quot;name&quot;);
</pre> <h3>selectcol_arrayref</h3>
<pre> selectcol_arrayref($statement)
 selectcol_arrayref($statement, %opt )
</pre>
<p>Sends a query an returns an arrayref for the first columns</p>

<pre>    my $array_ref = $ml-&gt;selectcol_arrayref(&quot;GET hosts\nColumns: name&quot;);
    $VAR1 = [
              'localhost',
              'gateway',
            ];
</pre>
<p>returns an empty array if nothing was found</p>
<p>to get a different column use this</p>

<pre>    my $array_ref = $ml-&gt;selectcol_arrayref(
       &quot;GET hosts\nColumns: name contacts&quot;,
       { Columns =&gt; [2] }
    );
 you can link 2 columns in a hash result set
    my %hash = @{
      $ml-&gt;selectcol_arrayref(
        &quot;GET hosts\nColumns: name contacts&quot;,
        { Columns =&gt; [1,2] }
      )
    };
</pre>
<p>produces a hash with host the contact assosiation</p>

<pre>    $VAR1 = {
              'localhost' =&gt; 'user1',
              'gateway'   =&gt; 'user2'
            };
</pre> <h3>selectrow_array</h3>
<pre> selectrow_array($statement)
 selectrow_array($statement, %opts)
</pre>
<p>Sends a query and returns an array for the first row</p>

<pre>    my @array = $ml-&gt;selectrow_array(&quot;GET hosts&quot;);
</pre>
<p>returns undef if nothing was found</p> <h3>selectrow_arrayref</h3>
<pre> selectrow_arrayref($statement)
 selectrow_arrayref($statement, %opts)
</pre>
<p>Sends a query and returns an array reference for the first row</p>

<pre>    my $arrayref = $ml-&gt;selectrow_arrayref(&quot;GET hosts&quot;);
</pre>
<p>returns undef if nothing was found</p> <h3>selectrow_hashref</h3>
<pre> selectrow_hashref($statement)
 selectrow_hashref($statement, %opt)
</pre>
<p>Sends a query and returns a hash reference for the first row</p>

<pre>    my $hashref = $ml-&gt;selectrow_hashref(&quot;GET hosts&quot;);
</pre>
<p>returns undef if nothing was found</p> <h3>selectscalar_value</h3>
<pre> selectscalar_value($statement)
 selectscalar_value($statement, %opt)
</pre>
<p>Sends a query and returns a single scalar</p>

<pre>    my $count = $ml-&gt;selectscalar_value(&quot;GET hosts\nStats: state = 0&quot;);
</pre>
<p>returns undef if nothing was found</p> <h3>errors_are_fatal</h3>
<pre> errors_are_fatal()
 errors_are_fatal($value)
</pre>
<p>Enable or disable fatal errors. When enabled the module will confess on any error.</p>
<p>returns the current setting if called without new value</p> <h3>warnings</h3>
<pre> warnings()
 warnings($value)
</pre>
<p>Enable or disable warnings. When enabled the module will carp on warnings.</p>
<p>returns the current setting if called without new value</p> <h3>verbose</h3>
<pre> verbose()
 verbose($values)
</pre>
<p>Enable or disable verbose output. When enabled the module will dump out debug output</p>
<p>returns the current setting if called without new value</p> <h3>peer_addr</h3>
<pre> $ml-&gt;peer_addr()
</pre>
<p>returns the current peer address</p>
<p>when using multiple backends, a list of all addresses is returned in list context</p> <h3>peer_name</h3>
<pre> $ml-&gt;peer_name()
 $ml-&gt;peer_name($string)
</pre>
<p>if new value is set, name is set to this value</p>
<p>always returns the current peer name</p>
<p>when using multiple backends, a list of all names is returned in list context</p> <h3>peer_key</h3>
<pre> $ml-&gt;peer_key()
</pre>
<p>returns a uniq key for this peer</p> <h3>post_processing</h3>
<pre> $ml-&gt;post_processing($result, $options, $keys)
</pre>
<p>returns postprocessed result.</p>
<p>Useful when using select based io.</p> <h2>QUERY OPTIONS</h2>
<p>In addition to the normal query syntax from the livestatus addon, it is possible to set column aliases in various ways.</p> <h3>AddPeer</h3>
<p>adds the peers name, addr and key to the result set:</p>

<pre> my $hosts = $ml-&gt;selectall_hashref(
   &quot;GET hosts\nColumns: name alias state&quot;,
   &quot;name&quot;,
   { AddPeer =&gt; 1 }
 );
</pre> <h3>Backend</h3>
<p>send the query only to some specific backends. Only useful when using multiple backends.</p>

<pre> my $hosts = $ml-&gt;selectall_arrayref(
   &quot;GET hosts\nColumns: name alias state&quot;,
   { Backends =&gt; [ 'key1', 'key4' ] }
 );
</pre> <h3>Columns</h3>
<pre>    only return the given column indexes
    my $array_ref = $ml-&gt;selectcol_arrayref(
       &quot;GET hosts\nColumns: name contacts&quot;,
       { Columns =&gt; [2] }
    );
  see L&lt;selectcol_arrayref&gt; for more examples
</pre> <h3>Deepcopy</h3>
<pre>    deep copy/clone the result set.
    Only effective when using multiple backends and threads.
    This can be safely turned off if you don't change the
    result set.
    If you get an error like &quot;Invalid value for shared scalar&quot; error&quot; this
    should be turned on.
    my $array_ref = $ml-&gt;selectcol_arrayref(
       &quot;GET hosts\nColumns: name contacts&quot;,
       { Deepcopy =&gt; 1 }
    );
</pre> <h3>Limit</h3>
<pre>    Just like the Limit: &lt;nr&gt; option from livestatus itself.
    In addition you can add a start,length limit.
    my $array_ref = $ml-&gt;selectcol_arrayref(
       &quot;GET hosts\nColumns: name contacts&quot;,
       { Limit =&gt; &quot;10,20&quot; }
    );
    This example will return 20 rows starting at row 10. You will
    get row 10-30.
    Cannot be combined with a Limit inside the query
    because a Limit will be added automatically.
    Adding a limit this way will greatly increase performance and
    reduce memory usage.
    This option is multibackend safe contrary to the &quot;Limit: &quot; part of a statement.
    Sending a statement like &quot;GET...Limit: 10&quot; with 3 backends will result in 30 rows.
    Using this options, you will receive only the first 10 rows.
</pre> <h3>Rename</h3>
<pre>  see L&lt;COLUMN ALIAS&gt; for detailed explainaton
</pre> <h3>Slice</h3>
<pre>  see L&lt;selectall_arrayref&gt; for detailed explainaton
</pre> <h3>Sum</h3>
<p>The Sum option only applies when using multiple backends. The values from all backends with be summed up to a total.</p>

<pre> my $stats = $ml-&gt;selectrow_hashref(
   &quot;GET hosts\nStats: state = 0\nStats: state = 1&quot;,
   { Sum =&gt; 1 }
 );
</pre> <h2>COLUMN ALIAS</h2>
<p>In addition to the normal query syntax from the livestatus addon, it is possible to set column aliases in various ways.</p>
<p>A valid Columns: Header could look like this:</p>

<pre> my $hosts = $ml-&gt;selectall_arrayref(
   &quot;GET hosts\nColumns: state as status&quot;
 );
</pre>
<p>Stats queries could be aliased too:</p>

<pre> my $stats = $ml-&gt;selectall_arrayref(
   &quot;GET hosts\nStats: state = 0 as up&quot;
 );
</pre>
<p>This syntax is available for: Stats, StatsAnd, StatsOr and StatsGroupBy</p>
<p>An alternative way to set column aliases is to define rename option key/value pairs:</p>

<pre> my $hosts = $ml-&gt;selectall_arrayref(
   &quot;GET hosts\nColumns: name&quot;, {
     rename =&gt; { 'name' =&gt; 'hostname' }
   }
 );
</pre> <h3>extract_keys_from_stats_statement</h3>
<pre> extract_keys_from_stats_statement($statement)
</pre>
<p>Extract column keys from statement.</p> <h2>ERROR HANDLING</h2>
<p>Errorhandling can be done like this:</p>

<pre>    use Monitoring::Livestatus;
    my $ml = Monitoring::Livestatus-&gt;new(
      socket =&gt; '/var/lib/livestatus/livestatus.sock'
    );
    $ml-&gt;errors_are_fatal(0);
    my $hosts = $ml-&gt;selectall_arrayref(&quot;GET hosts&quot;);
    if($Monitoring::Livestatus::ErrorCode) {
        confess($Monitoring::Livestatus::ErrorMessage);
    }
</pre> <h2>SEE ALSO</h2>
<p>For more information about the query syntax and the livestatus plugin installation see the Livestatus page: http://mathias-kettner.de/checkmk_livestatus.html</p> <h2>AUTHOR</h2>
<p>Sven Nierlein, 2009-present, &lt;sven@nierlein.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) by Sven Nierlein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
