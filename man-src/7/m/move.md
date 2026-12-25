---
title: "move(7)"
name: "move"
section: "7"
letter: "m"
url: "/docs/linux/man/7-move/"
description: "move – position a cursor"
---

<p>MOVE – position a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>MOVE [ direction ] [ FROM | IN ] cursor_name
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
<p><b>MOVE</b> repositions a cursor without retrieving any data. <b>MOVE</b> works exactly like the <b>FETCH</b> command, except it only positions the cursor and does not return rows.</p>
<p>The parameters for the <b>MOVE</b> command are identical to those of the <b>FETCH</b> command; refer to <b><a href="/docs/linux/man/7-fetch/">FETCH</a></b>(7) for details on syntax and usage.</p> <h2>OUTPUTS</h2>
<p>On successful completion, a <b>MOVE</b> command returns a command tag of the form</p>
 <pre>MOVE <i>count</i></pre> <p>The <i>count</i> is the number of rows that a <b>FETCH</b> command with the same parameters would have returned (possibly zero).</p> <h2>EXAMPLES</h2> <pre>BEGIN WORK;
DECLARE liahona CURSOR FOR SELECT * FROM films;
-- Skip the first 5 rows:
MOVE FORWARD 5 IN liahona;
MOVE 5
-- Fetch the 6th row from the cursor liahona:
FETCH 1 FROM liahona;
 code  | title  | did | date_prod  |  kind  |  len
-------+--------+-----+------------+--------+-------
 P_303 | 48 Hrs | 103 | 1982-10-22 | Action | 01:37
(1 row)
-- Close the cursor liahona and end the transaction:
CLOSE liahona;
COMMIT WORK;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>MOVE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-close/">CLOSE</a></b>(7), <b><a href="/docs/linux/man/7-declare/">DECLARE</a></b>(7), <b><a href="/docs/linux/man/7-fetch/">FETCH</a></b>(7)</p>
