---
title: "fetch(7)"
name: "fetch"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fetch/"
description: "fetch – retrieve rows from a query using a cursor"
---

<p>FETCH – retrieve rows from a query using a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>FETCH [ direction ] [ FROM | IN ] cursor_name
where direction can be one of:
    NEXT
    PRIOR
    FIRST
    LAST
    ABSOLUTE count
    RELATIVE count
    count
    ALL
    FORWARD
    FORWARD count
    FORWARD ALL
    BACKWARD
    BACKWARD count
    BACKWARD ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>FETCH</b> retrieves rows using a previously-created cursor.</p>
<p>A cursor has an associated position, which is used by <b>FETCH</b>. The cursor position can be before the first row of the query result, on any particular row of the result, or after the last row of the result. When created, a cursor is positioned before the first row. After fetching some rows, the cursor is positioned on the row most recently retrieved. If <b>FETCH</b> runs off the end of the available rows then the cursor is left positioned after the last row, or before the first row if fetching backward. <b>FETCH ALL</b> or <b>FETCH BACKWARD ALL</b> will always leave the cursor positioned after the last row or before the first row.</p>
<p>The forms NEXT, PRIOR, FIRST, LAST, ABSOLUTE, RELATIVE fetch a single row after moving the cursor appropriately. If there is no such row, an empty result is returned, and the cursor is left positioned before the first row or after the last row as appropriate.</p>
<p>The forms using FORWARD and BACKWARD retrieve the indicated number of rows moving in the forward or backward direction, leaving the cursor positioned on the last-returned row (or after/before all rows, if the <i>count</i> exceeds the number of rows available).</p>
<p>RELATIVE 0, FORWARD 0, and BACKWARD 0 all request fetching the current row without moving the cursor, that is, re-fetching the most recently fetched row. This will succeed unless the cursor is positioned before the first row or after the last row; in which case, no row is returned.</p>

<p><br/>
<b>Note</b>
</p><p>This page describes usage of cursors at the SQL command level. If you are trying to use cursors inside a PL/pgSQL function, the rules are different — see Section 41.7.3.</p>
 <h2>PARAMETERS</h2>
<p><i>direction</i></p>
<p><i>direction</i> defines the fetch direction and number of rows to fetch. It can be one of the following:</p><p>NEXT</p>
<p>Fetch the next row. This is the default if <i>direction</i> is omitted.</p>
<p>PRIOR</p>
<p>Fetch the prior row.</p>
<p>FIRST</p>
<p>Fetch the first row of the query (same as ABSOLUTE 1).</p>
<p>LAST</p>
<p>Fetch the last row of the query (same as ABSOLUTE -1).</p>
<p>ABSOLUTE <i>count</i></p>
<p>Fetch the <i>count</i>'th row of the query, or the abs(<i>count</i>)'th row from the end if <i>count</i> is negative. Position before first row or after last row if <i>count</i> is out of range; in particular, ABSOLUTE 0 positions before the first row.</p>
<p>RELATIVE <i>count</i></p>
<p>Fetch the <i>count</i>'th succeeding row, or the abs(<i>count</i>)'th prior row if <i>count</i> is negative. RELATIVE 0 re-fetches the current row, if any.</p>
<p><i>count</i></p>
<p>Fetch the next <i>count</i> rows (same as FORWARD <i>count</i>).</p>
<p>ALL</p>
<p>Fetch all remaining rows (same as FORWARD ALL).</p>
<p>FORWARD</p>
<p>Fetch the next row (same as NEXT).</p>
<p>FORWARD <i>count</i></p>
<p>Fetch the next <i>count</i> rows. FORWARD 0 re-fetches the current row.</p>
<p>FORWARD ALL</p>
<p>Fetch all remaining rows.</p>
<p>BACKWARD</p>
<p>Fetch the prior row (same as PRIOR).</p>
<p>BACKWARD <i>count</i></p>
<p>Fetch the prior <i>count</i> rows (scanning backwards). BACKWARD 0 re-fetches the current row.</p>
<p>BACKWARD ALL</p>
<p>Fetch all prior rows (scanning backwards).</p> <p><i>count</i></p>
<p><i>count</i> is a possibly-signed integer constant, determining the location or number of rows to fetch. For FORWARD and BACKWARD cases, specifying a negative <i>count</i> is equivalent to changing the sense of FORWARD and BACKWARD.</p>
<p><i>cursor_name</i></p>
<p>An open cursor's name.</p> <h2>OUTPUTS</h2>
<p>On successful completion, a <b>FETCH</b> command returns a command tag of the form</p>
 <pre>FETCH <i>count</i></pre> <p>The <i>count</i> is the number of rows fetched (possibly zero). Note that in psql, the command tag will not actually be displayed, since psql displays the fetched rows instead.</p> <h2>NOTES</h2>
