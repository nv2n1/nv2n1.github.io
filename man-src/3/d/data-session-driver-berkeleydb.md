---
title: "Data::Session::Driver::BerkeleyDB(3)"
name: "data-session-driver-berkeleydb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-driver-berkeleydb/"
description: "Data::Session::Driver::BerkeleyDB – A persistent session manager"
---

<p>Data::Session::Driver::BerkeleyDB – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::Driver::BerkeleyDB allows Data::Session to manipulate sessions via BerkeleyDB.</p>
<p>To use this module do both of these:</p>
<dl> 
<dt>o Specify a driver of type BerkeleyDB, as Data::Session -&gt; new(type =&gt; 'driver:BerkeleyDB ...')</dt> 
 
<dt>o Specify a cache object of type BerkeleyDB as Data::Session -&gt; new(cache =&gt; $object)</dt> 
<dd>Also, $object must have been created with a Env parameter of type BerkeleyDB::Env. See below.</dd>
</dl>
<p>See scripts/berkeleydb.pl.</p> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::Driver::BerkeleyDB.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o cache =&gt; $object</dt> 
<dd>Specifies the object of type BerkeleyDB to use for session storage. <p>This key is normally passed in as Data::Session -&gt; new(cache =&gt; $object).</p> <p>Warning: This cache object must have been set up both as an object of type BerkeleyDB, and with that object having an Env parameter of type Berkeley::Env, because this module - Data::Session::Driver::BerkeleyDB - uses the BerkeleyDB method <b>cds_lock()</b>.</p> <p>This key is mandatory.</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>Typical values are 0, 1 and 2.</p> <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: remove($id)</h2>
<p>Deletes from storage the session identified by $id.</p>
<p>Returns the result of calling the BerkeleyDB method delete($id).</p>
<p>This result is a Boolean value indicating 1 =&gt; success or 0 =&gt; failure.</p> <h2>Method: retrieve($id)</h2>
<p>Retrieve from storage the session identified by $id.</p>
<p>Returns the result of calling the BerkeleyDB method get($id).</p>
<p>This result is a frozen session. This value must be thawed by calling the appropriate serialization driver's <b>thaw()</b> method.</p>
<p>Data::Session calls the right <b>thaw()</b> automatically.</p> <h2>Method: store($id =&gt; $data)</h2>
<p>Writes to storage the session identified by $id, together with its data $data.</p>
<p>Returns the result of calling the BerkeleyDB method set($id =&gt; $data).</p>
<p>This result is a Boolean value indicating 1 =&gt; success or 0 =&gt; failure.</p> <h2>Method: <b>traverse()</b></h2>
<p>Retrieves all ids via a cursor, and for each id calls the supplied subroutine with the id as the only parameter.</p>
<p>The database is not locked during this process.</p>
<p>Returns 1.</p> <h2>Installing BerkeleyDB</h2>
<pre>        Get Oracle's BerkeleyDB from
        http://www.oracle.com/technetwork/database/berkeleydb/overview/index.html
        I used V 5.1.19
        tar xvzf db-5.1.19.tar.gz
        cd db-5.1.19/build_unix
        ../dist/configure
        make
        sudo make install
        It installs into /usr/local/BerkeleyDB.5.1
        Get Perl's BerkeleyDB from http://search.cpan.org
        I used V 0.43
        tar xvzf BerkeleyDB-0.43.tar.gz
        cd BerkeleyDB-0.43
        Edit 2 lines in config.in:
        INCLUDE = /usr/local/BerkeleyDB.5.1/include
        LIB     = /usr/local/BerkeleyDB.5.1/lib
        perl Makefile.PL
        make &amp;&amp; make test
        sudo make install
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
