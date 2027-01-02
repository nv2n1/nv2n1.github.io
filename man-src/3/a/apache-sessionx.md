---
title: "Apache::SessionX(3)"
name: "apache-sessionx"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-sessionx/"
description: "Apache::SessionX – An extended persistence framework for session data"
---

<p>Apache::SessionX – An extended persistence framework for session data</p>  <h2>DESCRIPTION</h2>
<p>Apache::SessionX extents Apache::Session. It was initially written to use Apache::Session from inside of HTML::Embperl, but is seems to be useful outside of Embperl as well, so here is it as standalone module.</p>
<p>Apache::Session is a persistence framework which is particularly useful for tracking session data between httpd requests. Apache::Session is designed to work with Apache and mod_perl, but it should work under CGI and other web servers, and it also works outside of a web server altogether.</p>
<p>Apache::Session consists of five components: the interface, the object store, the lock manager, the ID generator, and the serializer. The interface is defined in SessionX.pm, which is meant to be easily subclassed. The object store can be the filesystem, a Berkeley DB, a MySQL DB, an Oracle DB, or a Postgres DB. Locking is done by lock files, semaphores, or the locking capabilities of MySQL and Postgres. Serialization is done via Storable, and optionally ASCII-fied via MIME or <b>pack()</b>. ID numbers are generated via MD5. The reader is encouraged to extend these capabilities to meet his own requirements.</p> <h2>INTERFACE</h2>
<p>The interface to Apache::SessionX is very simple: tie a hash to the desired class and use the hash as normal. The constructor takes two optional arguments. The first argument is the desired session ID number, or undef for a new session. The second argument is a hash of options that will be passed to the object store and locker classes.</p> <h3>Addtional Attributes for TIE</h3>
<dl> 
<dt>lazy</dt> 
<dd>By specifying this attribute, you tell Apache::Session to not do any access to the object store, until the first read or write access to the tied hash. Otherwise the <b>tie</b> function will make sure the hash exist or creates a new one.</dd> 
<dt>create_unknown</dt> 
<dd>Setting this to one causes Apache::Session to create a new session with the given id (or a new id, depending on &quot;recreate_id&quot;) when the specified session id does not exists. Otherwise it will die.</dd> 
<dt>recreate_id</dt> 
<dd>Setting this to one causes Apache::Session to create a new session id when the specified session id does not exists.</dd> 
<dt>idfrom</dt> 
<dd>instead of passing in a session id, you can pass in a string, from which Apache::SessionX generates the id in case it needs one. The main advantage from generating the id by yourself is, that in 'lazy' mode the id is only generated when the session is accessed.</dd> 
<dt>newid</dt> 
<dd>Setting this to one will cause Apache::SessionX to generate a new id every time the session is saved. If you call &quot;getid&quot; or &quot;getids&quot; it will return the new id that will be used to save the data.</dd> 
<dt>config</dt> 
<dd>Use predefiend config from Apache::SessionX::Config, which is configured at package installation time. On Debian, these may be altered by running &quot;dpkg-reconfigure libapache-sessionx-perl&quot;.</dd> 
<dt>object_store</dt> 
<dd>Specify the class for the object store. (The Apache::Session:: prefix is optional) Only for Apache::Session 1.00.</dd> 
<dt>lock_manager</dt> 
<dd>Specify the class for the lock manager. (The Apache::Session:: prefix is optional) Only for Apache::Session 1.00.</dd> 
<dt>Store</dt> 
<dd>Specify the class for the object store. (The Apache::Session::Store prefix is optional) Only for Apache::Session 1.5x.</dd> 
<dt>Lock</dt> 
<dd>Specify the class for the lock manager. (The Apache::Session::Lock prefix is optional) Only for Apache::Session 1.5x.</dd> 
<dt>Generate</dt> 
<dd>Specify the class for the id generator. (The Apache::Session::Generate prefix is optional) Only for Apache::Session 1.5x.</dd> 
<dt>Serialize</dt> 
<dd>Specify the class for the data serializer. (The Apache::Session::Serialize prefix is optional) Only for Apache::Session 1.5x.</dd>
</dl>
<p>Example using attrubtes to specfiy store and object classes instead of a derived class:</p>

<pre> use Apache::SessionX
 tie %session, 'Apache::SessionX', undef,
    { 
    object_store =&gt; 'DBIStore',
    lock_manager =&gt; 'SysVSemaphoreLocker',
    DataSource =&gt; 'dbi:Oracle:db' 
    };
</pre>
<p>NOTE: Apache::SessionX will &quot;require&quot; the necessary additional perl modules for you.</p> <h3>Addtional Methods</h3>
<dl> 
<dt>setid ($id)</dt> 
<dd>Set the session id for further accesses.</dd> 
<dt>setidfrom ($string)</dt> 
<dd>Set the string that is passed to the generate function to compute the id.</dd> 
<dt>getid</dt> 
<dd>Get the session id. The difference to using $session{_session_id} is, that in lazy mode, getid will <b>not</b> create a new session id, if it doesn't exists.</dd> 
<dt>getids ($init)</dt> 
<dd>return the an array where the first element is the initial id, the second element is the current id and the third element is set to true, when the session data was modified. If the session was deleted, the initial id (first array value) will be set to '!DELETE'. <p>If the optional parameter $init is set to true, getids will initialize the session (i.e. read from the store) when not already done.</p> </dd> 
<dt>cleanup</dt> 
<dd>Writes any pending data, releases all locks and deletes all data from memory.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>See documentation of Apache::Session for more information about it's internals</dt> 
 
<dt>Apache::SessionX::Generate::MD5</dt> 
 
<dt>Apache::Session::Store::*</dt> 
 
<dt>Apache::Session::Lock::*</dt> 
 
<dt>Apache::Session::Serialize::*</dt> 

</dl> <h2>AUTHORS</h2>
<p>Gerald Richter &lt;richter@dev.ecos.de&gt; is the current maintainer.</p>
<p>This class was written by Jeffrey Baker (jeffrey@kathyandjeffrey.net) but it is taken wholesale from a patch that Gerald Richter (richter@ecos.de) sent me against Apache::Session.</p>
