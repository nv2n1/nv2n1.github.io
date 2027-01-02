---
title: "CGI::Session::ID::incr(3)"
name: "cgi-session-id-incr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-id-incr/"
description: "CGI::Session::ID::incr – CGI::Session ID driver"
---

<p>CGI::Session::ID::incr – CGI::Session ID driver</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Session;
    $session = CGI::Session-&gt;new("id:Incr", undef, {
                                Directory   =&gt; '/tmp',
                                IDFile      =&gt; '/tmp/cgisession.id',
                                IDInit      =&gt; 1000,
                                IDIncr      =&gt; 2 });</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session::ID::incr is to generate auto incrementing Session IDs. Compare it with CGI::Session::ID::md5, where session ids are truly random 32 character long strings. CGI::Session::ID::incr expects the following arguments passed to CGI::Session-&gt;<b>new()</b> as the third argument.</p>
<dl> 
<dt>IDFile</dt> 
<dd>Location where auto incremented IDs are stored. This attribute is required.</dd> 
<dt>IDInit</dt> 
<dd>Initial value of the ID if it's the first ID to be generated. For example, if you want the ID numbers to start with 1000 as opposed to 0, that's where you should set your value. Default is 0.</dd> 
<dt>IDIncr</dt> 
<dd>How many digits each number should increment by. For example, if you want the first generated id to start with 1000, and each subsequent id to increment by 10, set <i>IDIncr</i> to 10 and <i>IDInit</i> to 1000. Default is 1.</dd>
</dl> <h2>LICENSING</h2>
<p>For support and licensing information see CGI::Session</p>
