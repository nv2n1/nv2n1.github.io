---
title: "SQL::Translator::Producer(3)"
name: "sql-translator-producer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer/"
description: "SQL::Translator::Producer – describes how to write a producer"
---

<p>SQL::Translator::Producer – describes how to write a producer</p> <h2>DESCRIPTION</h2>
<p>Producer modules designed to be used with SQL::Translator need to implement a single function, called <b>produce</b>. <b>produce</b> will be called with the SQL::Translator object from which it is expected to retrieve the SQL::Translator::Schema object which has been populated by the parser. It is expected to return a string.</p> <h2>METHODS</h2>
<dl> 
<dt>produce</dt> 
 
<dt>create_table($table)</dt> 
 
<dt>create_field($field)</dt> 
 
<dt>create_view($view)</dt> 
 
<dt>create_index($index)</dt> 
 
<dt>create_constraint($constraint)</dt> 
 
<dt>create_trigger($trigger)</dt> 
 
<dt>alter_field($from_field, $to_field)</dt> 
 
<dt>add_field($table, $new_field)</dt> 
 
<dt>drop_field($table, $old_field)</dt> 

</dl> <h2>AUTHORS</h2>
<p>Darren Chamberlain &lt;darren@cpan.org&gt;, Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), SQL::Translator, SQL::Translator::Schema.</p>
