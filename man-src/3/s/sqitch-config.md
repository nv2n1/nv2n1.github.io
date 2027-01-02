---
title: "sqitch-config(3)"
name: "sqitch-config"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-config/"
description: "sqitch-config – Get and set local, user, or system Sqitch options"
---

<p>sqitch-config - Get and set local, user, or system Sqitch options</p> <h2>Synopsis</h2>
<pre><code>  sqitch config [&lt;file-option&gt;] [type] name [value [value_regex]]
  sqitch config [&lt;file-option&gt;] [type] --add name value
  sqitch config [&lt;file-option&gt;] [type] --replace-all name value [value_regex]
  sqitch config [&lt;file-option&gt;] [type] --get name [value_regex]
  sqitch config [&lt;file-option&gt;] [type] --get-all name [value_regex]
  sqitch config [&lt;file-option&gt;] [type] --get-regexp name_regex [value_regex]
  sqitch config [&lt;file-option&gt;] --unset name [value_regex]
  sqitch config [&lt;file-option&gt;] --unset-all name [value_regex]
  sqitch config [&lt;file-option&gt;] --rename-section old_name new_name
  sqitch config [&lt;file-option&gt;] --remove-section name
  sqitch config [&lt;file-option&gt;] -l | --list
  sqitch config [&lt;file-option&gt;] -e | --edit</code></pre><h2>Description</h2>
