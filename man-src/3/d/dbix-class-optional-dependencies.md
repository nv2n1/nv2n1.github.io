---
title: "DBIx::Class::Optional::Dependencies(3)"
name: "dbix-class-optional-dependencies"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-optional-dependencies/"
description: "DBIx::Class::Optional::Dependencies – Optional module dependency specifications (for module authors)"
---

<p>DBIx::Class::Optional::Dependencies – Optional module dependency specifications (for module authors)</p> <h2>SYNOPSIS</h2>
<p>Somewhere in your build-file (e.g. Module::Install's Makefile.PL):</p><pre><code>  ...
  configure_requires 'DBIx::Class' =&gt; '0.082844';
  require DBIx::Class::Optional::Dependencies;
  my $deploy_deps = DBIx::Class::Optional::Dependencies-&gt;req_list_for('deploy');
  for (keys %$deploy_deps) {
    requires $_ =&gt; $deploy_deps-&gt;{$_};
  }
  ...</code></pre><p>Note that there are some caveats regarding configure_requires(), more info can be found at "configure_requires" in Module::Install</p><h2>DESCRIPTION</h2>
<p>Some of the less-frequently used features of DBIx::Class have external module dependencies on their own. In order not to burden the average user with modules he will never use, these optional dependencies are not included in the base Makefile.PL. Instead an exception with a descriptive message is thrown when a specific feature is missing one or several modules required for its operation. This module is the central holding place for the current list of such dependencies, for DBIx::Class core authors, and DBIx::Class extension authors alike.</p> <h2>CURRENT REQUIREMENT GROUPS</h2>
<p>Dependencies are organized in &quot;groups&quot; and each group can list one or more required modules, with an optional minimum version (or 0 for any version). The group name can be used in the</p> <h3>DBIx::Class::Admin</h3>
<p>Modules required for the DBIx::Class administrative library</p>
<ul> <li>JSON::Any &gt;= 1.23</li> <li>Moose &gt;= 0.98</li> <li>MooseX::Types &gt;= 0.21</li> <li>MooseX::Types::JSON &gt;= 0.02</li> <li>MooseX::Types::LoadableClass &gt;= 0.011</li> <li>MooseX::Types::Path::Class &gt;= 0.05</li>
</ul>
<p>Requirement group: <b>admin</b></p> <h3>dbicadmin</h3>
<p>Modules required for the CLI DBIx::Class interface dbicadmin</p>
<ul> <li>Getopt::Long::Descriptive &gt;= 0.081</li> <li>JSON::Any &gt;= 1.23</li> <li>Moose &gt;= 0.98</li> <li>MooseX::Types &gt;= 0.21</li> <li>MooseX::Types::JSON &gt;= 0.02</li> <li>MooseX::Types::LoadableClass &gt;= 0.011</li> <li>MooseX::Types::Path::Class &gt;= 0.05</li> <li>Text::CSV &gt;= 1.16</li>
</ul>
<p>Requirement group: <b>admin_script</b></p> <h3><b>Storage::DBI::deploy()</b></h3>
<p>Modules required for &quot;deployment_statements&quot; in DBIx::Class::Storage::DBI and &quot;deploy&quot; in DBIx::Class::Schema</p>
<dl> 
<dt>•</dt> 
<dd>SQL::Translator &gt;= 0.11018</dd>
</dl>
<p>Requirement group: <b>deploy</b></p> <h3>Sybase ASE support</h3>
<p>Modules required to connect to Sybase ASE</p>
<dl> 
<dt>•</dt> 
<dd>DBD::Sybase</dd>
</dl>
<p>Requirement group: <b>rdbms_ase</b></p> <h3>DB2 support</h3>
<p>Modules required to connect to DB2</p>
<dl> 
<dt>•</dt> 
<dd>DBD::DB2</dd>
</dl>
<p>Requirement group: <b>rdbms_db2</b></p> <h3>DB2 on AS/400 support</h3>
<p>Modules required to connect to DB2 on AS/400</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ODBC</dd>
</dl>
<p>Requirement group: <b>rdbms_db2_400</b></p> <h3>Firebird support</h3>
<p>Modules required to connect to Firebird</p>
<dl> 
<dt>•</dt> 
<dd>DBD::Firebird</dd>
</dl>
<p>Requirement group: <b>rdbms_firebird</b></p> <h3>Firebird support via DBD::InterBase</h3>
<p>Modules required to connect to Firebird via DBD::InterBase</p>
<dl> 
<dt>•</dt> 
<dd>DBD::InterBase</dd>
</dl>
<p>Requirement group: <b>rdbms_firebird_interbase</b></p> <h3>Firebird support via DBD::ODBC</h3>
<p>Modules required to connect to Firebird via DBD::ODBC</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ODBC</dd>
</dl>
<p>Requirement group: <b>rdbms_firebird_odbc</b></p> <h3>Informix support</h3>
<p>Modules required to connect to Informix</p>
<dl> 
<dt>•</dt> 
<dd>DBD::Informix</dd>
</dl>
<p>Requirement group: <b>rdbms_informix</b></p> <h3>MS Access support via DBD::ADO (Windows only)</h3>
<p>Modules required to connect to MS Access via DBD::ADO. This particular DBD is available on Windows only</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ADO</dd>
</dl>
<p>Requirement group: <b>rdbms_msaccess_ado</b></p> <h3>MS Access support via DBD::ODBC</h3>
<p>Modules required to connect to MS Access via DBD::ODBC</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ODBC</dd>
</dl>
<p>Requirement group: <b>rdbms_msaccess_odbc</b></p> <h3>MSSQL support via DBD::ADO (Windows only)</h3>
<p>Modules required to connect to MSSQL via DBD::ADO. This particular DBD is available on Windows only</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ADO</dd>
</dl>
<p>Requirement group: <b>rdbms_mssql_ado</b></p> <h3>MSSQL support via DBD::ODBC</h3>
<p>Modules required to connect to MSSQL via DBD::ODBC</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ODBC</dd>
</dl>
<p>Requirement group: <b>rdbms_mssql_odbc</b></p> <h3>MSSQL support via DBD::Sybase</h3>
<p>Modules required to connect to MSSQL via DBD::Sybase</p>
<dl> 
<dt>•</dt> 
<dd>DBD::Sybase</dd>
</dl>
<p>Requirement group: <b>rdbms_mssql_sybase</b></p> <h3>MySQL support</h3>
<p>Modules required to connect to MySQL</p>
<dl> 
<dt>•</dt> 
<dd>DBD::mysql</dd>
</dl>
<p>Requirement group: <b>rdbms_mysql</b></p> <h3>Oracle support</h3>
<p>Modules required to connect to Oracle</p>
<ul> <li>DBD::Oracle</li> <li>Math::Base36 &gt;= 0.07</li> <li>Math::BigInt &gt;= 1.80</li>
</ul>
<p>Requirement group: <b>rdbms_oracle</b></p> <h3>PostgreSQL support</h3>
<p>Modules required to connect to PostgreSQL</p>
<dl> 
<dt>•</dt> 
<dd>DBD::Pg</dd>
</dl>
<p>Requirement group: <b>rdbms_pg</b></p> <h3>SQLAnywhere support</h3>
<p>Modules required to connect to SQLAnywhere</p>
<dl> 
<dt>•</dt> 
<dd>DBD::SQLAnywhere</dd>
</dl>
<p>Requirement group: <b>rdbms_sqlanywhere</b></p> <h3>SQLAnywhere support via DBD::ODBC</h3>
<p>Modules required to connect to SQLAnywhere via DBD::ODBC</p>
<dl> 
<dt>•</dt> 
<dd>DBD::ODBC</dd>
</dl>
<p>Requirement group: <b>rdbms_sqlanywhere_odbc</b></p> <h3>SQLite support</h3>
<p>Modules required to connect to SQLite</p>
<dl> 
<dt>•</dt> 
<dd>DBD::SQLite</dd>
</dl>
<p>Requirement group: <b>rdbms_sqlite</b></p> <h3>Storage::Replicated</h3>
<p>Modules required for DBIx::Class::Storage::DBI::Replicated</p>
<ul> <li>Clone</li> <li>Moose &gt;= 0.98</li> <li>MooseX::Types &gt;= 0.21</li> <li>MooseX::Types::LoadableClass &gt;= 0.011</li>
</ul>
<p>Requirement group: <b>replicated</b></p> <h2>METHODS</h2> <h3>req_group_list</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \%list_of_requirement_groups</dt> 

</dl>
<p>This method should be used by DBIx::Class packagers, to get a hashref of all dependencies keyed by dependency group. Each key (group name) can be supplied to one of the group-specific methods below.</p> <h3>req_list_for</h3>
<dl> 
<dt>Arguments: $group_name</dt> 
 
<dt>Return Value: \%list_of_module_version_pairs</dt> 

</dl>
<p>This method should be used by DBIx::Class extension authors, to determine the version of modules a specific feature requires in the <b>current</b> version of DBIx::Class. See the &quot;SYNOPSIS&quot; for a real-world example.</p> <h3>req_ok_for</h3>
<dl> 
<dt>Arguments: $group_name</dt> 
 
<dt>Return Value: 1|0</dt> 

</dl>
<p>Returns true or false depending on whether all modules required by $group_name are present on the system and loadable.</p> <h3>req_missing_for</h3>
<dl> 
<dt>Arguments: $group_name</dt> 
 
<dt>Return Value: $error_message_string</dt> 

</dl>
<p>Returns a single line string suitable for inclusion in larger error messages. This method would normally be used by DBIx::Class core-module author, to indicate to the user that he needs to install specific modules before he will be able to use a specific feature.</p>
<p>For example if some of the requirements for &quot;deploy&quot; are not available, the returned string could look like:</p>

<pre> SQL::Translator &gt;= 0.11018 (see DBIx::Class::Optional::Dependencies for details)
</pre>
<p>The author is expected to prepend the necessary text to this message before returning the actual error seen by the user.</p> <h3>die_unless_req_ok_for</h3>
<dl> 
<dt>Arguments: $group_name</dt> 

</dl>
<p>Checks if &quot;req_ok_for&quot; passes for the supplied $group_name, and in case of failure throws an exception including the information from &quot;req_missing_for&quot;.</p> <h3>req_errorlist_for</h3>
<dl> 
<dt>Arguments: $group_name</dt> 
 
<dt>Return Value: \%list_of_loaderrors_per_module</dt> 

</dl>
<p>Returns a hashref containing the actual errors that occurred while attempting to load each module in the requirement group.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
