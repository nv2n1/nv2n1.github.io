---
title: "NetSDS::Util::FileImport(3)"
name: "netsds-util-fileimport"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-fileimport/"
description: "NetSDS::Util::FileImport – import table structure from file"
---

<p>NetSDS::Util::FileImport – import table structure from file</p> <h2>SYNOPSIS</h2>
<pre><code>use NetSDS::Util::FileImport</code></pre> <h2>CLASS API</h2>
<dl> 
<dt><b>import_table()</b> - import table data from file</dt> 
<dd>takes $content of a file, $pre_parse (true or false it means: return all table or only 5 first rows <p>params it could be 	patterns =&gt; { qr#name#i =&gt; { qr#last#i =&gt; 'last_name', qr#first#i =&gt; 'first_name' } } separator =&gt; could be ,;\t: 	fields =&gt; [ email last_name ] substitute =&gt; { E-mail =&gt; email, Last Name =&gt; last_name, .. }</p> <p>Depends of a params parse would be different</p> <p>Returns a structure like this 	[ { last_name =&gt; undef, first_name =&gt; yana, ... }, { last_name =&gt; kornienko, first_name =&gt; test, ... } .. ]</p> </dd>
</dl>
