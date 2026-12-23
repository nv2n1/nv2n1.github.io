---
title: "ctags-universal-json-output(5)"
name: "ctags-universal-json-output"
section: "5"
letter: "c"
url: "/docs/linux/man/5-ctags-universal-json-output/"
description: "ctags-json-output – JSON based ctags output"
---

<p>ctags-json-output - JSON based ctags output</p> <h2>SYNOPSIS</h2>
<pre><code>ctags --output-format=json ...</code></pre><h2>DESCRIPTION</h2>
<p>Universal Ctags supports JSON &lt;https://www.json.org/&gt; (strictly speaking JSON Lines &lt;https://jsonlines.org/&gt;) output format if the ctags executable is built with <b>libjansson</b>. JSON output goes to standard output by default.</p> <h2>FORMAT</h2>
<p>Each JSON line represents a tag.</p> 
<pre>$ ctags --extras=+p --output-format=json --fields=-s input.py
{&quot;_type&quot;: &quot;ptag&quot;, &quot;name&quot;: &quot;JSON_OUTPUT_VERSION&quot;, &quot;path&quot;: &quot;1.0&quot;, &quot;pattern&quot;: &quot;in development&quot;}
{&quot;_type&quot;: &quot;ptag&quot;, &quot;name&quot;: &quot;TAG_FILE_SORTED&quot;, &quot;path&quot;: &quot;1&quot;, &quot;pattern&quot;: &quot;0=unsorted, 1=sorted, 2=foldcase&quot;}
...
{&quot;_type&quot;: &quot;tag&quot;, &quot;name&quot;: &quot;Klass&quot;, &quot;path&quot;: &quot;/tmp/input.py&quot;, &quot;pattern&quot;: &quot;/^class Klass:$/&quot;, &quot;language&quot;: &quot;Python&quot;, &quot;kind&quot;: &quot;class&quot;}
{&quot;_type&quot;: &quot;tag&quot;, &quot;name&quot;: &quot;method&quot;, &quot;path&quot;: &quot;/tmp/input.py&quot;, &quot;pattern&quot;: &quot;/^    def method(self):$/&quot;, &quot;language&quot;: &quot;Python&quot;, &quot;kind&quot;: &quot;member&quot;, &quot;scope&quot;: &quot;Klass&quot;, &quot;scopeKind&quot;: &quot;class&quot;}
...
</pre>
<p>A key not starting with <b>_</b> is mapped to a field of ctags. &quot;<b>--output-format=json --list-fields</b>&quot; options list the fields.</p>
<p>A key starting with <b>_</b> represents meta information of the JSON line. Currently only <b>_type</b> key is used. If the value for the key is <b>tag</b>, the JSON line represents a regular tag. If the value is <b>ptag</b>, the line represents a pseudo-tag.</p>
<p>The output format can be changed in the future. <b>JSON_OUTPUT_VERSION</b> pseudo-tag provides a change client-tools to handle the changes. Current version is &quot;1.0&quot;. A client-tool can extract the version with <b>path</b> key from the pseudo-tag.</p>
<p>The JSON output format is newly designed and has no limitation found in the default tags file format.</p> <ul> <li>The values for <b>kind</b> key are represented in long-name flags. No one-letter is here.</li> <li>Scope names and scope kinds have distinguished keys: <b>scope</b> and <b>scopeKind</b>. They are combined in the default tags file format.</li>
</ul><h2>DATA TYPE USED IN A FIELD</h2>
<p>Values for the most of all keys are represented in JSON string type. However, some of them are represented in string, integer, and/or boolean type.</p>
<p>&quot;<b>--output-format=json --list-fields</b>&quot; options show What kind of data type used in a field of JSON.</p> 
<pre>$ ctags --output-format=json --list-fields
#LETTER NAME           ENABLED LANGUAGE         JSTYPE FIXED DESCRIPTION
F       input          yes     NONE             s--    no    input file
...
P       pattern        yes     NONE             s-b    no    pattern
...
f       file           yes     NONE             --b    no    File-restricted scoping
...
e       end            no      NONE             -i-    no    end lines of various items
...
</pre>
<p><b>JSTYPE</b> column shows the data types.</p> <dl> 
<dt><b>'<b>s</b>'</b></dt> 
<dd>string</dd> 
<dt><b>'<b>i</b>'</b></dt> 
<dd>integer</dd> 
<dt><b>'<b>b</b>'</b></dt> 
<dd>boolean (true or false)</dd>
</dl><p>For an example, the value for <b>pattern</b> field of ctags takes a string or a boolean value.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New key <b>kindName</b> for <b>TAG_ROLE_DESCRIPTION</b> pseudo tag <p><b>kindName</b> is added to store the name of the kind in <b>TAG_ROLE_DESCRIPTION</b> pseudo tags.</p> <p>In 0.0, a &quot;TAG_ROLE_DESCRIPTION&quot; pseudo tag was printed like:</p> </dd>
</dl> 
<pre>{&quot;_type&quot;: &quot;ptag&quot;, &quot;name&quot;: &quot;TAG_ROLE_DESCRIPTION&quot;,
                  &quot;parserName&quot;: &quot;LANG!KIND&quot;, }
</pre>
<p>In 1.0, it is printed like:</p> 
<pre>{&quot;_type&quot;: &quot;ptag&quot;, &quot;name&quot;: &quot;TAG_ROLE_DESCRIPTION&quot;,
                  &quot;parserName&quot;: &quot;LANG&quot;,
                  &quot;kindName&quot;: &quot;KIND&quot;,  }
</pre>
<h2>SEE ALSO</h2>
<p>ctags(1), tags(5), ctags-client-tools(7)</p>
