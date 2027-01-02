---
title: "convertSessions(1)"
name: "convertsessions"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertsessions/"
description: "convertSessions – A tool to convert Lemonldap::NG sessions between storage backends."
---

<p>convertSessions – A tool to convert Lemonldap::NG sessions between storage backends.</p> <h2>SYNOPSIS</h2>
<pre><code>  convertSession [-di] [-r oldkey=newkey ] -c parameters.ini</code></pre><h2>DESCRIPTION</h2>
<p>convertConfig is a command line tool to migrate all sessions stored in a source backend (sessions_from), into a new backend (sessions_to).</p>
<p>It requires a special configuration file in which you must list the source and destination backend modules and parameters.</p>
<p>Sessions will not be deleted from the source backend. Existing sessions in the destination backend will be kept, unless they have the same session ID as a session in the source backend. In that case, the source will overwrite the destination.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b>,<b>-c</b></dt> 
<dd>Specify configuration file</dd> 
<dt><b>--debug</b>,<b>-d</b></dt> 
<dd>Turns on debugging information</dd> 
<dt><b>--ignore-errors</b>,<b>-i</b></dt> 
<dd>Skip to the next session if converting a session fails</dd> 
<dt><b>--rename oldkey=newkey</b>,<b>-r oldkey=newkey</b></dt> 
<dd>Rename key names when migrating from one backend to the next. <p>This option can be specified multiple times</p> </dd>
</dl> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The configuration file needs two sections to describe the source and destination backends</p>
<p>Here is an example</p>

<pre>    [sessions_from]
    storageModule = Apache::Session::File
    storageModuleOptions = {    \
          'Directory' =&gt; '/var/lib/lemonldap-ng/sessions',      \
          'LockDirectory' =&gt; '/var/lib/lemonldap-ng/sessions/lock', \
    }
    # Only migrate some session types
    # sessionKind = Persistent, SSO
    
    [sessions_to]
    storageModule = Apache::Session::Browseable::Postgres
    storageModuleOptions = {    \
        'DataSource' =&gt; 'DBI:Pg:database=lemonldapdb;host=pg.example.com', \
        'UserName' =&gt; 'lemonldaplogin', \
        'Password' =&gt; 'lemonldappw', \
        'Commit' =&gt; 1, \
        'Index' =&gt; 'ipAddr _whatToTrace user', \
        'TableName' =&gt; 'sessions', \
    }
</pre>
<p>The &quot;sessionKind&quot; parameter may be used to filter only some session types.</p>
<p>Thanks to this, you can use this script to migrate from one database holding all your sessions to separate tables from each session type.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Maxime Besson, &lt;maxime.besson@worteks.com&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p>
