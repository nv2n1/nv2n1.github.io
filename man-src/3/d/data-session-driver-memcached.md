---
title: "Data::Session::Driver::Memcached(3)"
name: "data-session-driver-memcached"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-driver-memcached/"
description: "Data::Session::Driver::Memcached – A persistent session manager"
---

<p>Data::Session::Driver::Memcached – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::Driver::Memcached allows Data::Session to manipulate sessions Cache::Memcached.</p>
<p>To use this module do both of these:</p>
<dl> 
<dt>o Specify a driver of type Memcached, as Data::Session -&gt; new(type =&gt; 'driver:Memcached ...')</dt> 
 
<dt>o Specify a cache object of type Cache::Memcached as Data::Session -&gt; new(cache =&gt; $object)</dt> 

</dl>
<p>See scripts/memcached.pl.</p> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::Driver::Memcached.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o cache =&gt; $object</dt> 
<dd>Specifies the object of type Cache::Memcached to use for session storage. <p>This key is normally passed in as Data::Session -&gt; new(cache =&gt; $object).</p> <p>This key is mandatory.</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: remove($id)</h2>
<p>Deletes from storage the session identified by $id.</p>
<p>Returns the result of calling the Cache::Memcached method delete($id).</p>
<p>This result is a Boolean value indicating 1 =&gt; success or 0 =&gt; failure.</p> <h2>Method: retrieve($id)</h2>
<p>Retrieve from storage the session identified by $id.</p>
<p>Returns the result of calling the Cache::Memcached method get($id).</p>
<p>This result is a frozen session. This value must be thawed by calling the appropriate serialization driver's <b>thaw()</b> method.</p>
<p>Data::Session calls the right <b>thaw()</b> automatically.</p> <h2>Method: store($id, $data, $time)</h2>
<p>Writes to storage the session identified by $id, together with its data $data. The expiry time of the object is passed into the <b>set()</b> method of Cache::Memcached, too.</p>
<p>Returns the result of calling the Cache::Memcached method set($id, $data, $time).</p>
<p>This result is a Boolean value indicating 1 =&gt; success or 0 =&gt; failure.</p>
<p>Note: $time is 0 for sessions which don't expire. If you wish to pass undef or 'never', as per the Cache::Memcached documentation, you will have to subclass Cache::Memcached and override the <b>set()</b> method to change 0 to 'never'.</p> <h2>Method: <b>traverse()</b></h2>
<p>There is no mechanism (apart from memcached's debug code) to get a list of all keys in a cache managed by memcached, so there is no way to traverse them via this module.</p>
<p>Returns 1.</p> <h2>Installing memcached</h2>
<pre>        Get libevent from http://www.monkey.org/~provos/libevent/
        I used V 2.0.8-rc
        ./configure
        make &amp;&amp; make verify
        sudo make install
        It installs into /usr/local/lib, so tell memcached where to look:
        LD_LIBRARY_PATH=/usr/local/lib
        export LD_LIBRARY_PATH
        Get memcached from http://memcached.org/
        I used V 1.4.5
        ./configure --with-libevent=/usr/local/lib
        make &amp;&amp; make test
        sudo make install
        Running memcached:
        memcached -m 5 &amp;
</pre> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
