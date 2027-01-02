---
title: "Apache::Session::Browseable::SQLite(3)"
name: "apache-session-browseable-sqlite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-sqlite/"
description: "Apache::Session::Browseable::SQLite – An implementation of Apache::Session"
---

<p>Apache::Session::Browseable::SQLite – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Browseable::SQLite;
 #if you want Apache::Session to open new DB handles:
 tie %hash, 'Apache::Session::Browseable::SQLite', $id, {
    DataSource =&gt; 'dbi:Pg:dbname=sessions',
    UserName   =&gt; $db_user,
    Password   =&gt; $db_pass,
    Commit     =&gt; 1
 };
 #or, if your handles are already opened:
 tie %hash, 'Apache::Session::Browseable::SQLite', $id, {
    Handle =&gt; $dbh,
    Commit =&gt; 1
 };</code></pre><p>Apache::Session::Browseable function are also available</p><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the SQLite backing store and no locking. See the example, and the documentation for Apache::Session::Browseable::Store::SQLite for more details.</p> <h2>USAGE</h2>
<p>The special Apache::Session argument for this module is Commit. You MUST provide the Commit argument, which instructs this module to either commit the transaction when it is finished, or to simply do nothing. This feature is provided so that this module will not have adverse interactions with your local transaction policy, nor your local database handle caching policy. The argument is mandatory in order to make you think about this problem.</p> <h2>AUTHOR</h2>
<p>This module was written by Xavier Guimard &lt;x.guimard@free.fr&gt; using Apache::Session::Postgres from Jeffrey William Baker as example.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Browseable</p>
