---
title: "ovsdb(5)"
name: "ovsdb"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ovsdb/"
description: "ovsdb – Open vSwitch Database (File Formats)"
---

<p>ovsdb – Open vSwitch Database (File Formats)</p> <h2>DESCRIPTION</h2>
<p>OVSDB, the Open vSwitch Database, is a database system whose network protocol is specified by RFC 7047. The RFC does not specify an on-disk storage format. The OVSDB implementation in Open vSwitch implements two storage formats: one for standalone (and active-backup) databases, and the other for clustered databases. This manpage documents both of these formats.</p>
<p>Most users do not need to be concerned with this specification. Instead, to manipulate OVSDB files, refer to <i><a href="/docs/linux/man/1-ovsdb-tool/">ovsdb-tool</a>(1)</i>. For an introduction to OVSDB as a whole, read <i>ovsdb(7)</i>.</p>
<p>OVSDB files explicitly record changes that are implied by the database schema. For example, the OVSDB “garbage collection” feature means that when a client removes the last reference to a garbage-collected row, the database server automatically removes that row. The database file explicitly records the deletion of the garbage-collected row, so that the reader does not need to infer it.</p>
<p>OVSDB files do not include the values of ephemeral columns.</p>
<p>Standalone and clustered database files share the common structure described here. They are text files encoded in UTF-8 with LF (U+000A) line ends, organized as append-only series of records. Each record consists of 2 lines of text.</p>
<p>The first line in each record has the format <b>OVSDB &lt;magic&gt; &lt;length&gt; &lt;hash&gt;</b>, where &lt;magic&gt; is <b>JSON</b> for standalone databases or <b>CLUSTER</b> for clustered databases, &lt;length&gt; is a positive decimal integer, and &lt;hash&gt; is a SHA-1 checksum expressed as 40 hexadecimal digits. Words in the first line must be separated by exactly one space.</p>
<p>The second line must be exactly <i>length</i> bytes long (including the LF) and its SHA-1 checksum (including the LF) must match <i>hash</i> exactly. The line’s contents must be a valid JSON object as specified by RFC 4627. Strings in the JSON object must be valid UTF-8. To ensure that the second line is exactly one line of text, the OVSDB implementation expresses any LF characters within a JSON string as <b>\n</b>. For the same reason, and to save space, the OVSDB implementation does not “pretty print” the JSON object with spaces and LFs. (The OVSDB implementation tolerates LFs when reading an OVSDB database file, as long as <i>length</i> and <i>hash</i> are correct.)</p> <h3>JSON Notation</h3>
<p>We use notation from RFC 7047 here to describe the JSON data in records. In addition to the notation defined there, we add the following:</p> <dl> 
<dt><b>&lt;raw-uuid&gt;</b></dt> 
<dd>A 36-character JSON string that contains a UUID in the format described by RFC 4122, e.g. <b>&quot;550e8400-e29b-41d4-a716-446655440000&quot;</b></dd>
</dl><h3>Standalone Format</h3>
<p>The first record in a standalone database contains the JSON schema for the database, as specified in RFC 7047. Only this record is mandatory (a standalone file that contains only a schema represents an empty database).</p>
<p>The second and subsequent records in a standalone database are transaction records. Each record may have the following optional special members, which do not have any semantics but are often useful to administrators looking through a database log with <b>ovsdb-tool show-log</b>:</p> <dl> 
<dt><b><b>&quot;_date&quot;: &lt;integer&gt;</b></b></dt> 
<dd>The time at which the transaction was committed, as an integer number of milliseconds since the Unix epoch. Early versions of OVSDB counted seconds instead of milliseconds; these can be detected by noticing that their values are less than 2**32. <p>OVSDB always writes a <b>_date</b> member.</p> </dd> 
<dt><b><b>&quot;_comment&quot;: &lt;string&gt;</b></b></dt> 
<dd>A JSON string that specifies the comment provided in a transaction <b>comment</b> operation. If a transaction has multiple <b>comment</b> operations, OVSDB concatenates them into a single <b>_comment</b> member, separated by a new-line. <p>OVSDB only writes a <b>_comment</b> member if it would be a nonempty string.</p> </dd>
</dl><p>Each of these records also has one or more additional members, each of which maps from the name of a database table to a &lt;table-txn&gt;:</p> <dl> 
<dt><b>&lt;table-txn&gt;</b></dt> 
<dd>A JSON object that describes the effects of a transaction on a database table. Its names are &lt;raw-uuid&gt;s for rows in the table and its values are &lt;row-txn&gt;s.</dd> 
<dt><b>&lt;row-txn&gt;</b></dt> 
<dd>Either <b>null</b>, which indicates that the transaction deleted this row, or a JSON object that describes how the transaction inserted or modified the row, whose names are the names of columns and whose values are &lt;value&gt;s that give the column’s new value. <p>For new rows, the OVSDB implementation omits columns whose values have the default values for their types defined in RFC 7047 section 5.2.1; for modified rows, the OVSDB implementation omits columns whose values are unchanged.</p> </dd>
</dl><h3>Clustered Format</h3>
<p>The clustered format has the following additional notation:</p> <dl> 
<dt><b>&lt;uint64&gt;</b></dt> 
<dd>A JSON integer that represents a 64-bit unsigned integer. The OVS JSON implementation only supports integers in the range -2**63 through 2**63-1, so 64-bit unsigned integer values from 2**63 through 2**64-1 are expressed as negative numbers.</dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>A JSON string that represents a network address to support clustering, in the <b>&lt;protocol&gt;:&lt;ip&gt;:&lt;port&gt;</b> syntax described in <b><a href="/docs/linux/man/1-ovsdb-tool/">ovsdb-tool</a>(1)</b>.</dd> 
<dt><b>&lt;servers&gt;</b></dt> 
<dd>A JSON object whose names are &lt;raw-uuid&gt;s that identify servers and whose values are &lt;address&gt;es that specify those servers’ addresses.</dd> 
<dt><b>&lt;cluster-txn&gt;</b></dt> 
<dd>A JSON array with two elements:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The first element is either a &lt;database-schema&gt; or <b>null</b>. A &lt;database-schema&gt; element is always present in the first record of a clustered database to indicate the database’s initial schema. If it is not <b>null</b> in a later record, it indicates a change of schema for the database.</dd> 
<dt>2.</dt> 
<dd>The second element is either a transaction record in the format described under <b>Standalone Format</b> above, or <b>null</b>.</dd>
</dl>
<p>When a schema is present, the transaction record is relative to an empty database. That is, a schema change effectively resets the database to empty and the transaction record represents the full database contents. This allows readers to be ignorant of the full semantics of schema change.</p><p>The first record in a clustered database contains the following members, all of which are required, except <b>prev_election_timer</b>:</p> <dl> 
<dt><b><b>&quot;server_id&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>The server’s own UUID, which must be unique within the cluster.</dd> 
<dt><b><b>&quot;local_address&quot;: &lt;address&gt;</b></b></dt> 
<dd>The address on which the server listens for connections from other servers in the cluster.</dd> 
<dt><b><b>&quot;name&quot;: &lt;id&gt;</b></b></dt> 
<dd>The database schema name. It is only important when a server is in the process of joining a cluster: a server will only join a cluster if the name matches. (If the database schema name were unique, then we would not also need a cluster ID.)</dd> 
<dt><b><b>&quot;cluster_id&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>The cluster’s UUID. The all-zeros UUID is not a valid cluster ID.</dd> 
<dt><b><b>&quot;prev_term&quot;: &lt;uint64&gt;</b> and <b>&quot;prev_index&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>The Raft term and index just before the beginning of the log.</dd> 
<dt><b><b>&quot;prev_servers&quot;: &lt;servers&gt;</b></b></dt> 
<dd>The set of one or more servers in the cluster at index “prev_index” and term “prev_term”. It might not include this server, if it was not the initial server in the cluster.</dd> 
<dt><b><b>&quot;prev_election_timer&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>The election base time before the beginning of the log. If not exist, the default value 1000 ms is used as if it exists this record.</dd> 
<dt><b><b>&quot;prev_data&quot;: &lt;json-value&gt;</b> and <b>&quot;prev_eid&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>A snapshot of the data in the database at index “prev_index” and term “prev_term”, and the entry ID for that data. The snapshot must contain a schema.</dd>
</dl><p>The second and subsequent records, if present, in a clustered database represent changes to the database, to the cluster state, or both. There are several types of these records. The most important types of records directly represent persistent state described in the Raft specification:</p> <dl> 
<dt><b>Entry</b></dt> 
<dd>A Raft log entry.</dd> 
<dt><b>Term</b></dt> 
<dd>The start of a new term.</dd> 
<dt><b>Vote</b></dt> 
<dd>The server’s vote for a leader in the current term.</dd>
</dl><p>The following additional types of records aid debugging and troubleshooting, but they do not affect correctness.</p> <dl> 
<dt><b>Leader</b></dt> 
<dd>Identifies a newly elected leader for the current term.</dd> 
<dt><b>Commit Index</b></dt> 
<dd>An update to the server’s <b>commit_index</b>.</dd> 
<dt><b>Note</b></dt> 
<dd>A human-readable description of some event.</dd>
</dl><p>The table below identifies the members that each type of record contains. “yes” indicates that a member is required, “?” that it is optional, blank that it is forbidden, and [1] that <b>data</b> and <b>eid</b> must be either both present or both absent.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">member</td> <td style="border-right-style: solid;">Entry</td> <td style="border-right-style: solid;">Term</td> <td style="border-right-style: solid;">Vote</td> <td style="border-right-style: solid;">Leader</td> <td style="border-right-style: solid;">Commit Index</td> <td>Note</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">comment</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;">?</td> <td>?</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">term</td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">index</td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">servers</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">election_timer</td> <td style="border-right-style: solid;">?</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">data</td> <td style="border-right-style: solid;">[1]</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">eid</td> <td style="border-right-style: solid;">[1]</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">vote</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">leader</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">yes</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">commit_index</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">yes</td> <td></td> </tr> <tr> <td style="border-right-style: solid;">note</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td>yes</td> </tr>
</table>
<p>The members are:</p> <dl> 
<dt><b><b>&quot;comment&quot;: &lt;string&gt;</b></b></dt> 
<dd>A human-readable string giving an administrator more information about the reason a record was emitted.</dd> 
<dt><b><b>&quot;term&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>The term in which the activity occurred.</dd> 
<dt><b><b>&quot;index&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>The index of a log entry.</dd> 
<dt><b><b>&quot;servers&quot;: &lt;servers&gt;</b></b></dt> 
<dd>Server configuration in a log entry.</dd> 
<dt><b><b>&quot;election_timer&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>Leader election timeout base value in a log entry.</dd> 
<dt><b><b>&quot;data&quot;: &lt;json-value&gt;</b></b></dt> 
<dd>The data in a log entry.</dd> 
<dt><b><b>&quot;eid&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>Entry ID in a log entry.</dd> 
<dt><b><b>&quot;vote&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>The server ID for which this server voted.</dd> 
<dt><b><b>&quot;leader&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>The server ID of the server. Emitted by both leaders and followers when a leader is elected.</dd> 
<dt><b><b>&quot;commit_index&quot;: &lt;uint64&gt;</b></b></dt> 
<dd>Updated <b>commit_index</b> value.</dd> 
<dt><b><b>&quot;note&quot;: &lt;string&gt;</b></b></dt> 
<dd>One of a few special strings indicating important events. The currently defined strings are:</dd>
</dl> <dl> 
<dt><b><b>&quot;transfer leadership&quot;</b></b></dt> 
<dd>This server transferred leadership to a different server (with details included in <b>comment</b>).</dd> 
<dt><b><b>&quot;left&quot;</b></b></dt> 
<dd>This server finished leaving the cluster. (This lets subsequent readers know that the server is not part of the cluster and should not attempt to connect to it.)</dd>
</dl>
<h3>Joining a Cluster</h3>
<p>In addition to general format for a clustered database, there is also a special case for a database file created by <b>ovsdb-tool join-cluster</b>. Such a file contains exactly one record, which conveys the information passed to the <b>join-cluster</b> command. It has the following members:</p> <dl> 
<dt><b><b>&quot;server_id&quot;: &lt;raw-uuid&gt;</b> and <b>&quot;local_address&quot;: &lt;address&gt;</b> and <b>&quot;name&quot;: &lt;id&gt;</b></b></dt> 
<dd>These have the same semantics described above in the general description of the format.</dd> 
<dt><b><b>&quot;cluster_id&quot;: &lt;raw-uuid&gt;</b></b></dt> 
<dd>This is provided only if the user gave the <b>--cid</b> option to <b>join-cluster</b>. It has the same semantics described above.</dd> 
<dt><b><b>&quot;remote_addresses&quot;; [&lt;address&gt;*]</b></b></dt> 
<dd>One or more remote servers to contact for joining the cluster.</dd>
</dl><p>When the server successfully joins the cluster, the database file is replaced by one described in Clustered Format.</p> <h2>Author</h2>
<p>The Open vSwitch Development Community</p> <h2>Copyright</h2>
<p>2016-2024, The Open vSwitch Development Community</p>
