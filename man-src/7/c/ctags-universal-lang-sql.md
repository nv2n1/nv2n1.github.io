---
title: "ctags-universal-lang-sql(7)"
name: "ctags-universal-lang-sql"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-sql/"
description: "ctags-lang-sql – The man page of the SQL parser for Universal Ctags"
---

<p>ctags-lang-sql - The man page of the SQL parser for Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... [--extras={guest}] --languages=+SQL ...</code></pre><h2>DESCRIPTION</h2>
<p>The SQL parser supports various SQL dialects. PostgreSQL is one of them.</p>
<p>PostgreSQL allows user-defined functions to be written in other languages (<i>procedural languages</i>) besides SQL and C [PL].</p>
<p>The SQL parser makes tags for language objects in the user-defined functions written in the procedural languages if the <b>guest</b> extra is enabled.</p>
<p>The SQL parser looks for a token coming after <b>LANGUAGE</b> keyword in the source code to choose a proper guest parser.</p> 
<pre>... LANGUAGE plpythonu AS '... user-defined function ' ...
... AS $$ user-defined function $$ LANGUAGE plv8 ...
</pre>
<p>In the above examples, <b>plpythonu</b> and <b>plv8</b> are the names of procedural languages. The SQL parser trims <i>pl</i> at the start and <i>u</i> at the end of the name before finding a ctags parser. For <b>plpythonu</b> and <b>plv8</b>, the SQL parser extracts <b>python</b> and <b>v8</b> as the candidates of guest parsers.</p>
<p>For <b>plpythonu</b>, ctags can run its Python parser. ctags doesn't have a parser named <b>v8</b>. However, the JavaScript parser in ctags has <b>v8</b> as an alias. So ctags can run the JavaScript parser as the guest parser for <b>plv8</b>.</p> <h2>EXAMPLES</h2>
<p>tagging code including a user-defined function in a string literal [GH3006]:</p>
<p>&quot;input.sql&quot;</p> 
<pre>CREATE OR REPLACE FUNCTION fun1() RETURNS VARCHAR AS '
DECLARE
        test1_var1 VARCHAR(64) := $$ABC$$;
        test1_var2 VARCHAR(64) := $xyz$XYZ$xyz$;
        test1_var3     INTEGER := 1;
BEGIN
        RETURN  TO_CHAR(test_var3, ''000'') || test1_var1 || test1_var2;
END;
' LANGUAGE plpgsql;
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+{guest} input.sql&quot;</p> 
<pre>fun1    input.sql       /^CREATE OR REPLACE FUNCTION fun1() RETURNS VARCHAR AS '$/;&quot;    f       typeref:typename:VARCHAR
test1_var1      input.sql       /^      test1_var1 VARCHAR(64) := $$ABC$$;$/;&quot;  v
test1_var2      input.sql       /^      test1_var2 VARCHAR(64) := $xyz$XYZ$xyz$;$/;&quot;    v
test1_var3      input.sql       /^      test1_var3     INTEGER := 1;$/;&quot;        v
</pre>
<p>tagging code including a user-defined function in a dollar quote [GH3006]:</p>
<p>&quot;input.sql&quot;</p> 
<pre>CREATE OR REPLACE FUNCTION fun2() RETURNS VARCHAR LANGUAGE plpgsql AS $$
DECLARE
        test2_var1 VARCHAR(64) := 'ABC2';
        test2_var2 VARCHAR(64) := 'XYZ2';
        test2_var3        INTEGER := 2;
BEGIN
        RETURN  TO_CHAR(test2_var3, '000') || test2_var1 || test2_var2;
END;
$$;
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+{guest} input.sql&quot;</p> 
<pre>fun2    input.sql       /^CREATE OR REPLACE FUNCTION fun2() RETURNS VARCHAR LANGUAGE plpgsql AS $\$$/;&quot; f       typeref:typename:VARCHAR
test2_var1      input.sql       /^      test2_var1 VARCHAR(64) := 'ABC2';$/;&quot;   v
test2_var2      input.sql       /^      test2_var2 VARCHAR(64) := 'XYZ2';$/;&quot;   v
test2_var3      input.sql       /^      test2_var3        INTEGER := 2;$/;&quot;     v
</pre>
<p>tagging code including a user-defined written in JavaScript:</p> 
<pre>-- Derived from https://github.com/plv8/plv8/blob/r3.0alpha/sql/plv8.sql
CREATE FUNCTION test(keys text[], vals text[]) RETURNS text AS
$$
        var o = {};
        for (var i = 0; i &lt; keys.length; i++)
                o[keys[i]] = vals[i];
        return JSON.stringify(o);
$$
LANGUAGE plv8 IMMUTABLE STRICT;
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+{guest} input.sql&quot;</p> 
<pre>test    input.sql       /^CREATE FUNCTION test(keys text[], vals text[]) RETURNS text AS$/;&quot;    f
o       input.sql       /^      var o = {};$/;&quot; v
</pre>
<h2>KNOWN BUGS</h2>
<p>Escape sequences (<i>''</i>) in a string literal may make a guest parser confused.</p> <h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7)</p> <h2>REFERENCES</h2>
<dl> 
<dt>[PL]</dt> 
<dd>PostgreSQL 9.5.25 Documentation, &quot;Chapter 39. Procedural Languages&quot;, &lt;https://www.postgresql.org/docs/9.5/xplang.html&gt;</dd> 
<dt>[GH3006]</dt> 
<dd>@bagl's comment submitted to &lt;https://github.com/universal-ctags/ctags/issues/3006&gt;</dd>
</dl>