<p>You can query/set/replace/unset Sqitch options with this command. The name is actually the section and the key separated by a dot, and the value will be escaped.</p>
<p>Multiple lines can be added to an option by using the &quot;--add&quot; option. If you want to update or unset an option which can occur on multiple lines, a Perl regular expression &quot;value_regex&quot; needs to be given. Only the existing values that match the regex will be updated or unset. If you want to handle lines that do not match the regex, just prepend a single &quot;!&quot; (exclamation point) in front (see Examples).</p>
<p>The &quot;type&quot; specifier can be &quot;--int&quot;, &quot;--num&quot;, or &quot;--bool&quot;, to ensure that the variable(s) are of the given type and convert the value to the canonical form (simple integer for &quot;--int&quot;, decimal number for &quot;--num&quot;, a &quot;true&quot; or &quot;false&quot; string for &quot;--bool&quot;) If no type specifier is passed, no checks or transformations are performed on the value.</p>
<p>The &quot;file-option&quot; can be one of &quot;--local&quot;, &quot;--user&quot;, &quot;--system&quot;, or &quot;--file&quot;, which specify where the values will be read from or written to. The default is to assume the local config file in the current project directory, for editing, and the all files merged for fetching (see &quot;Files&quot;).</p>
<p>On success, the command returns the exit code 0.</p> <h2>Options</h2>
<dl> 
<dt>&quot;--replace-all&quot;</dt> 
<dd>The default behavior is to replace at most one line. This replaces all lines matching the key (and optionally the &quot;value_regex&quot;).</dd> 
<dt>&quot;--add&quot;</dt> 
<dd>Adds a new line to the option without altering any existing values. This is the same as providing &quot;^$&quot; as the value_regex in &quot;--replace-all&quot;.</dd> 
<dt>&quot;--get&quot;</dt> 
<dd>Get the value for a given key (optionally filtered by a regex matching the value). Returns error code 1 if the key was not found and error code 2 if multiple values were found.</dd> 
<dt>&quot;--get-all&quot;</dt> 
<dd>Like &quot;--get&quot;, but does not fail if the number of values for the key is not exactly one.</dd> 
<dt>&quot;--get-regexp&quot;</dt> 
<dd>Like &quot;--get-all&quot;, but interprets the name as a regular expression and writes out the key names and value.</dd> 
<dt>&quot;--local&quot;</dt> 
<dd>For writing options: write to the local <i>./sqitch.conf</i> file. This is the default if no file option is specified. <p>For reading options: read only from the local <i>./sqitch.conf</i> file rather than from all available files.</p> <p>See also &quot;Files&quot;.</p> </dd> 
<dt>&quot;--user&quot;</dt> 
<dd>For writing options: write to the user <i>~/.sqitch/sqitch.conf</i> file rather than the repository <i>./sqitch.conf</i>. <p>For reading options: read only from the user <i>~/.sqitch/sqitch.conf</i> file rather than from all available files.</p> <p>See also &quot;Files&quot;.</p> </dd> 
<dt>&quot;--global&quot;</dt> 
<dd>An alias for &quot;--user&quot; for the benefit of the muscle memory of Git users.</dd> 
<dt>&quot;--system&quot;</dt> 
<dd>For writing options: write to system-wide <i>$(prefix)/etc/sqitch/sqitch.conf</i> file rather than the repository <i>./sqitch.conf</i>. <p>For reading options: read only from system-wide <i>$(prefix)/etc/sqitch/sqitch.conf</i> file rather than from all available files.</p> <p>Call &quot;sqitch --etc-path&quot; to find out exactly where the system configuration file lives (e.g., &quot;$(sqitch --etc-path)/sqitch.conf&quot;).</p> <p>See also &quot;Files&quot;.</p> </dd> 
<dt>&quot;-f config-file, --file config-file&quot;</dt> 
<dd>Use the given config file instead of the one specified by $SQITCH_CONFIG.</dd> 
<dt>&quot;--remove-section&quot;</dt> 
<dd>Remove the given section from the configuration file.</dd> 
<dt>&quot;--rename-section&quot;</dt> 
<dd>Rename the given section to a new name.</dd> 
<dt>&quot;--unset&quot;</dt> 
<dd>Remove the line matching the key from config file.</dd> 
<dt>&quot;--unset-all&quot;</dt> 
<dd>Remove all lines matching the key from config file.</dd> 
<dt>&quot;-l, --list&quot;</dt> 
<dd>List all variables set in config file.</dd> 
<dt>&quot;--bool&quot;</dt> 
<dd>&quot;sqitch config&quot; will ensure that the output is &quot;true&quot; or &quot;false&quot;.</dd> 
<dt>&quot;--int&quot;</dt> 
<dd>&quot;sqitch config&quot; will ensure that the output is a simple integer.</dd> 
<dt>&quot;--num&quot;</dt> 
<dd>&quot;sqitch config&quot; will ensure that the output is a simple decimal number.</dd> 
<dt>&quot;--bool-or-int&quot;</dt> 
<dd>&quot;sqitch config&quot; will ensure that the output matches the format of either &quot;--bool&quot; or &quot;--int&quot;, as described above.</dd> 
<dt>&quot;-e, --edit&quot;</dt> 
<dd>Opens an editor to modify the specified config file; either &quot;--local&quot;, &quot;--user&quot;, &quot;--system&quot;, or &quot;--file&quot;. If none of those options is specified, the local file will be opened.</dd>
</dl> <h2>Files</h2>
<p>If not set explicitly with &quot;--file&quot;, there are three files in which &quot;sqitch config&quot; will search for configuration options:</p>
<dl> 
<dt><i>./sqitch.conf</i></dt> 
<dd>Local, project-specific configuration file.</dd> 
<dt><i>~/.sqitch/sqitch.conf</i></dt> 
<dd>User-specific configuration file.</dd> 
<dt><i>$(prefix)/etc/sqitch/sqitch.conf</i></dt> 
<dd>System-wide configuration file.</dd>
</dl> <h2>Environment</h2>
<dl> 
<dt>&quot;SQITCH_CONFIG&quot;</dt> 
<dd>Take the local configuration from the given file instead of <i>./sqitch.conf</i>.</dd> 
<dt>&quot;SQITCH_USER_CONFIG&quot;</dt> 
<dd>Take the user configuration from the given file instead of <i>~/.sqitch/sqitch.conf</i>.</dd> 
<dt>&quot;SQITCH_SYSTEM_CONFIG&quot;</dt> 
<dd>Take the system configuration from the given file instead of <i>$($etc_prefix)/sqitch.conf</i>.</dd>
</dl> <h2>Examples</h2>
<p>Given a <i>./sqitch.conf</i> like this:</p>

