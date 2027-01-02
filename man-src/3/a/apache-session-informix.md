---
title: "Apache::Session::Informix(3)"
name: "apache-session-informix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-informix/"
description: "Apache::Session::Informix – An implementation of Apache::Session"
---

<p>Apache::Session::Informix – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Informix;
 #if you want Apache::Session to open new DB handles:
 tie %hash, 'Apache::Session::Informix', $id, {
    DataSource =&gt; 'dbi:Informix:sessions',
    UserName   =&gt; $db_user,
    Password   =&gt; $db_pass,
    Commit     =&gt; 1
 };
 #or, if your handles are already opened:
 tie %hash, 'Apache::Session::Informix', $id, {
    Handle =&gt; $dbh,
    Commit =&gt; 1
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the Informix backing store and no locking. See the example, and the documentation for Apache::Session::Store::Informix for more details.</p> <h2>USAGE</h2>
<p>The special Apache::Session argument for this module is Commit. You MUST provide the Commit argument, which instructs this module to either commit the transaction when it is finished, or to simply do nothing. This feature is provided so that this module will not have adverse interactions with your local transaction policy, nor your local database handle caching policy. The argument is mandatory in order to make you think about this problem.</p>
<p>This module also respects the LongReadLen argument, which specifies the maximum size of the session object. If not specified, the default maximum is 8 KB.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::File, Apache::Session::Flex, Apache::Session::DB_File, Apache::Session::Postgres, Apache::Session</p>
