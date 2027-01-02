---
title: "tryton-server-admin(1)"
name: "tryton-server-admin"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tryton-server-admin/"
description: "trytond-admin – Tryton Application Platform (Database Administration)"
---

<p>trytond-admin – Tryton Application Platform (Database Administration)</p> <h2>SYNOPSIS</h2>
<pre><code>trytond-admin [-h] [--version] [-c FILE [FILE ...]] [-v] [--dev]</code></pre><h2>DESCRIPTION</h2>
<p>Tryton is a high-level general purpose application platform written in Python and using PostgreSQL as database engine. It is the core base of an ERP.</p>
<p>This script is used for the administration tasks of the server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c FILE [FILE ...], --config FILE [FILE ...]</b></dt> 
<dd>specify configuration files</dd> 
<dt><b>--dev</b></dt> 
<dd>enable development mode (caching disabled)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>enable verbose mode</dd> 
<dt><b>-d DATABASE [DATABASE ...], --database DATABASE [DATABASE ...]</b></dt> 
<dd>specify the database name</dd> 
<dt><b>--logconf FILE</b></dt> 
<dd>logging configuration file (ConfigParser format)</dd> 
<dt><b>-u MODULE [MODULE ...], --update MODULE [MODULE ...]</b></dt> 
<dd>activate or update a module</dd> 
<dt><b>--all</b></dt> 
<dd>update all activated modules</dd> 
<dt><b>--activate-dependencies</b></dt> 
<dd>activate missing dependencies of updated modules</dd> 
<dt><b>--email EMAIL</b></dt> 
<dd>set the admin email</dd> 
<dt><b>-p, --password</b></dt> 
<dd>set the database admin password</dd> 
<dt><b>--reset-password</b></dt> 
<dd>reset the admin password</dd> 
<dt><b>--test-email TEST_EMAIL</b></dt> 
<dd>send a test email to the specified address</dd> 
<dt><b>-m, --update-modules-list</b></dt> 
<dd>update the list of the available tryton modules</dd> 
<dt><b>-l CODE [CODE ...], --language CODE [CODE ...]</b></dt> 
<dd>load the translations for the configured language code(s) into the database</dd> 
<dt><b>--hostname HOSTNAME</b></dt> 
<dd>Limit the database listing to the hostname</dd> 
<dt><b>--validate [MODEL ...]</b></dt> 
<dd>validate the records of specified models</dd> 
<dt><b>--validate-percentage PERCENTAGE</b></dt> 
<dd>the percentage of records to validate (default: 100) <br/> The first time a database is initialized the admin password is read from a file defined by the TRYTONPASSFILE environment variable or interactively asked from the user. <br/> The config file can be specified in the TRYTOND_CONFIG environment variable. <br/> The database URI can be specified in the TRYTOND_DATABASE_URI environment variable.  </dd>
</dl> <h2>FILES</h2>
<p><b>/etc/tryton/trytond.conf</b>, <b>/etc/tryton/trytond_log.conf</b></p>
 <h2>SEE ALSO</h2>
<p><i>trytond</i>(1), <i>trytond-console</i>(1), <i>trytond-cron</i>(1), <i>trytond-stat</i>(1), <i>trytond-worker</i>(1), <i>tryton</i>(1)</p>
 <h2>HOMEPAGE</h2>
<p>More information the Tryton project can be found at &lt;<i>http://www.tryton.org/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>Tryton server was written by the Tryton project &lt;<i>http://www.tryton.org/</i>&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;<i>daniel@debian.org</i>&gt; and Mathias Behrle &lt;<i>mbehrle@debian.org</i>&gt;.</p>
