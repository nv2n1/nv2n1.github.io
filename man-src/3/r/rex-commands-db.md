---
title: "Rex::Commands::DB(3)"
name: "rex-commands-db"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-db/"
description: "Rex::Commands::DB – Simple Database Access"
---

<p>Rex::Commands::DB – Simple Database Access</p> <h2>DESCRIPTION</h2>
<p>This module gives you simple access to a database. Currently <i>select</i>, <i>delete</i>, <i>insert</i> and <i>update</i> is supported.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::DB {
                  dsn    =&gt; "DBI:mysql:database=test;host=dbhost",
                  user    =&gt; "username",
                  password =&gt; "password",
                };
 task "list", sub {
   my @data = db select =&gt; {
            fields =&gt; "*",
            from  =&gt; "table",
            where  =&gt; "enabled=1",
          };
  db insert =&gt; "table", {
           field1 =&gt; "value1",
            field2 =&gt; "value2",
            field3 =&gt; 5,
          };
  db update =&gt; "table", {
              set =&gt; {
                field1 =&gt; "newvalue",
                field2 =&gt; "newvalue2",
              },
              where =&gt; "id=5",
           };
  db delete =&gt; "table", {
            where =&gt; "id &lt; 5",
          };
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>db</h3>
<p>Do a database action.</p>

<pre> my @data = db select =&gt; {
          fields =&gt; &quot;*&quot;,
          from  =&gt; &quot;table&quot;,
          where  =&gt; &quot;host='myhost'&quot;,
        };
 db insert =&gt; &quot;table&quot;, {
          field1 =&gt; &quot;value1&quot;,
          field2 =&gt; &quot;value2&quot;,
          field3 =&gt; 5,
        };
 db update =&gt; &quot;table&quot;, {
            set =&gt; {
              field1 =&gt; &quot;newvalue&quot;,
              field2 =&gt; &quot;newvalue2&quot;,
            },
            where =&gt; &quot;id=5&quot;,
         };
 db delete =&gt; &quot;table&quot;, {
          where =&gt; &quot;id &lt; 5&quot;,
        };
</pre>
