---
title: "cluster(7)"
name: "cluster"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cluster/"
description: "cluster – cluster a table according to an index"
---

<p>CLUSTER – cluster a table according to an index</p> <h2>SYNOPSIS</h2>
<pre><code>CLUSTER [ ( option [, ...] ) ] [ table_name [ USING index_name ] ]
where option can be one of:
    VERBOSE [ boolean ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CLUSTER</b> instructs PostgreSQL to cluster the table specified by <i>table_name</i> based on the index specified by <i>index_name</i>. The index must already have been defined on <i>table_name</i>.</p>
<p>When a table is clustered, it is physically reordered based on the index information. Clustering is a one-time operation: when the table is subsequently updated, the changes are not clustered. That is, no attempt is made to store new or updated rows according to their index order. (If one wishes, one can periodically recluster by issuing the command again. Also, setting the table's fillfactor storage parameter to less than 100% can aid in preserving cluster ordering during updates, since updated rows are kept on the same page if enough space is available there.)</p>
<p>When a table is clustered, PostgreSQL remembers which index it was clustered by. The form <b>CLUSTER </b><b></b><i>table_name</i> reclusters the table using the same index as before. You can also use the CLUSTER or SET WITHOUT CLUSTER forms of <b>ALTER TABLE</b> to set the index to be used for future cluster operations, or to clear any previous setting.</p>
<p><b>CLUSTER</b> without a <i>table_name</i> reclusters all the previously-clustered tables in the current database that the calling user has privileges for. This form of <b>CLUSTER</b> cannot be executed inside a transaction block.</p>
<p>When a table is being clustered, an ACCESS EXCLUSIVE lock is acquired on it. This prevents any other database operations (both reads and writes) from operating on the table until the <b>CLUSTER</b> is finished.</p> <h2>PARAMETERS</h2>
<p><i>table_name</i></p>
<p>The name (possibly schema-qualified) of a table.</p>
<p><i>index_name</i></p>
<p>The name of an index.</p>
<p>VERBOSE</p>
<p>Prints a progress report as each table is clustered at INFO level.</p>
<p><i>boolean</i></p>
<p>Specifies whether the selected option should be turned on or off. You can write TRUE, ON, or 1 to enable the option, and FALSE, OFF, or 0 to disable it. The <i>boolean</i> value can also be omitted, in which case TRUE is assumed.</p> <h2>NOTES</h2>
<p>To cluster a table, one must have the MAINTAIN privilege on the table.</p>
<p>In cases where you are accessing single rows randomly within a table, the actual order of the data in the table is unimportant. However, if you tend to access some data more than others, and there is an index that groups them together, you will benefit from using <b>CLUSTER</b>. If you are requesting a range of indexed values from a table, or a single indexed value that has multiple rows that match, <b>CLUSTER</b> will help because once the index identifies the table page for the first row that matches, all other rows that match are probably already on the same table page, and so you save disk accesses and speed up the query.</p>
<p><b>CLUSTER</b> can re-sort the table using either an index scan on the specified index, or (if the index is a b-tree) a sequential scan followed by sorting. It will attempt to choose the method that will be faster, based on planner cost parameters and available statistical information.</p>
<p>While <b>CLUSTER</b> is running, the search_path is temporarily changed to pg_catalog, pg_temp.</p>
<p>When an index scan is used, a temporary copy of the table is created that contains the table data in the index order. Temporary copies of each index on the table are created as well. Therefore, you need free space on disk at least equal to the sum of the table size and the index sizes.</p>
<p>When a sequential scan and sort is used, a temporary sort file is also created, so that the peak temporary space requirement is as much as double the table size, plus the index sizes. This method is often faster than the index scan method, but if the disk space requirement is intolerable, you can disable this choice by temporarily setting enable_sort to off.</p>
<p>It is advisable to set maintenance_work_mem to a reasonably large value (but not more than the amount of RAM you can dedicate to the <b>CLUSTER</b> operation) before clustering.</p>
<p>Because the planner records statistics about the ordering of tables, it is advisable to run <b>ANALYZE</b> on the newly clustered table. Otherwise, the planner might make poor choices of query plans.</p>
<p>Because <b>CLUSTER</b> remembers which indexes are clustered, one can cluster the tables one wants clustered manually the first time, then set up a periodic maintenance script that executes <b>CLUSTER</b> without any parameters, so that the desired tables are periodically reclustered.</p>
<p>Each backend running <b>CLUSTER</b> will report its progress in the pg_stat_progress_cluster view. See Section 27.4.2 for details.</p>
<p>Clustering a partitioned table clusters each of its partitions using the partition of the specified partitioned index. When clustering a partitioned table, the index may not be omitted. <b>CLUSTER</b> on a partitioned table cannot be executed inside a transaction block.</p> <h2>EXAMPLES</h2>
<p>Cluster the table employees on the basis of its index employees_ind:</p>
 <pre>CLUSTER employees USING employees_ind;</pre> <p>Cluster the employees table using the same index that was used before:</p>
 <pre>CLUSTER employees;</pre> <p>Cluster all tables in the database that have previously been clustered:</p>
 <pre>CLUSTER;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>CLUSTER</b> statement in the SQL standard.</p>
<p>The following syntax was used before PostgreSQL 17 and is still supported:</p>
 <pre>CLUSTER [ VERBOSE ] [ <i>table_name</i> [ USING <i>index_name</i> ] ]</pre> <p>The following syntax was used before PostgreSQL 8.3 and is still supported:</p>
 <pre>CLUSTER <i>index_name</i> ON <i>table_name</i></pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clusterdb/">clusterdb</a></b>(1), Section 27.4.2</p>
