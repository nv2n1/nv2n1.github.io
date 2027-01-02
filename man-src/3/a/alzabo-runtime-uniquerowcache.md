---
title: "Alzabo::Runtime::UniqueRowCache(3)"
name: "alzabo-runtime-uniquerowcache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-uniquerowcache/"
description: "Alzabo::Runtime::UniqueRowCache – Implements a row cache for Alzabo"
---

<p>Alzabo::Runtime::UniqueRowCache – Implements a row cache for Alzabo</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::UniqueRowCache;
  Alzabo::Runtime::UniqueRowCache-&gt;clear();</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple caching mechanism for &quot;Alzabo::Runtime::Row&quot; objects that tries to ensure that for there is never more than one row object in memory for a given database row.</p>
<p>To use it, simply load it.</p>
<p>It can be foiled through the use of &quot;Storable&quot; or other &quot;deep magic&quot; cloning code, like in the &quot;Clone&quot; module.</p>
<p>The cache is a simple hash kept in memory. If you use this module, you are responsible for clearing the cache as needed. The only time it is cleared automatically is when a table update or delete is performed, in which case all cached rows for that table are cleared.</p>
<p>In a persistent environment like mod_perl, you should clear the cache on a regular basis in order to prevent the cache from getting out of sync with the database. A good way to do this is to clear it at the start of every request.</p> <h2>METHODS</h2>
<p>All methods provided are class methods.</p>
<ul> <li>clear <p>This clears the entire cache</p> </li> <li>clear_table( $table_object ) <p>Given a table object, this method clears all the cached rows from that table.</p> </li> <li>row_in_cache( $table_name, $row_id ) <p>Given a table <i>name</i> and a row id, as returned by the &quot;Alzabo::Runtime::Row-&gt;id_as_string&quot; method, this method returns the matching row from the cache, if it exists. Otherwise it returns undef.</p> </li> <li>delete_from_cache( $table_name, $row_id ) <p>Given a table <i>name</i> and a row id, as returned by the &quot;Alzabo::Runtime::Row-&gt;id_as_string&quot; method, this method returns the matching row from the cache.</p> </li> <li>write_to_cache( $row_object ) <p>Given a row object, this method stores it in the cache.</p> </li>
</ul> <h2>AVOIDING THE CACHE</h2>
<p>If you want to not cache a row, then you can pass the &quot;no_cache&quot; parameter to any table or schema method that creates a new row object or a cursor, such as &quot;Alzabo::Runtime::Table-&gt;insert()&quot;, &quot;Alzabo::Runtime::Table-&gt;rows_where()&quot;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
