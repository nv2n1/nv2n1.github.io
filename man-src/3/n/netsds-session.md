---
title: "NetSDS::Session(3)"
name: "netsds-session"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-session/"
description: "NetSDS::Session – memcached based session storage API"
---

<p>NetSDS::Session – memcached based session storage API</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Session;
        # Connecting to Memcached server
        my $sess = NetSDS::Session-&gt;new(
                host =&gt; '12.34.56.78',
                port =&gt; '12345',
        );
        ...
        # Retrieve session key somehow
        $session_key = $cgi-&gt;param('sess_key');
        $sess-&gt;open($session_key);
        my $filter = $sess-&gt;get('filter');
        ...
        $sess-&gt;set('filter', $new_filter);
        ...
        $sess-&gt;close();
        1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Session&quot; module provides API to session data storage based on Memcached server.</p>
<p>Each session represented as hash reference structure identified by UUID string. Most reasonable usage of this module is a temporary data storing for web based GUI between HTTP requests. However it's possible to find some other tasks.</p>
<p>Internally session structure is transformed to/from JSON string when interacting with Memcached.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd>Constructor establish connection to memcached server and set default session parameters. <p>Parameters:</p>  <pre>        * host - memcached server hostname or IP address (default: 127.0.0.1)
        * port - memcached server TCP port (default: 11211)
    </pre> <p>Example:</p>  <pre>        my $sess_hdl = NetSDS::Session-&gt;new(
                host =&gt; '12.34.56.78',
                port =&gt; '99999',
        );
    </pre> </dd> 
<dt><b>open($sess_id)</b> - open session</dt> 
<dd>Retrieve session data from server by session key (UUID string) <p>If no session exists then empty hashref is returned.</p> </dd> 
<dt><b>id()</b> - get session id</dt> 
<dd>Returns current session id. <p>Example:</p>  <pre>        my $sess_id = $sess-&gt;id();
    </pre> </dd> 
<dt><b>set($key, </b><b>$value</b><b>)</b> - set session parameter</dt> 
<dd>Set new session parameter value identified by it's key. <p>Example:</p>  <pre>        $sess-&gt;set('order', 'id desc');
    </pre> </dd> 
<dt><b>get($key)</b> - get session parameter</dt> 
<dd>Return session parameter value by it's key. <p>Example:</p>  <pre>        my $order = $sess-&gt;get('order');
    </pre> </dd> 
<dt><b>delete($key)</b> - delete session parameter by key</dt> 
<dd>Delete session parameter by it's key. <p>Returns updated session data as hash reference.</p> <p>Example:</p>  <pre>        $sess-&gt;delete('order');
    </pre> </dd> 
<dt><b>clear()</b> - clear session data</dt> 
<dd>This method clears all session data. <p>Example:</p>  <pre>        $sess-&gt;clear();
    </pre> </dd> 
<dt><b>sync()</b> - save session</dt> 
<dd>Synchronize session data on Memcached server. <p>Example:</p>  <pre>        $sess-&gt;sync();
    </pre> </dd> 
<dt><b>close()</b> - save and close session</dt> 
<dd>This method save all data to server and clear current session id and data from object. <p>Example:</p>  <pre>        $session-&gt;close();
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Cache::Memcached::Fast - XS implementation of Memcached API</li> <li>JSON - JSON encoding/decoding API</li>
</ul> <h2>AUTHORS</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>THANKS</h2>
<p>Yana Kornienko - for initial module implementation</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