<pre>  #
  # This is the config file, and
  # a '#' or ';' character indicates
  # a comment
  #
  ; core variables
  [core]
          ; Use PostgreSQL
          engine    = pg
  ; Bundle command settings.
  [bundle]
          from      = gamma
          tags_only = false
          dest_dir  = _build/sql
  ; Fuzzle command settings
  [core &quot;fuzzle&quot;]
          clack        = foo
          clack        = bar
          clack        = barzlewidth
</pre>
<p>You can set the &quot;tags_only&quot; setting to true with</p>

<pre>  % sqitch config bundle.tags_only true
</pre>
<p>The hypothetical &quot;clack&quot; key in the &quot;core.fuzzle&quot; section might need to set &quot;foo&quot; to &quot;hi&quot; instead of &quot;foo&quot;. You can make the replacement by passing an additional argument to match the old value, which will be evaluated as a regular expression. Here's one way to make that change:</p>

<pre>  % sqitch config core.fuzzle.clack hi '^foo$'
</pre>
<p>To delete the entry for &quot;bundle.from&quot;, do</p>

<pre>  % sqitch config --unset bundle.from
</pre>
<p>If you want to delete an entry for a multivalue setting (like &quot;core.fuzzle.clack&quot;), provide a regex matching the value of exactly one line. This example deletes the &quot;bar&quot; value:</p>

<pre>  % sqitch config --unset core.fuzzle.clack '^bar$'
</pre>
<p>To query the value for a given key, do:</p>

<pre>  % sqitch config --get core.engine
</pre>
<p>Or:</p>

<pre>  % sqitch config core.engine
</pre>
<p>Or, to query a multivalue setting for only those values that match &quot;/ba/&quot;:</p>

<pre>  % sqitch config --get core.fuzzle.clack ba
</pre>
<p>If you want to know all the values for a multivalue setting, do:</p>

<pre>  % sqitch config --get-all core.fuzzle.clack
</pre>
<p>If you like to live dangerously, you can replace all &quot;core.fuzzle.clack&quot; with a new one with</p>

<pre>  % sqitch config --replace-all core.fuzzle.clack funk
</pre>
<p>However, if you only want to replace lines that don't match &quot;bar&quot;, prepend the matching regular expression with an exclamation point (&quot;!&quot;), like so:</p>

<pre>  % sqitch config --replace-all core.fuzzle.clack yow '!bar'
</pre>
<p>To match only values with an exclamation mark, you have to escape it:</p>

<pre>  % sqitch config section.key '[!]'
</pre>
<p>To add a new setting without altering any of the existing ones, use:</p>

<pre>  % sqitch config --add core.fuzzle.set widget=fred
</pre> <h2>Configuration File</h2>
<p>The sqitch configuration file contains a number of variables that affect the sqitch command's behavior. The <i>./sqitch.conf</i> file local to each project is used to store the configuration for that project, and <i>$HOME</i><i>/.sqitch/sqitch.conf</i> is used to store a per-user configuration as fallback values for the <i>./sqitch.conf</i> file. The file <i>$($etc_prefix)/sqitch.conf</i> can be used to store a system-wide default configuration.</p>
<p>The variables are divided into sections, wherein the fully qualified variable name of the variable itself is the last dot-separated segment and the section name is everything before the last dot. The variable names are case-insensitive, allow only alphanumeric characters and -, and must start with an alphabetic character. Some variables may appear multiple times.</p> <h3>Syntax</h3>
<p>The syntax is fairly flexible and permissive; white space is mostly ignored. The &quot;#&quot; and &quot;;&quot; characters begin comments to the end of line, blank lines are ignored.</p>
<p>The file consists of sections and variables. A section begins with the name of the section in square brackets and continues until the next section begins. Section names are not case sensitive. Only alphanumeric characters, &quot;-&quot; and &quot;.&quot; are allowed in section names. Each variable must belong to some section, which means that there must be a section header before the first setting of a variable.</p>
<p>Sections can be further divided into subsections. To begin a subsection put its name in double quotes, separated by space from the section name, in the section header, like in the example below:</p>

