---
title: "Apache::Session(3)"
name: "apache-session"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session/"
description: "Apache::Session – A persistence framework for session data"
---

<p>Apache::Session – A persistence framework for session data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::MySQL;
  my %session;
  #make a fresh session for a first-time visitor
  tie %session, 'Apache::Session::MySQL';
  #stick some stuff in it
  $session{visa_number} = "1234 5678 9876 5432";
  #get the session id for later use
  my $id = $session{_session_id};
  #...time passes...
  #get the session data back out again during some other request
  my %session;
  tie %session, 'Apache::Session::MySQL', $id;
  validate($session{visa_number});
  #delete a session from the object store permanently
  tied(%session)-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session is a persistence framework which is particularly useful for tracking session data between httpd requests. Apache::Session is designed to work with Apache and mod_perl, but it should work under CGI and other web servers, and it also works outside of a web server altogether.</p>
<p>Apache::Session consists of five components: the interface, the object store, the lock manager, the ID generator, and the serializer. The interface is defined in Session.pm, which is meant to be easily subclassed. The object store can be the filesystem, a Berkeley DB, a MySQL DB, an Oracle DB, a Postgres DB, Sybase, or Informix. Locking is done by lock files, semaphores, or the locking capabilities of the various databases. Serialization is done via Storable, and optionally ASCII-fied via MIME or <b>pack()</b>. ID numbers are generated via MD5. The reader is encouraged to extend these capabilities to meet his own requirements.</p>
<p>A derived class of Apache::Session is used to tie together the three following components. The derived class inherits the interface from Apache::Session, and specifies which store and locker classes to use. Apache::Session::MySQL, for instance, uses the MySQL storage class and also the MySQL locking class. You can easily plug in your own object store or locker class.</p> <h2>INTERFACE</h2>
<p>The interface to Apache::Session is very simple: tie a hash to the desired class and use the hash as normal. The constructor takes two optional arguments. The first argument is the desired session ID number, or undef for a new session. The second argument is a hash of options that will be passed to the object store and locker classes.</p> <h3>tieing the session</h3>
<p>Get a new session using DBI:</p>

<pre> tie %session, 'Apache::Session::MySQL', undef,
    { DataSource =&gt; 'dbi:mysql:sessions' };
</pre>
<p>Restore an old session from the database:</p>

<pre> tie %session, 'Apache::Session::MySQL', $session_id,
    { DataSource =&gt; 'dbi:mysql:sessions' };
</pre> <h3>Storing and retrieving data to and from the session</h3>
<p>Hey, how much easier could it get?</p>

<pre> $session{first_name} = &quot;Chuck&quot;;
 $session{an_array_ref} = [ $one, $two, $three ];
 $session{an_object} = Some::Class-&gt;new;
</pre> <h3>Reading the session ID</h3>
<p>The session ID is the only magic entry in the session object, but anything beginning with an &quot;_&quot; is considered reserved for future use.</p>

<pre> my $id = $session{_session_id};
</pre> <h3>Permanently removing the session from storage</h3>
<pre> tied(%session)-&gt;delete;
</pre> <h2>BEHAVIOR</h2>
<p>Apache::Session tries to behave the way the author believes that you would expect. When you create a new session, Session immediately saves the session to the data store, or calls <b>die()</b> if it cannot. It also obtains an exclusive lock on the session object. If you retrieve an existing session, Session immediately restores the object from storage, or calls <b>die()</b> in case of an error. Session also obtains a non-exclusive lock on the session.</p>
<p>As you put data into the session hash, Session squirrels it away for later use. When you <b>untie()</b> the session hash, or it passes out of scope, Session checks to see if anything has changed. If so, Session gains an exclusive lock and writes the session to the data store. It then releases any locks it has acquired.</p>
<p>Note that Apache::Session does only a shallow check to see if anything has changed. If nothing changes in the top level tied hash, the data will not be updated in the backing store. You are encouraged to timestamp the session hash so that it is sure to be updated.</p>
<p>When you call the <b>delete()</b> method on the session object, the object is immediately removed from the object store, if possible.</p>
<p>When Session encounters an error, it calls <b>die()</b>. You will probably want to wrap your session logic in an eval block to trap these errors.</p> <h2>LOCKING AND TRANSACTIONS</h2>
<p>By default, most Apache::Session implementations only do locking to prevent data corruption. The locking scheme does not provide transactional consistency, such as you might get from a relational database. If you desire transactional consistency, you must provide the Transaction argument with a true value when you tie the session hash. For example:</p>

<pre> tie %s, 'Apache::Session::File', $id {
    Directory     =&gt; '/tmp/sessions',
    LockDirectory =&gt; '/var/lock/sessions',
    Transaction   =&gt; 1
 };
</pre>
<p>Note that the Transaction argument has no practical effect on the MySQL and Postgres implementations. The MySQL implementation only supports exclusive locking, and the Postgres implementation uses the transaction features of that database.</p> <h2>IMPLEMENTATION</h2>
<p>The way you implement Apache::Session depends on what you are trying to accomplish. Here are some hints on which classes to use in what situations</p> <h2>STRATEGIES</h2>
<p>Apache::Session is mainly designed to track user session between http requests. However, it can also be used for any situation where data persistence is desirable. For example, it could be used to share global data between your httpd processes. The following examples are short mod_perl programs which demonstrate some session handling basics.</p> <h3>Sharing data between Apache processes</h3>
<p>When you share data between Apache processes, you need to decide on a session ID number ahead of time and make sure that an object with that ID number is in your object store before starting your Apache. How you accomplish that is your own business. I use the session ID &quot;1&quot;. Here is a short program in which we use Apache::Session to store out database access information.</p>

