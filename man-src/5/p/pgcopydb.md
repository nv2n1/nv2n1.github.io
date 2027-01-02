---
title: "pgcopydb(5)"
name: "pgcopydb"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgcopydb/"
description: "pgcopydb – pgcopydb"
---

<p>pgcopydb – pgcopydb</p>
<p>Manual page for the configuration of pgcopydb. The <b>pgcopydb</b> command accepts sub-commands and command line options, see the manual for those commands for details. The only setup that <b>pgcopydb</b> commands accept is the filtering.</p> <h2>FILTERING</h2>
<p>Filtering allows to skip some object definitions and data when copying from the source to the target database. The pgcopydb commands that accept the option <b>--filter</b> (or <b>--filters</b>) expect an existing filename as the option argument. The given filename is read in the INI file format, but only uses sections and option keys. Option values are not used.</p>
<p>Here is an inclusion based filter configuration example:</p> 
<pre>[include-only-schema]
public
~/^audit_/
[include-only-table]
public.allcols
public.csv
public.serial
public.xzero
[exclude-index]
public.foo_gin_tsvector
[exclude-table-data]
public.csv
</pre>
<p>Here is an exclusion based filter configuration example:</p> 
<pre>[exclude-schema]
foo
bar
expected
[exclude-table]
&quot;schema&quot;.&quot;name&quot;
schema.othername
err.errors
public.~/^tmp_/
[exclude-index]
schema.indexname
[exclude-table-data]
public.bar
nsitra.test1
[exclude-extension]
aiven_extras
</pre>
<h3>Pattern matching</h3>
<p>In any filter section that accepts schema-qualified names, each name component (schema or table) may be written as a regular-expression pattern using the syntax <b>~/pattern/</b> instead of a literal name. The <b>~/</b> prefix and trailing <b>/</b> are the delimiters; everything between them is a POSIX extended regular expression matched with <b><a href="/docs/linux/man/3-regcomp/">regcomp</a>(3)</b> / <b><a href="/docs/linux/man/3-regexec/">regexec</a>(3)</b>.</p>
<p>Patterns may appear as the schema part, the name part, or both:</p> 
<pre>[exclude-table]
; exact schema, regex table — excludes all tables starting with &quot;tmp_&quot; in public
public.~/^tmp_/
; regex schema, exact table — excludes &quot;audit_log&quot; in any schema starting with &quot;log&quot;
~/^log/.audit_log
; regex schema, regex table — excludes any table ending with &quot;_bak&quot; in any &quot;archive&quot; schema
~/archive/.~/_bak$/
</pre>
<p>For <b>[exclude-schema]</b> and <b>[include-only-schema]</b> entries are bare schema names and the whole entry is treated as the pattern:</p> 
<pre>[exclude-schema]
; excludes every schema whose name starts with &quot;tmp_&quot;
~/^tmp_/
[include-only-schema]
public
; also include every schema whose name matches &quot;audit_YYYY&quot; (four digits)
~/^audit_[0-9]{4}$/
</pre>
<p>A pattern is matched against each object name from the source database catalog. Entries that resolve to zero matching objects are silently ignored; pgcopydb does not treat an unmatched pattern as an error.</p>
<p>Filtering can be done with pgcopydb by using the following rules, which are also the name of the sections of the INI file.</p> <h3>include-only-table</h3>
<p>This section allows listing the exclusive list of the source tables to copy to the target database. No other table will be processed by pgcopydb.</p>
<p>Each line in that section should be a schema-qualified table name. Postgres identifier quoting rules &lt;https://www.postgresql.org/docs/current/sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS&gt; can be used to avoid ambiguity. Either the schema component or the table component (or both) may be a <b>~/pattern/</b> regex instead of a literal name; see Pattern matching above.</p>
<p>When the section <b>include-only-table</b> is used in the filtering configuration then the sections <b>exclude-schema</b> and <b>exclude-table</b> are disallowed. We would not know how to handle tables that exist on the source database and are not part of any filter.</p>
<p>NOTE: Materialized views are also considered as tables during the filtering.</p> <h3>exclude-schema</h3>
<p>This section allows adding schemas (Postgres namespaces) to the exclusion filters. All the tables that belong to any listed schema in this section are going to be ignored by the pgcopydb command.</p>
<p>Each line is a bare schema name or a <b>~/pattern/</b> regex that is matched against schema names; see Pattern matching above.</p>
<p>This section is not allowed when the section <b>include-only-table</b> is used.</p> <h3>include-only-schema</h3>
<p>This section restricts processing to the listed schemas: only tables that belong to one of the named schemas are copied; all others are skipped. This is a syntactic shortcut for excluding every other schema without having to list them all under <b>exclude-schema</b>.</p>
<p>Despite the name, this section is implemented as an exclusion filter.</p>
<p>Each line is a bare schema name or a <b>~/pattern/</b> regex that is matched against schema names; see Pattern matching above.</p>
<p>This section is not allowed when the section <b>exclude-schema</b> is used.</p> <h3>exclude-table</h3>
<p>This section allows to add a list of qualified table names to the exclusion filters. All the tables that are listed in the <b>exclude-table</b> section are going to be ignored by the pgcopydb command.</p>
<p>Each line is a schema-qualified table name. Either the schema component or the table component (or both) may be a <b>~/pattern/</b> regex; see Pattern matching above.</p>
<p>This section is not allowed when the section <b>include-only-table</b> is used.</p>
<p>NOTE: Materialized views are also considered as tables during the filtering.</p> <h3>exclude-index</h3>
<p>This section allows to add a list of qualified index names to the exclusion filters. It is then possible for pgcopydb to operate on a table and skip a single index definition that belong to a table that is still processed.</p>
<p>Each line is a schema-qualified index name. Either the schema component or the index-name component (or both) may be a <b>~/pattern/</b> regex; see Pattern matching below.</p> <h3>exclude-table-data</h3>
<p>This section allows to skip copying the data from a list of qualified table names. The schema, index, constraints, etc of the table are still copied over.</p>
<p>Each line is a schema-qualified table name. Either the schema component or the table component (or both) may be a <b>~/pattern/</b> regex; see Pattern matching above.</p>
<p>NOTE: Materialized views are also considered as tables during the filtering.</p> <h3>exclude-extension</h3>
<p>This section allows to skip specific PostgreSQL extensions by name. The listed extensions are not created on the target database and their configuration tables are not copied.</p>
<p>Each entry is a bare extension name (no schema prefix), one per line:</p> 
<pre>[exclude-extension]
aiven_extras
timescaledb
</pre>
<p>This section is not allowed when the section <b>include-only-extension</b> is used at the same time.</p> <h3>include-only-extension</h3>
<p>This section restricts extension handling to only the listed extensions. All other extensions found in the source database are skipped — they are not created on the target and their configuration tables are not copied.</p>
<p>Each entry is a bare extension name (no schema prefix), one per line:</p> 
<pre>[include-only-extension]
postgis
uuid-ossp
</pre>
<p>This section is not allowed when the section <b>exclude-extension</b> is used at the same time, and it cannot be combined with <b>--skip-extensions</b> (which skips all extensions).</p> <h2>REVIEWING AND DEBUGGING THE FILTERS</h2>
<p>Filtering a <b>pg_restore</b> archive file is done through rewriting the archive catalog obtained with <b>pg_restore --list</b>. That's a little hackish at times, and we also have to deal with dependencies in pgcopydb itself.</p>
<p>The following commands can be used to explore a set of filtering rules:</p> <ul> <li>pgcopydb list depends</li> <li>pgcopydb restore parse-list</li>
</ul>
<h2>Author</h2>
<p>Dimitri Fontaine</p> <h2>Copyright</h2>
<p>2022-2024, Dimitri Fontaine</p>