<pre>     [section &quot;subsection&quot;]
</pre>
<p>Subsection names are case sensitive and can contain any characters except newline (double quote and backslash have to be escaped as &quot;\&quot;&quot; and &quot;\\&quot;, respectively). Section headers cannot span multiple lines. Variables may belong directly to a section or to a given subsection. You can have &quot;[section]&quot; if you have &quot;[section &quot;subsection&quot;]&quot;, but you don't need to.</p>
<p>All the other lines (and the remainder of the line after the section header) are recognized as setting variables, in the form &quot;name = value&quot;. If there is no equal sign on the line, the entire line is taken as name and the variable is recognized as boolean &quot;true&quot;. The variable names are case-insensitive, allow only alphanumeric characters and &quot;-&quot;, and must start with an alphabetic character. There can be more than one value for a given variable; we say then that the variable is multivalued.</p>
<p>Leading and trailing whitespace in a variable value is discarded. Internal whitespace within a variable value is retained verbatim.</p>
<p>The values following the equals sign in variable assignments are either strings, integers, numbers, or booleans. Boolean values may be given as yes/no, 1/0, true/false or on/off. Case is not significant in boolean values, when converting value to the canonical form using the &quot;--bool&quot; type specifier; &quot;sqitch config&quot; will ensure that the output is &quot;true&quot; or &quot;false&quot;.</p>
<p>String values may be entirely or partially enclosed in double quotes. You need to enclose variable values in double quotes if you want to preserve leading or trailing whitespace, or if the variable value contains comment characters (i.e. it contains &quot;#&quot; or &quot;;&quot;). Double quote and backslash characters in variable values must be escaped: use &quot;\&quot;&quot; for &quot;&quot;&quot; and &quot;\\&quot; for &quot;\&quot;.</p>
<p>The following escape sequences (beside &quot;\&quot;&quot; and &quot;\\&quot;) are recognized: &quot;\n&quot; for newline character (NL), &quot;\t&quot; for horizontal tabulation (HT, TAB) and &quot;\b&quot; for backspace (BS). No other character escape sequence or octal character sequence is valid.</p>
<p>Variable values ending in a &quot;\&quot; are continued on the next line in the customary UNIX fashion.</p>
<p>Some variables may require a special value format.</p> <h3>Example</h3>
<pre>  # Core variables
  [core]
      engine    = pg
      top_dir   = migrations
      extension = ddl
  [engine &quot;pg&quot;]
      registry  = widgetopolis
  [revert]
      to        = gamma
  [bundle]
      from      = gamma
      tags_only = yes
      dest_dir  = _build/sql
</pre> <h3>Variables</h3>
<p>Note that this list is not comprehensive and not necessarily complete. For command-specific variables, you will find a more detailed description in the appropriate manual page.</p>
<dl> 
<dt>&quot;core.plan_file&quot;</dt> 
<dd>The plan file to use. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd> 
<dt>&quot;core.engine&quot;</dt> 
<dd>The database engine to use. Supported engines include:</dd>
</dl> <ul> <li>&quot;pg&quot; - PostgreSQL &lt;https://postgresql.org/&gt;, Postgres-XC &lt;https://sourceforge.net/projects/postgres-xc/&gt;, and YugabyteDB &lt;https://www.yugabyte.com/yugabytedb/&gt;</li> <li>&quot;sqlite&quot; - SQLite &lt;https://sqlite.org/&gt;</li> <li>&quot;oracle&quot; - Oracle &lt;https://www.oracle.com/us/products/database/&gt;</li> <li>&quot;mysql&quot; - MySQL &lt;https://dev.mysql.com/&gt; and MariaDB &lt;https://mariadb.com/&gt;</li> <li>&quot;firebird&quot; - Firebird &lt;https://www.firebirdsql.org/&gt;</li> <li>&quot;vertica&quot; - Vertica &lt;https://my.vertica.com/&gt;</li> <li>&quot;exasol&quot; - Exasol &lt;https://www.exasol.com/&gt;</li> <li>&quot;snowflake&quot; - Snowflake &lt;https://www.snowflake.net/&gt;</li> <li>&quot;cockroach&quot; - CockroachDB &lt;https://www.cockroachlabs.com/product/&gt;</li> <li>&quot;clickhouse&quot; - ClickHouse &lt;https://www.clickhouse.com/clickhouse/&gt;</li>
</ul> 
<dl> 
<dt>&quot;core.top_dir&quot;</dt> 
<dd>Path to directory containing deploy, revert, and verify SQL scripts. It should contain subdirectories named &quot;deploy&quot;, &quot;revert&quot;, and (optionally) &quot;verify&quot;. These may be overridden by &quot;deploy_dir&quot;, &quot;revert_dir&quot;, and &quot;verify_dir&quot;. Defaults to &quot;.&quot;.</dd> 
<dt>&quot;core.deploy_dir&quot;</dt> 
<dd>Path to a directory containing SQL deployment scripts. Overrides the value implied by &quot;core.top_dir&quot;.</dd> 
<dt>&quot;core.revert_dir&quot;</dt> 
<dd>Path to a directory containing SQL reversion scripts. Overrides the value implied by &quot;core.top_dir&quot;.</dd> 
<dt>&quot;core.verify_dir&quot;</dt> 
<dd>Path to a directory containing SQL verify scripts. Overrides the value implied by &quot;core.top_dir&quot;.</dd> 
<dt>&quot;core.extension&quot;</dt> 
<dd>The file name extension on deploy, revert, and verify SQL scripts. Defaults to &quot;sql&quot;.</dd> 
<dt>&quot;core.verbosity&quot;</dt> 
<dd>An integer determining how verbose Sqitch should be. Defaults to 1. Set to 0 to silence status messages and to 2 or three to increase verbosity. Error message output will not be affected by this property.</dd> 
<dt>&quot;core.pager&quot;</dt> 
<dd>The command to use as a pager program. This overrides the &quot;PAGER&quot; environment variable on UNIX like systems. Both can be overridden by setting the $SQITCH_PAGER environment variable. If none of these variables are set, Sqitch makes a best-effort search among the commonly installed pager programs like &quot;less&quot; and &quot;more&quot;.</dd> 
<dt>&quot;core.editor&quot;</dt> 
<dd>The command to use as a editor program. This overrides the &quot;EDITOR&quot; environment variable on UNIX like systems. Both can be overridden by setting the $SQITCH_EDITOR environment variable. If none of these variables are set, Sqitch defaults to &quot;notepad.exe&quot; on Windows and &quot;vi&quot; elsewhere.</dd>
</dl>
<p><i>&quot;user&quot;</i><i></i></p>
<p>Configuration properties that identify the user.</p>
<dl> 
<dt>&quot;user.name&quot;</dt> 
<dd>Your full name, to be recorded in changes and tags added to the plan, and to commits to the database.</dd> 
<dt>&quot;user.email&quot;</dt> 
<dd>Your email address, to be recorded in changes and tags added to the plan, and to commits to the database.</dd>
</dl>
<p><i>&quot;engine.$engine&quot;</i><i></i></p>
<p>Each supported engine offers a set of configuration variables, falling under the key &quot;engine.$engine&quot; where $engine may be any value accepted for &quot;core.engine&quot;.</p>
<dl> 
<dt>&quot;engine.$engine.target&quot;</dt> 
<dd>A database target, either the name of target managed by the &quot;target&quot; command, or a database connection URI. If it's a target name, then the associated &quot;uri&quot;, &quot;registry&quot;, and &quot;client&quot; values will override any values specified for the values below. Targets are the preferred way to configure engines on a per-database basis, and the one specified here should be considered the default.</dd> 
<dt>&quot;engine.$engine.uri&quot;</dt> 
<dd>A database connection URI.</dd> 
<dt>&quot;engine.$engine.registry&quot;</dt> 
<dd>The name of the Sqitch registry schema or database. Sqitch will store its own data in this schema.</dd> 
<dt>&quot;engine.$engine.client&quot;</dt> 
<dd>Path to the engine command-line client. Defaults to the first instance found in the path.</dd>
</dl>
<p>Notes on engine-specific configuration:</p>
<dl> 
<dt>&quot;engine.pg.registry&quot;</dt> 
<dd>For the PostgreSQL engine, the &quot;registry&quot; value identifies the schema for Sqitch to use for its own data. No other data should be stored there. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.sqlite.registry&quot;</dt> 
<dd>For the SQLite engine, if the &quot;registry&quot; value looks like an absolute path, then it will be the database file. Otherwise, it will be in the same directory as the database specified by the &quot;uri&quot;. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.mysql.registry&quot;</dt> 
<dd>For the MySQL engine, the &quot;registry&quot; value identifies the database for Sqitch to use for its own data. If you need to manage multiple databases on a single server, and don't want them all to share the same registry, change this property to a value specific for your database. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.oracle.registry&quot;</dt> 
<dd>For Oracle, &quot;registry&quot; value identifies the schema for Sqitch to use for its own data. No other data should be stored there. Uses the current schema by default (usually the same name as the connection user).</dd> 
<dt>&quot;engine.firebird.registry&quot;</dt> 
<dd>For the Firebird engine, if the &quot;registry&quot; value looks like an absolute path, then it will be the database file. Otherwise, it will be in the same directory as the database specified by the &quot;uri&quot;. Defaults to &quot;sqitch.$extension&quot;, where $extension is the same as that in the &quot;uri&quot;, if any.</dd> 
<dt>&quot;engine.vertica.registry&quot;</dt> 
<dd>For the Vertica engine, the &quot;registry&quot; value identifies the schema for Sqitch to use for its own data. No other data should be stored there. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.exasol.registry&quot;</dt> 
<dd>For the Exasol engine, the &quot;registry&quot; value identifies the schema for Sqitch to use for its own data. No other data should be stored there. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.snowflake.registry&quot;</dt> 
<dd>For the Snowflake engine, the &quot;registry&quot; value identifies the schema for Sqitch to use for its own data. No other data should be stored there. Defaults to &quot;sqitch&quot;.</dd> 
<dt>&quot;engine.clickhouse.registry&quot;</dt> 
<dd>For the ClickHouse engine, the &quot;registry&quot; value identifies the database for Sqitch to use for its own data. If you need to manage multiple databases on a single server, and don't want them all to share the same registry, change this property to a value specific for your database. Defaults to &quot;sqitch&quot;.</dd>
</dl>
<p><i>&quot;core.vcs&quot;</i><i></i></p>
<p>Configuration properties for the version control system. Currently, only Git is supported.</p>
<dl> 
<dt>&quot;core.vcs.client&quot;</dt> 
<dd>Path to the &quot;VCS&quot; command-line client. Defaults to the first instance of <i>git</i> found in the path.</dd>
</dl>
<p><i>&quot;user&quot;</i><i></i></p>
<dl> 
<dt>&quot;user.email&quot;</dt> 
<dd>Your email address to be recorded in any newly planned changes.</dd> 
<dt>&quot;user.name&quot;</dt> 
<dd>Your full name to be recorded in any newly planned changes.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