<p>The cursor should be declared with the SCROLL option if one intends to use any variants of <b>FETCH</b> other than <b>FETCH NEXT</b> or <b>FETCH FORWARD</b> with a positive count. For simple queries PostgreSQL will allow backwards fetch from cursors not declared with SCROLL, but this behavior is best not relied on. If the cursor is declared with NO SCROLL, no backward fetches are allowed.</p>
<p>ABSOLUTE fetches are not any faster than navigating to the desired row with a relative move: the underlying implementation must traverse all the intermediate rows anyway. Negative absolute fetches are even worse: the query must be read to the end to find the last row, and then traversed backward from there. However, rewinding to the start of the query (as with FETCH ABSOLUTE 0) is fast.</p>
<p><b>DECLARE</b> is used to define a cursor. Use <b>MOVE</b> to change cursor position without retrieving data.</p> <h2>EXAMPLES</h2>
<p>The following example traverses a table using a cursor:</p>
 <pre>BEGIN WORK;
-- Set up a cursor:
DECLARE liahona SCROLL CURSOR FOR SELECT * FROM films;
-- Fetch the first 5 rows in the cursor liahona:
FETCH FORWARD 5 FROM liahona;
 code  |          title          | did | date_prod  |   kind   |  len
-------+-------------------------+-----+------------+----------+-------
 BL101 | The Third Man           | 101 | 1949-12-23 | Drama    | 01:44
 BL102 | The African Queen       | 101 | 1951-08-11 | Romantic | 01:43
 JL201 | Une Femme est une Femme | 102 | 1961-03-12 | Romantic | 01:25
 P_301 | Vertigo                 | 103 | 1958-11-14 | Action   | 02:08
 P_302 | Becket                  | 103 | 1964-02-03 | Drama    | 02:28
-- Fetch the previous row:
FETCH PRIOR FROM liahona;
 code  |  title  | did | date_prod  |  kind  |  len
-------+---------+-----+------------+--------+-------
 P_301 | Vertigo | 103 | 1958-11-14 | Action | 02:08
-- Close the cursor and end the transaction:
CLOSE liahona;
COMMIT WORK;</pre> <h2>COMPATIBILITY</h2>
<p>The SQL standard defines <b>FETCH</b> for use in embedded SQL only. The variant of <b>FETCH</b> described here returns the data as if it were a <b>SELECT</b> result rather than placing it in host variables. Other than this point, <b>FETCH</b> is fully upward-compatible with the SQL standard.</p>
<p>The <b>FETCH</b> forms involving FORWARD and BACKWARD, as well as the forms FETCH <i>count</i> and FETCH ALL, in which FORWARD is implicit, are PostgreSQL extensions.</p>
<p>The SQL standard allows only FROM preceding the cursor name; the option to use IN, or to leave them out altogether, is an extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-close/">CLOSE</a></b>(7), <b><a href="/docs/linux/man/7-declare/">DECLARE</a></b>(7), <b><a href="/docs/linux/man/7-move/">MOVE</a></b>(7)</p>
