---
title: "Alzabo::FAQ(3)"
name: "alzabo-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-faq/"
description: "Alzabo::FAQ – Frequently Asked Questions"
---

<p>Alzabo::FAQ – Frequently Asked Questions</p> <h3>How can I generate the SQL to turn one schema into another?</h3>
<p>Assuming you have schema objects representing these already created (through reverse engineering for example) <b>and</b> both schemas are for the same RDBMS, you can simply do this:</p>

<pre> my @sql = $schema1-&gt;rules-&gt;schema_diff( old =&gt; $schema1, new =&gt; $schema2 );
</pre>
<p>The @sql array will contain all the SQL statements necessary to transform the schema in $schema1 into the schema in $schema2.</p>
<p>If you want to sync a schema object to the current state of the RDBMS backend's schema, check out the &quot;Alzabo::Create::Schema-&gt;sync_backend&quot; method.</p> <h3>How can I make a local copy of the documentation as HTML?</h3>
<p>Alzabo comes with a script called &quot;make_html_docs.pl&quot;. It takes three arguments. The first is the source file directory root. The second is the target directory. The last is the absolute URL path that this target directory represents. If you have perl 5.6.0 or greated installed, it is recommended that you use it to run this script as the Pod::Html module included with more recent Perls does a much better job of making HTML.</p>
<p>If you were in the root of the source directory you might run this as:</p>

<pre> perl ./make_html_docs.pl ./lib /usr/local/apache/htdocs/Alzabo_docs /Alzabo_docs
</pre>
<p>The script will create an index.html file as well as turning the documentation into HTML.</p> <h3>How can I optimize memory usage under mod_perl?</h3>
<p>You should simply preload the Alzabo::Runtime module (which loads all the other modules it needs).</p>
<p>In addition, if you are using Alzabo::MethodMaker, make sure it runs in the parent. This module can create a lot of methods on the fly and each method eats up some memory.</p>
<p>Finally, you can preload one or more schema objects. The easiest way to do this is to simply pass its name to Alzabo::Runtime when you use it, like this:</p>

<pre>  use Alzabo::Runtime qw( schema1 schema2 );
</pre> <h3>How can I get objects for tables linked via the Mason GUI?</h3>
<p>For example, if I have a websites2categories table which maps a list of categories that a given web site should display -- and uses website_id and category_id in a 1..n relationship -- what is the proper way to set that up in the GUI and then in my code?</p>
<p>In the GUI, you can simply create a relationship from websites to categories, and declare it n..n. Alzabo will automatically create a table called websites_categories, and you're free to change the name to whatever you want.</p>
<p>Then if you use &quot;Alzabo::MethodMaker&quot;, Alzabo will see that you have a table with 2 cols, both of which are part of the PK, and that it has 1..n relationships with 2 other tables, and it will create the appropriate methods.</p>
<p>You can see what methods are being created by setting the &quot;ALZABO_DEBUG&quot; environment variable to &quot;METHODMAKER&quot; before loading Alzabo::MethodMaker. It'll spit everything out to STDERR. There's also the generated documentation, which is available via the &quot;docs_as_pod()&quot; schema method after MethodMaker does its thing.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
