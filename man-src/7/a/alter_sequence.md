---
title: "alter_sequence(7)"
name: "alter_sequence"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_sequence/"
description: "alter_sequence – change the definition of a sequence generator"
---

<p>ALTER_SEQUENCE – change the definition of a sequence generator</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER SEQUENCE [ IF EXISTS ] name
    [ AS data_type ]
    [ INCREMENT [ BY ] increment ]
    [ MINVALUE minvalue | NO MINVALUE ] [ MAXVALUE maxvalue | NO MAXVALUE ]
    [ [ NO ] CYCLE ]
    [ START [ WITH ] start ]
    [ RESTART [ [ WITH ] restart ] ]
    [ CACHE cache ]
    [ OWNED BY { table_name.column_name | NONE } ]
ALTER SEQUENCE [ IF EXISTS ] name SET { LOGGED | UNLOGGED }
ALTER SEQUENCE [ IF EXISTS ] name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SEQUENCE [ IF EXISTS ] name RENAME TO new_name
ALTER SEQUENCE [ IF EXISTS ] name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER SEQUENCE</b> changes the parameters of an existing sequence generator. Any parameters not specifically set in the <b>ALTER SEQUENCE</b> command retain their prior settings.</p>
<p>You must own the sequence to use <b>ALTER SEQUENCE</b>. To change a sequence's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the sequence's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the sequence. However, a superuser can alter ownership of any sequence anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of a sequence to be altered.</p>
<p>IF EXISTS</p>
<p>Do not throw an error if the sequence does not exist. A notice is issued in this case.</p>
<p><i>data_type</i></p>
<p>The optional clause AS <i>data_type</i> changes the data type of the sequence. Valid types are smallint, integer, and bigint.</p><p>Changing the data type automatically changes the minimum and maximum values of the sequence if and only if the previous minimum and maximum values were the minimum or maximum value of the old data type (in other words, if the sequence had been created using NO MINVALUE or NO MAXVALUE, implicitly or explicitly). Otherwise, the minimum and maximum values are preserved, unless new values are given as part of the same command. If the minimum and maximum values do not fit into the new data type, an error will be generated.</p> <p><i>increment</i></p>
<p>The clause INCREMENT BY <i>increment</i> is optional. A positive value will make an ascending sequence, a negative one a descending sequence. If unspecified, the old increment value will be maintained.</p>
<p><i>minvalue</i> <br/> NO MINVALUE</p>
<p>The optional clause MINVALUE <i>minvalue</i> determines the minimum value a sequence can generate. If NO MINVALUE is specified, the defaults of 1 and the minimum value of the data type for ascending and descending sequences, respectively, will be used. If neither option is specified, the current minimum value will be maintained.</p>
<p><i>maxvalue</i> <br/> NO MAXVALUE</p>
<p>The optional clause MAXVALUE <i>maxvalue</i> determines the maximum value for the sequence. If NO MAXVALUE is specified, the defaults of the maximum value of the data type and -1 for ascending and descending sequences, respectively, will be used. If neither option is specified, the current maximum value will be maintained.</p>
<p>CYCLE</p>
<p>The optional CYCLE key word can be used to enable the sequence to wrap around when the <i>maxvalue</i> or <i>minvalue</i> has been reached by an ascending or descending sequence respectively. If the limit is reached, the next number generated will be the <i>minvalue</i> or <i>maxvalue</i>, respectively.</p>
<p>NO CYCLE</p>
<p>If the optional NO CYCLE key word is specified, any calls to <b>nextval</b> after the sequence has reached its maximum value will return an error. If neither CYCLE or NO CYCLE are specified, the old cycle behavior will be maintained.</p>
<p><i>start</i></p>
<p>The optional clause START WITH <i>start</i> changes the recorded start value of the sequence. This has no effect on the <i>current</i> sequence value; it simply sets the value that future <b>ALTER SEQUENCE RESTART</b> commands will use.</p>
<p><i>restart</i></p>
<p>The optional clause RESTART [ WITH <i>restart</i> ] changes the current value of the sequence. This is similar to calling the <b>setval</b> function with is_called = false: the specified value will be returned by the <i>next</i> call of <b>nextval</b>. Writing RESTART with no <i>restart</i> value is equivalent to supplying the start value that was recorded by <b>CREATE SEQUENCE</b> or last set by <b>ALTER SEQUENCE START WITH</b>.</p><p>In contrast to a <b>setval</b> call, a RESTART operation on a sequence is transactional and blocks concurrent transactions from obtaining numbers from the same sequence. If that's not the desired mode of operation, <b>setval</b> should be used.</p> <p><i>cache</i></p>
<p>The clause CACHE <i>cache</i> enables sequence numbers to be preallocated and stored in memory for faster access. The minimum value is 1 (only one value can be generated at a time, i.e., no cache). If unspecified, the old cache value will be maintained.</p>
<p>SET { LOGGED | UNLOGGED }</p>
<p>This form changes the sequence from unlogged to logged or vice-versa (see CREATE SEQUENCE (<b><a href="/docs/linux/man/7-create_sequence/">CREATE_SEQUENCE</a></b>(7))). It cannot be applied to a temporary sequence.</p>
<p>OWNED BY <i>table_name</i>.<i>column_name</i> <br/> OWNED BY NONE</p>
<p>The OWNED BY option causes the sequence to be associated with a specific table column, such that if that column (or its whole table) is dropped, the sequence will be automatically dropped as well. If specified, this association replaces any previously specified association for the sequence. The specified table must have the same owner and be in the same schema as the sequence. Specifying OWNED BY NONE removes any existing association, making the sequence “free-standing”.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the sequence.</p>
<p><i>new_name</i></p>
<p>The new name for the sequence.</p>
<p><i>new_schema</i></p>
<p>The new schema for the sequence.</p> <h2>NOTES</h2>
<p><b>ALTER SEQUENCE</b> will not immediately affect <b>nextval</b> results in backends, other than the current one, that have preallocated (cached) sequence values. They will use up all cached values prior to noticing the changed sequence generation parameters. The current backend will be affected immediately.</p>
<p><b>ALTER SEQUENCE</b> does not affect the <b>currval</b> status for the sequence. (Before PostgreSQL 8.3, it sometimes did.)</p>
<p><b>ALTER SEQUENCE</b> blocks concurrent <b>nextval</b>, <b>currval</b>, <b>lastval</b>, and <b>setval</b> calls.</p>
<p>For historical reasons, <b>ALTER TABLE</b> can be used with sequences too; but the only variants of <b>ALTER TABLE</b> that are allowed with sequences are equivalent to the forms shown above.</p> <h2>EXAMPLES</h2>
<p>Restart a sequence called serial, at 105:</p>
 <pre>ALTER SEQUENCE serial RESTART WITH 105;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER SEQUENCE</b> conforms to the SQL standard, except for the AS, START WITH, OWNED BY, OWNER TO, RENAME TO, and SET SCHEMA clauses, which are PostgreSQL extensions.</p> <h2>SEE ALSO</h2>
<p>CREATE SEQUENCE (<b><a href="/docs/linux/man/7-create_sequence/">CREATE_SEQUENCE</a></b>(7)), DROP SEQUENCE (<b><a href="/docs/linux/man/7-drop_sequence/">DROP_SEQUENCE</a></b>(7))</p>
