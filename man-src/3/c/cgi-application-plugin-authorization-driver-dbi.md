---
title: "CGI::Application::Plugin::Authorization::Driver::DBI(3)"
name: "cgi-application-plugin-authorization-driver-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authorization-driver-dbi/"
description: "CGI::Application::Plugin::Authorization::Driver::DBI – DBI Authorization driver"
---

<p>CGI::Application::Plugin::Authorization::Driver::DBI – DBI Authorization driver</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authorization;
 # Simple task based authentication
 __PACKAGE__-&gt;authz-&gt;config(
     DRIVER =&gt; [ 'DBI',
         TABLES      =&gt; ['account', 'task'],
         JOIN_ON     =&gt; 'account.id = task.accountid',
         USERNAME    =&gt; 'account.name',
         CONSTRAINTS =&gt; {
             'task.name' =&gt; '__PARAM_1__',
         }
     ],
 );
 if ($self-&gt;authz-&gt;authorize('editfoo') {
    # User is allowed access if it can 'editfoo'
 }</code></pre><h2>DESCRIPTION</h2>
<p>This Authorization driver uses the DBI module to allow you to gather authorization information from any database for which there is a DBD module. You can either provide an active database handle, or provide the parameters necessary to connect to the database.</p> <h3>DBH</h3>
<p>The DBI database handle to use. Defaults to &quot;$self-&gt;dbh()&quot;, which is provided and configured through CGI::Application::Plugin::DBH</p>
<p>When describing the database structure you have two options:</p>
<dl> 
<dt>TABLE(S), JOIN_ON, USERNAME and CONSTRAINTS:</dt> 
<dd>Use these values to describe the table structure, and an sql statement will be automatically generated to query the database</dd> 
<dt>SQL:</dt> 
<dd>just provide one SQL parameters that gives a complete sql statement that will be used to query the database</dd>
</dl>
<p>Following is a description of all the available parameters:</p> <h3>TABLE(S)</h3>
<p>Provide either a single table name, or an array of table names. You can give the table names aliases which can be referenced in later columns.</p>

<pre>     TABLE =&gt; 'group',
 - or -
     TABLES =&gt; ['user U', 'group G'],
</pre> <h3>JOIN_ON</h3>
<p>If you have specified multiple tables, then you need to provide an SQL expression that can be used to join those tables.</p>

<pre>     JOIN_ON =&gt; 'user.id = group.userid',
 - or -
     JOIN_ON =&gt; 'U.id = G.userid',
</pre> <h3>USERNAME</h3>
<p>This should be set to the column name that contains the username. This column will be compared against the currently logged in user.</p>

<pre>     USERNAME =&gt; 'name'
 - or -
     USERNAME =&gt; 'U.name'
</pre> <h3>CONSTRAINTS</h3>
<p>Constraints are used to restrict the database query against the options that are passed to the &quot;authorize&quot; method. In the common case, you will check these parameters against a group permission table, although there is no limit to the number of parameters that can be used. Each constraint can be set to a static value, or it can be set to '__PARAM_n__' where 'n' is the position of the parameter that is passed in to the &quot;authorize&quot; method.</p>

<pre>     CONSTRAINTS =&gt; {
         'user.active' =&gt; 't',
         'group.type'  =&gt; '__PARAM_1__',
         'group.name'  =&gt; '__PARAM_2__',
     }
</pre> <h3>SQL</h3>
<p>If you need to perform a complex query that can not be defined by the above syntax, then you can provide your own SQL statement where the first placeholder is used to fill in the username, and the rest of the placeholders are filled in using the parameters passed to the authorize method.</p>

<pre>     SQL =&gt; 'SELECT count(*)
               FROM account
               LEFT JOIN ip ON (account.id = ip.accountid)
               LEFT JOIN task ON (account.id = task.accountid)
              WHERE account.name = ?
                AND (ip.address &gt;&gt; inet ? OR task.name = ?)
            ',
</pre> <h2>EXAMPLE</h2>
<pre> #
 # Example table structure (for PostgreSQL):
 #
 CREATE TABLE account (
   id         SERIAL NOT NULL PRIMARY KEY,
   name       VARCHAR(50) NOT NULL
 );
 CREATE TABLE task (
   id         SERIAL NOT NULL PRIMARY KEY,
   accountid  INTEGER NOT NULL REFERENCES account(id),
   name       VARCHAR(50) NOT NULL
 );
 CREATE TABLE ip (
   id         SERIAL NOT NULL PRIMARY KEY,
   accountid  INTEGER NOT NULL REFERENCES account(id),
   address    INET NOT NULL
 );
 INSERT INTO account (name) VALUES ('testuser');
 INSERT INTO task (accountid, name) VALUES (1, 'editfoo');
 INSERT INTO ip (accountid, address) VALUES (1, '192.168.1.0/24');
 
 # Simple task based authentication
 __PACKAGE__-&gt;authz-&gt;config(
     DRIVER =&gt; [ 'DBI',
         # the handle comes from $self-&gt;dbh, via the &quot;DBH&quot; plugin. 
         TABLES      =&gt; ['account', 'task'],
         JOIN_ON     =&gt; 'account.id = task.accountid',
         USERNAME    =&gt; 'account.name',
         CONSTRAINTS =&gt; {
             'task.name'   =&gt; '__PARAM_1__',
             'task.active' =&gt; 't'
         }
     ],
 );
 if ($self-&gt;authz-&gt;authorize('editfoo') {
    # User is allowed access if they can 'editfoo'
 }
 # IP address configuration
 __PACKAGE__-&gt;authz('byIP')-&gt;config(
     DRIVER =&gt; [ 'DBI',
         SQL =&gt; 'SELECT count(*)
                   FROM account JOIN ip ON (account.id = ip.accountid)
                  WHERE account.name = ?
                    AND ip.address &gt;&gt; inet ?
                ',
     ],
 );
 if ($self-&gt;authz('byIP')-&gt;authorize($ENV{REMOTE_ADDR}) {
    # User is allowed to connect from this address
 }
 # both together in one test
 # IP address configuration
 __PACKAGE__-&gt;authz-&gt;config(
     DRIVER =&gt; [ 'DBI',
         SQL =&gt; 'SELECT count(*)
                   FROM account
                   JOIN ip ON (account.id = ip.accountid)
                   JOIN task ON (account.id = task.accountid)
                  WHERE account.name = ?
                    AND task.name = ?
                    AND ip.address &gt;&gt; inet ?
                ',
     ],
 );
 if ($self-&gt;authz-&gt;authorize('editfoo', $ENV{REMOTE_ADDR}) {
    # User is allowed to connect from this address if they can
    # also 'editfoo'
 }
</pre> <h2>METHODS</h2> <h3>authorize_user</h3>
<p>This method accepts a username followed by a list of parameters and will return true if the configured query returns at least one row based on the given parameters.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authorization::Driver, CGI::Application::Plugin::Authorization, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
