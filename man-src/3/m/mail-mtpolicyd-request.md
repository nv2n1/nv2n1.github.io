---
title: "Mail::MtPolicyd::Request(3)"
name: "mail-mtpolicyd-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-request/"
description: "Mail::MtPolicyd::Request – the request object"
---

<p>Mail::MtPolicyd::Request – the request object</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>ATTRIBUTES</h2> <h3>attributes</h3>
<p>Contains an HashRef with all attributes of the request.</p>
<p>To retrieve a single attribute the attr method could be used:</p>

<pre>  $obj-&gt;attr('sender');
</pre> <h3>session</h3>
<p>Contains a HashRef with all values stored in the session.</p>
<p>mtpolicyd will persist the content of this HashRef across requests with the same instance_id.</p> <h3>server</h3>
<p>Contains the Net::Server object of mtpolicyd.</p> <h3>type</h3>
<p>The type of the request. Postfix will always use 'smtpd_access_policy'.</p> <h3>use_caching</h3>
<p>Could be used to disable caching. Only used within the unit tests.</p> <h2>METHODS</h2> <h3>dump_attr</h3>
<p>Returns an string to dump the content of a request.</p> <h3>get($variable_name)</h3>
<p>Retrieve value of a session or request variable.</p>
<p>The format for the variable name is</p>

<pre>  (&lt;scope&gt;:)?&lt;variable&gt;
</pre>
<p>If no scope is given it default to the request scope.</p>
<p>Valid scopes are:</p>
<dl> 
<dt>session, s</dt> 
<dd>Session variables.</dd> 
<dt>request, r</dt> 
<dd>Request attributes.</dd>
</dl>
<p>For example:</p>

<pre>  $r-&gt;get('request:sender'); # retrieve sender from request
  $r-&gt;get('r:sender');       # short format
  $r-&gt;get('sender');         # scope defaults to request
  $r-&gt;get('session:user_policy'); # retrieve session variable user_policy
  $r-&gt;get('s:user_policy');       # the same
</pre> <h3>new_from_fh($fh)</h3>
<p>An object constructor for creating an request object with the content read for the supplied filehandle $fh.</p>
<p>Will die if am error ocours:</p>
<dl> 
<dt>error parsing request</dt> 
<dd>A line in the request could not be parsed.</dd> 
<dt>while reading request: &lt;io-error&gt;</dt> 
<dd>The filehandle had an error while reading the request.</dd> 
<dt>connection closed by peer</dt> 
<dd>Connection has been closed while reading the request.</dd> 
<dt>could not parse request</dt> 
<dd>The client did not send a complete request.</dd>
</dl> <h3>do_cached( $key, $sub )</h3>
<p>This method will execute the function reference give in $sub and store the return values in $key within the session. If there is already a cached result stored within $key of the session it will return the content instead of calling the reference again.</p>
<p>Returns an Array with the return values of the function call.</p>
<p>Example:</p>

<pre>  my ( $ip_result, $info ) = $r-&gt;do_cached('rbl-'.$self-&gt;name.'-result',
    sub { $self-&gt;_rbl-&gt;check( $ip ) } );
</pre> <h3>is_already_done( $key )</h3>
<p>This function will raise an flag with name of $key within the session and return true if the flag is already set. False otherwise.</p>
<p>This could be used to prevent scores or headers from being applied a second time.</p>
<p>Example:</p>

<pre>  if( defined $self-&gt;score &amp;&amp; ! $r-&gt;is_already_done('rbl-'.$self-&gt;name.'-score') ) {
    $self-&gt;add_score($r, $self-&gt;name =&gt; $self-&gt;score);
  }
</pre> <h3>is_attr_defined</h3>
<p>Returns true if all given attribute names are defined and non-empty.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