<pre> use Apache;
 use Apache::Session::File;
 use DBI;
 use strict;
 my %global_data;
 eval {
     tie %global_data, 'Apache::Session::File', 1,
        {Directory =&gt; '/tmp/sessiondata'};
 };
 if ($@) {
    die &quot;Global data is not accessible: $@&quot;;
 }
 my $dbh = DBI-&gt;connect($global_data{datasource}, 
    $global_data{username}, $global_data{password}) || die $DBI::errstr;
 undef %global_data;
 #program continues...
</pre>
<p>As shown in this example, you should undef or untie your session hash as soon as you are done with it. This will free up any locks associated with your process.</p> <h3>Tracking users with cookies</h3>
<p>The choice of whether to use cookies or path info to track user IDs is a rather religious topic among Apache users. This example uses cookies. The implementation of a path info system is left as an exercise for the reader.</p>
<p>Note that Apache::Session::Generate::ModUsertrack uses Apache's mod_usertrack cookies to generate and maintain session IDs.</p>

<pre> use Apache::Session::MySQL;
 use Apache;
 use strict;
 #read in the cookie if this is an old session
 my $r = Apache-&gt;request;
 my $cookie = $r-&gt;header_in('Cookie');
 $cookie =~ s/SESSION_ID=(\w*)/$1/;
 #create a session object based on the cookie we got from the browser,
 #or a new session if we got no cookie
 my %session;
 tie %session, 'Apache::Session::MySQL', $cookie, {
      DataSource =&gt; 'dbi:mysql:sessions', #these arguments are
      UserName   =&gt; 'mySQL_user',         #required when using
      Password   =&gt; 'password',           #MySQL.pm
      LockDataSource =&gt; 'dbi:mysql:sessions',
      LockUserName   =&gt; 'mySQL_user',
      LockPassword   =&gt; 'password'
 };
 #Might be a new session, so lets give them their cookie back
 my $session_cookie = &quot;SESSION_ID=$session{_session_id};&quot;;
 $r-&gt;header_out(&quot;Set-Cookie&quot; =&gt; $session_cookie);
 #program continues...
</pre> <h2>SEE ALSO</h2>
<p>Apache::Session::MySQL, Apache::Session::Postgres, Apache::Session::File, Apache::Session::DB_File, Apache::Session::Oracle, Apache::Session::Sybase</p>
<p>The O Reilly book &quot;Apache Modules in Perl and C&quot;, by Doug MacEachern and Lincoln Stein, has a chapter on keeping state.</p>
<p>CGI::Session uses OO interface to do same thing. It is better maintained, but less possibilies.</p>
<p>Catalyst::Plugin::Session - support of sessions in Catalyst</p>
<p>Session - OO interface to Apache::Session</p> <h2>LICENSE</h2>
<p>Under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Alexandr Ciornii, &lt;http://chorny.net&gt; - current maintainer</p>
<p>Jeffrey Baker &lt;jwbaker@acm.org&gt; is the author of Apache::Session.</p>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt; is the author of Generate::ModUniqueID and Generate::ModUsertrack</p>
<p>Erik Rantapaa &lt;rantapaa@fanbuzz.com&gt; found errors in both Lock::File and Store::File</p>
<p>Bart Schaefer &lt;schaefer@zanshin.com&gt; notified me of a bug in Lock::File.</p>
<p>Chris Winters &lt;cwinters@intes.net&gt; contributed the Sybase code.</p>
<p>Michael Schout &lt;mschout@gkg.net&gt; fixed a commit policy bug in 1.51.</p>
<p>Andreas J. Koenig &lt;andreas.koenig@anima.de&gt; contributed valuable CPAN advice and also Apache::Session::Tree and Apache::Session::Counted.</p>
<p>Gerald Richter &lt;richter@ecos.de&gt; had the idea for a tied hash interface and provided the initial code for it. He also uses Apache::Session in his Embperl module and is the author of Apache::Session::Embperl</p>
<p>Jochen Wiedmann &lt;joe@ipsoft.de&gt; contributed patches for bugs and improved performance.</p>
<p>Steve Shreeve &lt;shreeve@uci.edu&gt; squashed a bug in 0.99.0 whereby a cleared hash or deleted key failed to set the modified bit.</p>
<p>Peter Kaas &lt;Peter.Kaas@lunatech.com&gt; sent quite a bit of feedback with ideas for interface improvements.</p>
<p>Randy Harmon &lt;rjharmon@uptimecomputers.com&gt; contributed the original storage-independent object interface with input from:</p>

<pre>  Bavo De Ridder &lt;bavo@ace.ulyssis.student.kuleuven.ac.be&gt;
  Jules Bean &lt;jmlb2@hermes.cam.ac.uk&gt;
  Lincoln Stein &lt;lstein@cshl.org&gt;
</pre>
<p>Jamie LeTaul &lt;jletual@kmtechnologies.com&gt; fixed file locking on Windows.</p>
<p>Scott McWhirter &lt;scott@surreytech.co.uk&gt; contributed verbose error messages for file locking.</p>
<p>Corris Randall &lt;corris@line6.net&gt; gave us the option to use any table name in the MySQL store.</p>
<p>Oliver Maul &lt;oliver.maul@ixos.de&gt; updated the Sybase modules</p>
<p>Innumerable users sent a patch for the reversed file age test in the file locking module.</p>
<p>Langen Mike &lt;mike.langen@tamedia.ch&gt; contributed Informix modules.</p>
