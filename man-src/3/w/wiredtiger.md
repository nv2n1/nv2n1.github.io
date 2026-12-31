---
title: "wiredtiger(3)"
name: "wiredtiger"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiredtiger/"
description: "WiredTigerGetting Started with the API – WiredTiger applications will generally use the following classes to access and manage data:"
---

<p>WiredTigerGetting Started with the API <br/> - WiredTiger applications will generally use the following classes to access and manage data:</p>
<ul> <li>a <b>WT_CONNECTION</b> represents a connection to a database. Most applications will only open one connection to a database for each process. All methods in <b>WT_CONNECTION</b> are thread safe.</li> <li>a <b>WT_SESSION</b> represents a context in which database operations are performed. Sessions are opened on a specified connection, and applications must open a single session for each thread accessing the database.</li> <li>a <b>WT_CURSOR</b> represents a cursor over a collection of data. Cursors are opened in the context of a session (which may have an associated transaction), and can query and update records. In the common case, a cursor is used to access records in a table. However, cursors can be used on subsets of tables (such as a single column or a projection of multiple columns), as an interface to statistics, configuration data or application-specific data sources.</li>
</ul>
<p>Handles and operations are <b>configured using strings</b>, which keeps the set of methods in the API relatively small and makes the interface very similar regardless of the programming language used in the application. WiredTiger supports the C, C++, Java and Python programming languages (among others).</p>
<p>By default, WiredTiger works as a traditional key/value store, where the keys and values are raw byte arrays accessed using a <b>WT_ITEM</b> structure. Keys and values may be up to (4GB - 512B) bytes in size, but depending on how <b>WT_SESSION::create</b> 'maximum item sizes' are configured, large key and value items will be stored on overflow pages.</p>
<p>WiredTiger also supports a <b>schema layer</b> so that keys and values types can be chosen from a list, or composite keys or values made up of columns with any combination of types. The size (4GB - 512B) byte limit on keys and values still applies.</p>
<p>All applications that use WiredTiger will be structured roughly as follows. The code below is taken from the complete example program <b>ex_access.c</b>.</p> <h2>Connecting to a database</h2>
<p>To access a database, first open a connection and create a session handle for the single thread accessing the database:</p>

<pre>    WT_CONNECTION *conn;
    WT_CURSOR *cursor;
    WT_SESSION *session;
    const char *key, *value;
    int ret;
    /* Open a connection to the database, creating it if necessary. */
    error_check(wiredtiger_open(home, NULL, &quot;create&quot;, &amp;conn));
    /* Open a session handle for the database. */
    error_check(conn-&gt;open_session(conn, NULL, NULL, &amp;session));</pre>
<p> <br/> The configuration string 'create'<b> is passed to </b><b>wiredtiger_open</b><b> to indicate the database should be created if it does not already exist.</b></p>
<p>The code block above also shows simple error handling with <b>wiredtiger_strerror</b> (a function that returns a string describing an error code passed as its argument). More complex error handling can be configured by passing an implementation of <b>WT_EVENT_HANDLER</b> to <b>wiredtiger_open</b> or <b>WT_CONNECTION::open_session</b>.</p> <h2>Creating a table</h2>
<p>Create a table we can use to store data:</p>

<pre>    error_check(session-&gt;create(session, &quot;table:access&quot;, &quot;key_format=S,value_format=S&quot;));</pre>
<p> <br/> This call creates a table called 'access'<b>, configured to use strings for its key and value columns. (See </b><b>Schema, Columns, Column Groups, Indices and Projections</b><b> for more information on tables with other types of key and value columns.)</b></p> <h2>Accessing data with cursors</h2>
<p>Now that we have a table, we open a cursor to perform some operations on it:</p>

<pre>    error_check(session-&gt;open_cursor(session, &quot;table:access&quot;, NULL, NULL, &amp;cursor));</pre>
<p> <br/> Here, the string 'table:access'<b> specifies that we are opening the cursor on the table named 'access'</b>.</p>
<p>Then we insert a new row into the table. The <b>WT_CURSOR::set_key</b> and <b>WT_CURSOR::set_value</b> calls put the application's key and value into the cursor, respectively. The <b>WT_CURSOR::insert</b> call creates a record containing that value and inserts it into the table.</p>

<pre>    cursor-&gt;set_key(cursor, &quot;key1&quot;); /* Insert a record. */
    cursor-&gt;set_value(cursor, &quot;value1&quot;);
    error_check(cursor-&gt;insert(cursor));</pre>
<p> <br/> Now we iterate through all of the records in the table, printing them out as we go:</p>

<pre>    error_check(cursor-&gt;reset(cursor)); /* Restart the scan. */
    while ((ret = cursor-&gt;next(cursor)) == 0) {
        error_check(cursor-&gt;get_key(cursor, &amp;key));
        error_check(cursor-&gt;get_value(cursor, &amp;value));
        printf(&quot;Got record: %s : %s0, key, value);
    }
    scan_end_check(ret == WT_NOTFOUND); /* Check for end-of-table. */</pre>
<p> <br/> Note that the key and value parts of the records are returned as C strings because the table was created that way (even if it was created by a previous run of the example). No data extraction or conversion is required in the application.</p>
<p>Because the cursor was positioned in the table after the <b>WT_CURSOR::insert</b> call, we had to re-position it using the <b>WT_CURSOR::reset</b> call; if we weren't using the cursor for the call to <b>WT_CURSOR::insert</b> above, this loop would simplify to:</p>

<pre>while ((ret = cursor-&gt;next(cursor)) == 0) {
        ...
}</pre> <h2>Closing handles</h2>
<p>Lastly, we close the connection, which implicitly closes the cursor and session handles:</p>

<pre>    error_check(conn-&gt;close(conn, NULL)); /* Close all handles. */</pre>
