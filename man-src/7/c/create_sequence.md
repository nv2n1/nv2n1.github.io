---
title: "create_sequence(7)"
name: "create_sequence"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_sequence/"
description: "create_sequence – define a new sequence generator"
---

<p>CREATE_SEQUENCE – define a new sequence generator</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ { TEMPORARY | TEMP } | UNLOGGED ] SEQUENCE [ IF NOT EXISTS ] name
    [ AS data_type ]
    [ INCREMENT [ BY ] increment ]
    [ MINVALUE minvalue | NO MINVALUE ] [ MAXVALUE maxvalue | NO MAXVALUE ]
    [ [ NO ] CYCLE ]
    [ START [ WITH ] start ]
    [ CACHE cache ]
    [ OWNED BY { table_name.column_name | NONE } ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE SEQUENCE</b> creates a new sequence number generator. This involves creating and initializing a new special single-row table with the name <i>name</i>. The generator will be owned by the user issuing the command.</p>
<p>If a schema name is given then the sequence is created in the specified schema. Otherwise it is created in the current schema. Temporary sequences exist in a special schema, so a schema name cannot be given when creating a temporary sequence. The sequence name must be distinct from the name of any other relation (table, sequence, index, view, materialized view, or foreign table) in the same schema.</p>
<p>After a sequence is created, you use the functions <b>nextval</b>, <b>currval</b>, and <b>setval</b> to operate on the sequence. These functions are documented in Section 9.17.</p>
<p>Although you cannot update a sequence directly, you can use a query like:</p>
 <pre>SELECT * FROM <i>name</i>;</pre> <p>to examine the parameters and current state of a sequence. In particular, the last_value field of the sequence shows the last value allocated by any session. (Of course, this value might be obsolete by the time it's printed, if other sessions are actively doing <b>nextval</b> calls.)</p> <h2>PARAMETERS</h2>
<p>TEMPORARY or TEMP</p>
<p>If specified, the sequence object is created only for this session, and is automatically dropped on session exit. Existing permanent sequences with the same name are not visible (in this session) while the temporary sequence exists, unless they are referenced with schema-qualified names.</p>
<p>UNLOGGED</p>
<p>If specified, the sequence is created as an unlogged sequence. Changes to unlogged sequences are not written to the write-ahead log. They are not crash-safe: an unlogged sequence is automatically reset to its initial state after a crash or unclean shutdown. Unlogged sequences are also not replicated to standby servers.</p><p>Unlike unlogged tables, unlogged sequences do not offer a significant performance advantage. This option is mainly intended for sequences associated with unlogged tables via identity columns or serial columns. In those cases, it usually wouldn't make sense to have the sequence WAL-logged and replicated but not its associated table.</p> <p>IF NOT EXISTS</p>
<p>Do not throw an error if a relation with the same name already exists. A notice is issued in this case. Note that there is no guarantee that the existing relation is anything like the sequence that would have been created — it might not even be a sequence.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the sequence to be created.</p>
<p><i>data_type</i></p>
<p>The optional clause AS <i>data_type</i> specifies the data type of the sequence. Valid types are smallint, integer, and bigint. bigint is the default. The data type determines the default minimum and maximum values of the sequence.</p>
<p><i>increment</i></p>
<p>The optional clause INCREMENT BY <i>increment</i> specifies which value is added to the current sequence value to create a new value. A positive value will make an ascending sequence, a negative one a descending sequence. The default value is 1.</p>
<p><i>minvalue</i> <br/> NO MINVALUE</p>
<p>The optional clause MINVALUE <i>minvalue</i> determines the minimum value a sequence can generate. If this clause is not supplied or <b>NO MINVALUE</b> is specified, then defaults will be used. The default for an ascending sequence is 1. The default for a descending sequence is the minimum value of the data type.</p>
<p><i>maxvalue</i> <br/> NO MAXVALUE</p>
<p>The optional clause MAXVALUE <i>maxvalue</i> determines the maximum value for the sequence. If this clause is not supplied or <b>NO MAXVALUE</b> is specified, then default values will be used. The default for an ascending sequence is the maximum value of the data type. The default for a descending sequence is -1.</p>
<p>CYCLE <br/> NO CYCLE</p>
<p>The CYCLE option allows the sequence to wrap around when the <i>maxvalue</i> or <i>minvalue</i> has been reached by an ascending or descending sequence respectively. If the limit is reached, the next number generated will be the <i>minvalue</i> or <i>maxvalue</i>, respectively.</p><p>If NO CYCLE is specified, any calls to <b>nextval</b> after the sequence has reached its maximum value will return an error. If neither CYCLE or NO CYCLE are specified, NO CYCLE is the default.</p> <p><i>start</i></p>
<p>The optional clause START WITH <i>start</i> allows the sequence to begin anywhere. The default starting value is <i>minvalue</i> for ascending sequences and <i>maxvalue</i> for descending ones.</p>
<p><i>cache</i></p>
<p>The optional clause CACHE <i>cache</i> specifies how many sequence numbers are to be preallocated and stored in memory for faster access. The minimum value is 1 (only one value can be generated at a time, i.e., no cache), and this is also the default.</p>
<p>OWNED BY <i>table_name</i>.<i>column_name</i> <br/> OWNED BY NONE</p>
<p>The OWNED BY option causes the sequence to be associated with a specific table column, such that if that column (or its whole table) is dropped, the sequence will be automatically dropped as well. The specified table must have the same owner and be in the same schema as the sequence. OWNED BY NONE, the default, specifies that there is no such association.</p> <h2>NOTES</h2>
<p>Use <b>DROP SEQUENCE</b> to remove a sequence.</p>
<p>Sequences are based on bigint arithmetic, so the range cannot exceed the range of an eight-byte integer (-9223372036854775808 to 9223372036854775807).</p>
<p>Because <b>nextval</b> and <b>setval</b> calls are never rolled back, sequence objects cannot be used if “gapless” assignment of sequence numbers is needed. It is possible to build gapless assignment by using exclusive locking of a table containing a counter; but this solution is much more expensive than sequence objects, especially if many transactions need sequence numbers concurrently.</p>
<p>Unexpected results might be obtained if a <i>cache</i> setting greater than one is used for a sequence object that will be used concurrently by multiple sessions. Each session will allocate and cache successive sequence values during one access to the sequence object and increase the sequence object's last_value accordingly. Then, the next <i>cache</i>-1 uses of <b>nextval</b> within that session simply return the preallocated values without touching the sequence object. So, any numbers allocated but not used within a session will be lost when that session ends, resulting in “holes” in the sequence.</p>
<p>Furthermore, although multiple sessions are guaranteed to allocate distinct sequence values, the values might be generated out of sequence when all the sessions are considered. For example, with a <i>cache</i> setting of 10, session A might reserve values 1..10 and return <b>nextval</b>=1, then session B might reserve values 11..20 and return <b>nextval</b>=11 before session A has generated <b>nextval</b>=2. Thus, with a <i>cache</i> setting of one it is safe to assume that <b>nextval</b> values are generated sequentially; with a <i>cache</i> setting greater than one you should only assume that the <b>nextval</b> values are all distinct, not that they are generated purely sequentially. Also, last_value will reflect the latest value reserved by any session, whether or not it has yet been returned by <b>nextval</b>.</p>
<p>Another consideration is that a <b>setval</b> executed on such a sequence will not be noticed by other sessions until they have used up any preallocated values they have cached.</p> <h2>EXAMPLES</h2>
<p>Create an ascending sequence called serial, starting at 101:</p>
 <pre>CREATE SEQUENCE serial START 101;</pre> <p>Select the next number from this sequence:</p>
 <pre>SELECT nextval('serial');
 nextval
---------
     101</pre> <p>Select the next number from this sequence:</p>
 <pre>SELECT nextval('serial');
 nextval
---------
     102</pre> <p>Use this sequence in an <b>INSERT</b> command:</p>
 <pre>INSERT INTO distributors VALUES (nextval('serial'), 'nothing');</pre> <p>Update the sequence value after a <b>COPY FROM</b>:</p>
 <pre>BEGIN;
COPY distributors FROM 'input_file';
SELECT setval('serial', max(id)) FROM distributors;
END;</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE SEQUENCE</b> conforms to the SQL standard, with the following exceptions:</p>

<p>•Obtaining the next value is done using the <b>nextval()</b> function instead of the standard's <b>NEXT VALUE FOR</b> expression.</p>

<p>•The OWNED BY clause is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER SEQUENCE (<b><a href="/docs/linux/man/7-alter_sequence/">ALTER_SEQUENCE</a></b>(7)), DROP SEQUENCE (<b><a href="/docs/linux/man/7-drop_sequence/">DROP_SEQUENCE</a></b>(7))</p>
