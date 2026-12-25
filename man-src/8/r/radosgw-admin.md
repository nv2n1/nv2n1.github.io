---
title: "radosgw-admin(8)"
name: "radosgw-admin"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radosgw-admin/"
description: "radosgw-admin – rados REST gateway user administration utility"
---

<p>radosgw-admin – rados REST gateway user administration utility</p> <h2>SYNOPSIS</h2>
<pre><code>radosgw-admin command [ options ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>radosgw-admin</b> is a Ceph Object Gateway user administration utility. It is used to create and modify users.</p> <h2>COMMANDS</h2>
<p><b>radosgw-admin</b> utility provides commands for administration purposes as follows:</p> <dl> 
<dt><b>user create</b></dt> 
<dd>Create a new user.</dd> 
<dt><b>user modify</b></dt> 
<dd>Modify a user.</dd> 
<dt><b>user info</b></dt> 
<dd>Display information for a user including any subusers and keys.</dd> 
<dt><b>user rename</b></dt> 
<dd>Renames a user.</dd> 
<dt><b>user rm</b></dt> 
<dd>Remove a user.</dd> 
<dt><b>user suspend</b></dt> 
<dd>Suspend a user.</dd> 
<dt><b>user enable</b></dt> 
<dd>Re-enable user after suspension.</dd> 
<dt><b>user check</b></dt> 
<dd>Check user info.</dd> 
<dt><b>user stats</b></dt> 
<dd>Show user stats as accounted by the quota subsystem.</dd> 
<dt><b>user list</b></dt> 
<dd>List all users.</dd> 
<dt><b>caps add</b></dt> 
<dd>Add user capabilities.</dd> 
<dt><b>caps rm</b></dt> 
<dd>Remove user capabilities.</dd> 
<dt><b>subuser create</b></dt> 
<dd>Create a new subuser (primarily useful for clients using the Swift API).</dd> 
<dt><b>subuser modify</b></dt> 
<dd>Modify a subuser.</dd> 
<dt><b>subuser rm</b></dt> 
<dd>Remove a subuser.</dd> 
<dt><b>key create</b></dt> 
<dd>Create access key.</dd> 
<dt><b>key rm</b></dt> 
<dd>Remove access key.</dd> 
<dt><b>bucket list</b></dt> 
<dd>List buckets, or, if a bucket is specified with --bucket=&lt;bucket&gt;, list its objects. Adding --allow-unordered removes the ordering requirement, possibly generating results more quickly for buckets with large number of objects.</dd> 
<dt><b>bucket limit check</b></dt> 
<dd>Show bucket sharding stats.</dd> 
<dt><b>bucket link</b></dt> 
<dd>Link bucket to specified user.</dd> 
<dt><b>bucket unlink</b></dt> 
<dd>Unlink bucket from specified user.</dd> 
<dt><b>bucket chown</b></dt> 
<dd>Change bucket ownership to the specified user and update object ACLs. Invoke with --marker to resume if the command is interrupted.</dd> 
<dt><b>bucket stats</b></dt> 
<dd>List bucket statistics plus other internal information about a bucket.</dd> 
<dt><b>bucket rm</b></dt> 
<dd>Remove a bucket.</dd> 
<dt><b>bucket check</b></dt> 
<dd>Check bucket index.</dd> 
<dt><b>bucket rewrite</b></dt> 
<dd>Rewrite all objects in the specified bucket.</dd> 
<dt><b>bucket radoslist</b></dt> 
<dd>List the RADOS objects that contain the data for all objects in the designated bucket, if --bucket=&lt;bucket&gt; is specified. Otherwise, list the RADOS objects that contain data for all buckets.</dd> 
<dt><b>bucket reshard</b></dt> 
<dd>Reshard a bucket's index.</dd> 
<dt><b>bucket sync disable</b></dt> 
<dd>Disable bucket sync.</dd> 
<dt><b>bucket sync enable</b></dt> 
<dd>Enable bucket sync.</dd> 
<dt><b>bi get</b></dt> 
<dd>Retrieve bucket index object entries.</dd> 
<dt><b>bi put</b></dt> 
<dd>Store bucket index object entries.</dd> 
<dt><b>bi list</b></dt> 
<dd>List raw bucket index entries.</dd> 
<dt><b>bi purge</b></dt> 
<dd>Purge bucket index entries.</dd> 
<dt><b>object rm</b></dt> 
<dd>Remove an S3/Swift object. Include &quot;--yes-i-really-mean-it&quot; to remove object's entry from bucket index, for example if it's damaged.</dd> 
<dt><b>object stat</b></dt> 
<dd>Stat an S3/Swift object for its metadata.</dd> 
<dt><b>object manifest</b></dt> 
<dd>Display the manifest of an S3/Swift object, producing a list of RADOS objects containing the data.</dd> 
<dt><b>object unlink</b></dt> 
<dd>Unlink S3/Swift object from bucket index.</dd> 
<dt><b>object rewrite</b></dt> 
<dd>Rewrite the specified S3/Swift object.</dd> 
<dt><b>object reindex</b></dt> 
<dd>Add an S3/Swift object to its bucket's index. Used rarely for emergency repairs.</dd> 
<dt><b>objects expire</b></dt> 
<dd>Run expired objects cleanup.</dd> 
<dt><b>period rm</b></dt> 
<dd>Remove a period.</dd> 
<dt><b>period get</b></dt> 
<dd>Get the period info.</dd> 
<dt><b>period get-current</b></dt> 
<dd>Get the current period info.</dd> 
<dt><b>period pull</b></dt> 
<dd>Pull a period.</dd> 
<dt><b>period push</b></dt> 
<dd>Push a period.</dd> 
<dt><b>period list</b></dt> 
<dd>List all periods.</dd> 
<dt><b>period update</b></dt> 
<dd>Update the staging period.</dd> 
<dt><b>period commit</b></dt> 
<dd>Commit the staging period.</dd> 
<dt><b>quota set</b></dt> 
<dd>Set quota params.</dd> 
<dt><b>quota enable</b></dt> 
<dd>Enable quota.</dd> 
<dt><b>quota disable</b></dt> 
<dd>Disable quota.</dd> 
<dt><b>global quota get</b></dt> 
<dd>View global quota parameters.</dd> 
<dt><b>global quota set</b></dt> 
<dd>Set global quota parameters.</dd> 
<dt><b>global quota enable</b></dt> 
<dd>Enable a global quota.</dd> 
<dt><b>global quota disable</b></dt> 
<dd>Disable a global quota.</dd> 
<dt><b>realm create</b></dt> 
<dd>Create a new realm.</dd> 
<dt><b>realm rm</b></dt> 
<dd>Remove a realm.</dd> 
<dt><b>realm get</b></dt> 
<dd>Show the realm info.</dd> 
<dt><b>realm get-default</b></dt> 
<dd>Get the default realm name.</dd> 
<dt><b>realm list</b></dt> 
<dd>List all realms.</dd> 
<dt><b>realm list-periods</b></dt> 
<dd>List all realm periods.</dd> 
<dt><b>realm rename</b></dt> 
<dd>Rename a realm.</dd> 
<dt><b>realm set</b></dt> 
<dd>Set the realm info (requires infile).</dd> 
<dt><b>realm default</b></dt> 
<dd>Set the realm as default.</dd> 
<dt><b>realm pull</b></dt> 
<dd>Pull a realm and its current period.</dd> 
<dt><b>zonegroup add</b></dt> 
<dd>Add a zone to a zonegroup.</dd> 
<dt><b>zonegroup create</b></dt> 
<dd>Create a new zone group info.</dd> 
<dt><b>zonegroup default</b></dt> 
<dd>Set the default zone group.</dd> 
<dt><b>zonegroup rm</b></dt> 
<dd>Remove a zone group info.</dd> 
<dt><b>zonegroup get</b></dt> 
<dd>Show the zone group info.</dd> 
<dt><b>zonegroup modify</b></dt> 
<dd>Modify an existing zonegroup.</dd> 
<dt><b>zonegroup set</b></dt> 
<dd>Set the zone group info (requires infile).</dd> 
<dt><b>zonegroup remove</b></dt> 
<dd>Remove a zone from a zonegroup.</dd> 
<dt><b>zonegroup rename</b></dt> 
<dd>Rename a zone group.</dd> 
<dt><b>zonegroup list</b></dt> 
<dd>List all zone groups set on this cluster.</dd> 
<dt><b>zonegroup placement list</b></dt> 
<dd>List zonegroup's placement targets.</dd> 
<dt><b>zonegroup placement add</b></dt> 
<dd>Add a placement target id to a zonegroup.</dd> 
<dt><b>zonegroup placement modify</b></dt> 
<dd>Modify a placement target of a specific zonegroup.</dd> 
<dt><b>zonegroup placement rm</b></dt> 
<dd>Remove a placement target from a zonegroup.</dd> 
<dt><b>zonegroup placement default</b></dt> 
<dd>Set a zonegroup's default placement target.</dd> 
<dt><b>zone create</b></dt> 
<dd>Create a new zone.</dd> 
<dt><b>zone rm</b></dt> 
<dd>Remove a zone.</dd> 
<dt><b>zone get</b></dt> 
<dd>Show zone cluster params.</dd> 
<dt><b>zone set</b></dt> 
<dd>Set zone cluster params (requires infile).</dd> 
<dt><b>zone modify</b></dt> 
<dd>Modify an existing zone.</dd> 
<dt><b>zone list</b></dt> 
<dd>List all zones set on this cluster.</dd> 
<dt><b>metadata sync status</b></dt> 
<dd>Get metadata sync status.</dd> 
<dt><b>metadata sync init</b></dt> 
<dd>Init metadata sync.</dd> 
<dt><b>metadata sync run</b></dt> 
<dd>Run metadata sync.</dd> 
<dt><b>data sync status</b></dt> 
<dd>Get data sync status of the specified source zone.</dd> 
<dt><b>data sync init</b></dt> 
<dd>Init data sync for the specified source zone.</dd> 
<dt><b>data sync run</b></dt> 
<dd>Run data sync for the specified source zone.</dd> 
<dt><b>sync error list</b></dt> 
<dd>List sync errors.</dd> 
<dt><b>sync error trim</b></dt> 
<dd>Trim sync errors.</dd> 
<dt><b>zone rename</b></dt> 
<dd>Rename a zone.</dd> 
<dt><b>zone placement list</b></dt> 
<dd>List a zone's placement targets.</dd> 
<dt><b>zone placement add</b></dt> 
<dd>Add a zone placement target.</dd> 
<dt><b>zone placement modify</b></dt> 
<dd>Modify a zone placement target.</dd> 
<dt><b>zone placement rm</b></dt> 
<dd>Remove a zone placement target.</dd> 
<dt><b>pool add</b></dt> 
<dd>Add an existing pool for data placement.</dd> 
<dt><b>pool rm</b></dt> 
<dd>Remove an existing pool from data placement set.</dd> 
<dt><b>pools list</b></dt> 
<dd>List placement active set.</dd> 
<dt><b>policy</b></dt> 
<dd>Display bucket/object policies (e.g. permissions/ACLs etc.).</dd> 
<dt><b>log list</b></dt> 
<dd>List log objects.</dd> 
<dt><b>log show</b></dt> 
<dd>Dump a log from specific object or (bucket + date + bucket-id). (NOTE: required to specify formatting of date to &quot;YYYY-MM-DD-hh&quot;)</dd> 
<dt><b>log rm</b></dt> 
<dd>Remove log object.</dd> 
<dt><b>usage show</b></dt> 
<dd>Show the usage information (with optional user and date range).</dd> 
<dt><b>usage trim</b></dt> 
<dd>Trim usage information (with optional user and date range).</dd> 
<dt><b>gc list</b></dt> 
<dd>Dump expired garbage collection objects (specify --include-all to list all entries, including unexpired).</dd> 
<dt><b>gc process</b></dt> 
<dd>Manually process garbage.</dd> 
<dt><b>lc get</b></dt> 
<dd>Get lifecycle config for a bucket.</dd> 
<dt><b>lc list</b></dt> 
<dd>List all bucket lifecycle progress.</dd> 
<dt><b>lc process</b></dt> 
<dd>Manually process lifecycle transitions. If a bucket is specified (e.g., via --bucket_id or via --bucket and optional --tenant), only that bucket is processed.</dd> 
<dt><b>metadata get</b></dt> 
<dd>Get metadata info.</dd> 
<dt><b>metadata put</b></dt> 
<dd>Put metadata info.</dd> 
<dt><b>metadata rm</b></dt> 
<dd>Remove metadata info.</dd> 
<dt><b>metadata list</b></dt> 
<dd>List metadata info.</dd> 
<dt><b>mdlog list</b></dt> 
<dd>List metadata log which is needed for multi-site deployments.</dd> 
<dt><b>mdlog trim</b></dt> 
<dd>Trim metadata log manually instead of relying on the gateway's integrated log sync. Before trimming, compare the listings and make sure the last sync was complete, otherwise it can reinitiate a sync.</dd> 
<dt><b>mdlog status</b></dt> 
<dd>Read metadata log status.</dd> 
<dt><b>bilog list</b></dt> 
<dd>List bucket index log which is needed for multi-site deployments.</dd> 
<dt><b>bilog trim</b></dt> 
<dd>Trim bucket index log (use start-marker, end-marker) manually instead of relying on the gateway's integrated log sync. Before trimming, compare the listings and make sure the last sync was complete, otherwise it can reinitiate a sync.</dd> 
<dt><b>datalog list</b></dt> 
<dd>List data log which is needed for multi-site deployments.</dd> 
<dt><b>datalog trim</b></dt> 
<dd>Trim data log manually instead of relying on the gateway's integrated log sync. Before trimming, compare the listings and make sure the last sync was complete, otherwise it can reinitiate a sync.</dd> 
<dt><b>datalog status</b></dt> 
<dd>Read data log status.</dd> 
<dt><b>orphans find</b></dt> 
<dd>Init and run search for leaked RADOS objects. DEPRECATED. See the &quot;rgw-orphan-list&quot; tool.</dd> 
<dt><b>orphans finish</b></dt> 
<dd>Clean up search for leaked RADOS objects. DEPRECATED. See the &quot;rgw-orphan-list&quot; tool.</dd> 
<dt><b>orphans list-jobs</b></dt> 
<dd>List the current orphans search job IDs. DEPRECATED. See the &quot;rgw-orphan-list&quot; tool.</dd> 
<dt><b>role create</b></dt> 
<dd>Create a new role for use with STS (Security Token Service).</dd> 
<dt><b>role rm</b></dt> 
<dd>Remove a role.</dd> 
<dt><b>role get</b></dt> 
<dd>Get a role.</dd> 
<dt><b>role list</b></dt> 
<dd>List the roles with specified path prefix.</dd> 
<dt><b>role modify</b></dt> 
<dd>Modify the assume role policy of an existing role.</dd> 
<dt><b>role-policy put</b></dt> 
<dd>Add/update permission policy to role.</dd> 
<dt><b>role-policy list</b></dt> 
<dd>List the policies attached to a role.</dd> 
<dt><b>role-policy get</b></dt> 
<dd>Get the specified inline policy document embedded with the given role.</dd> 
<dt><b>role-policy rm</b></dt> 
<dd>Remove the policy attached to a role</dd> 
<dt><b>reshard add</b></dt> 
<dd>Schedule a resharding of a bucket</dd> 
<dt><b>reshard list</b></dt> 
<dd>List all bucket resharding or scheduled to be resharded</dd> 
<dt><b>reshard process</b></dt> 
<dd>Process of scheduled reshard jobs</dd> 
<dt><b>reshard status</b></dt> 
<dd>Resharding status of a bucket</dd> 
<dt><b>reshard cancel</b></dt> 
<dd>Cancel resharding a bucket</dd> 
<dt><b>topic list</b></dt> 
<dd>List bucket notifications topics</dd> 
<dt><b>topic get</b></dt> 
<dd>Get a bucket notification topic</dd> 
<dt><b>topic rm</b></dt> 
<dd>Remove a bucket notifications topic</dd> 
<dt><b>topic stats</b></dt> 
<dd>Get a bucket notifications persistent topic stats (i.e. reservations, entries &amp; size)</dd> 
<dt><b>topic dump</b></dt> 
<dd>Dump (in JSON format) all pending bucket notifications of a persistent topic</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-c ceph.conf, --conf=ceph.conf</b></dt> 
<dd>Use <b>ceph.conf</b> configuration file instead of the default <b>/etc/ceph/ceph.conf</b> to determine monitor addresses during startup.</dd>
</dl><dl> 
<dt><b>-m monaddress[:port]</b></dt> 
<dd>Connect to specified monitor (instead of selecting one from ceph.conf).</dd>
</dl><dl> 
<dt><b>--tenant=&lt;tenant&gt;</b></dt> 
<dd>Name of the tenant.</dd>
</dl><dl> 
<dt><b>--uid=uid</b></dt> 
<dd>The user on which to operate.</dd>
</dl><dl> 
<dt><b>--new-uid=uid</b></dt> 
<dd>The new ID of the user. Used with 'user rename' command.</dd>
</dl><dl> 
<dt><b>--subuser=&lt;name&gt;</b></dt> 
<dd>Name of the subuser.</dd>
</dl><dl> 
<dt><b>--access-key=&lt;key&gt;</b></dt> 
<dd>S3 access key.</dd>
</dl><dl> 
<dt><b>--email=email</b></dt> 
<dd>The e-mail address of the user.</dd>
</dl><dl> 
<dt><b>--secret/--secret-key=&lt;key&gt;</b></dt> 
<dd>The secret key.</dd>
</dl><dl> 
<dt><b>--gen-access-key</b></dt> 
<dd>Generate random access key (for S3).</dd>
</dl><dl> 
<dt><b>--gen-secret</b></dt> 
<dd>Generate random secret key.</dd>
</dl><dl> 
<dt><b>--generate-key</b></dt> 
<dd>create user with or without credentials. If this option set to false, then user cannot set --gen-access-key/--gen-secret/--secret-key/--access-key. If this option set to true, then user cannot set --secret-key/--access-key and bypass options for --gen-secret/--gen-access-key. Default is true.</dd>
</dl><dl> 
<dt><b>--key-type=&lt;type&gt;</b></dt> 
<dd>Key type, options are: swift, s3.</dd>
</dl><dl> 
<dt><b>--temp-url-key[-2]=&lt;key&gt;</b></dt> 
<dd>Temporary URL key.</dd>
</dl><dl> 
<dt><b>--max-buckets</b></dt> 
<dd>Maximum number of buckets for a user (0 for no limit, negative value to disable bucket creation). Default is 1000.</dd>
</dl><dl> 
<dt><b>--access=&lt;access&gt;</b></dt> 
<dd>Set the access permissions for the subuser. Available access permissions are read, write, readwrite and full.</dd>
</dl><dl> 
<dt><b>--display-name=&lt;name&gt;</b></dt> 
<dd>The display name of the user.</dd>
</dl><dl> 
<dt><b>--admin</b></dt> 
<dd>Set the admin flag on the user.</dd>
</dl><dl> 
<dt><b>--system</b></dt> 
<dd>Set the system flag on the user.</dd>
</dl><dl> 
<dt><b>--bucket=[tenant-id/]bucket</b></dt> 
<dd>Specify the bucket name. If tenant-id is not specified, the tenant-id of the user (--uid) is used.</dd>
</dl><dl> 
<dt><b>--pool=&lt;pool&gt;</b></dt> 
<dd>Specify the pool name. Also used with <i>orphans find</i> as data pool to scan for leaked rados objects.</dd>
</dl><dl> 
<dt><b>--object=object</b></dt> 
<dd>Specify the object name.</dd>
</dl><dl> 
<dt><b>--date=yyyy-mm-dd</b></dt> 
<dd>The date in the format yyyy-mm-dd.</dd>
</dl><dl> 
<dt><b>--start-date=yyyy-mm-dd</b></dt> 
<dd>The start date in the format yyyy-mm-dd.</dd>
</dl><dl> 
<dt><b>--end-date=yyyy-mm-dd</b></dt> 
<dd>The end date in the format yyyy-mm-dd.</dd>
</dl><dl> 
<dt><b>--bucket-id=&lt;bucket-id&gt;</b></dt> 
<dd>Specify the bucket id.</dd>
</dl><dl> 
<dt><b>--bucket-new-name=[tenant-id/]&lt;bucket&gt;</b></dt> 
<dd>Optional for <i>bucket link</i>; use to rename a bucket. While the tenant-id can be specified, this is not necessary in normal operation.</dd>
</dl><dl> 
<dt><b>--shard-id=&lt;shard-id&gt;</b></dt> 
<dd>Optional for mdlog list, bi list, data sync status. Required for <b>mdlog trim</b>.</dd>
</dl><dl> 
<dt><b>--max-entries=&lt;entries&gt;</b></dt> 
<dd>Optional for listing operations to specify the max entries.</dd>
</dl><dl> 
<dt><b>--purge-data</b></dt> 
<dd>When specified, user removal will also purge the user's data.</dd>
</dl><dl> 
<dt><b>--purge-keys</b></dt> 
<dd>When specified, subuser removal will also purge the subuser' keys.</dd>
</dl><dl> 
<dt><b>--purge-objects</b></dt> 
<dd>When specified, the bucket removal will also purge all objects in it.</dd>
</dl><dl> 
<dt><b>--metadata-key=&lt;key&gt;</b></dt> 
<dd>Key from which to retrieve metadata, used with <b>metadata get</b>.</dd>
</dl><dl> 
<dt><b>--remote=&lt;remote&gt;</b></dt> 
<dd>Zone or zonegroup id of remote gateway.</dd>
</dl><dl> 
<dt><b>--period=&lt;id&gt;</b></dt> 
<dd>Period ID.</dd>
</dl><dl> 
<dt><b>--url=&lt;url&gt;</b></dt> 
<dd>URL for pushing/pulling period or realm.</dd>
</dl><dl> 
<dt><b>--epoch=&lt;number&gt;</b></dt> 
<dd>Period epoch.</dd>
</dl><dl> 
<dt><b>--commit</b></dt> 
<dd>Commit the period during 'period update'.</dd>
</dl><dl> 
<dt><b>--staging</b></dt> 
<dd>Get the staging period info.</dd>
</dl><dl> 
<dt><b>--master</b></dt> 
<dd>Set as master.</dd>
</dl><dl> 
<dt><b>--master-zone=&lt;id&gt;</b></dt> 
<dd>Master zone ID.</dd>
</dl><dl> 
<dt><b>--rgw-realm=&lt;name&gt;</b></dt> 
<dd>The realm name.</dd>
</dl><dl> 
<dt><b>--realm-id=&lt;id&gt;</b></dt> 
<dd>The realm ID.</dd>
</dl><dl> 
<dt><b>--realm-new-name=&lt;name&gt;</b></dt> 
<dd>New name for the realm.</dd>
</dl><dl> 
<dt><b>--rgw-zonegroup=&lt;name&gt;</b></dt> 
<dd>The zonegroup name.</dd>
</dl><dl> 
<dt><b>--zonegroup-id=&lt;id&gt;</b></dt> 
<dd>The zonegroup ID.</dd>
</dl><dl> 
<dt><b>--zonegroup-new-name=&lt;name&gt;</b></dt> 
<dd>The new name of the zonegroup.</dd>
</dl><dl> 
<dt><b>--rgw-zone=&lt;zone&gt;</b></dt> 
<dd>Zone in which the gateway is running.</dd>
</dl><dl> 
<dt><b>--zone-id=&lt;id&gt;</b></dt> 
<dd>The zone ID.</dd>
</dl><dl> 
<dt><b>--zone-new-name=&lt;name&gt;</b></dt> 
<dd>The new name of the zone.</dd>
</dl><dl> 
<dt><b>--source-zone</b></dt> 
<dd>The source zone for data sync.</dd>
</dl><dl> 
<dt><b>--default</b></dt> 
<dd>Set the entity (realm, zonegroup, zone) as default.</dd>
</dl><dl> 
<dt><b>--read-only</b></dt> 
<dd>Set the zone as read-only when adding to the zonegroup.</dd>
</dl><dl> 
<dt><b>--placement-id</b></dt> 
<dd>Placement ID for the zonegroup placement commands.</dd>
</dl><dl> 
<dt><b>--tags=&lt;list&gt;</b></dt> 
<dd>The list of tags for zonegroup placement add and modify commands.</dd>
</dl><dl> 
<dt><b>--tags-add=&lt;list&gt;</b></dt> 
<dd>The list of tags to add for zonegroup placement modify command.</dd>
</dl><dl> 
<dt><b>--tags-rm=&lt;list&gt;</b></dt> 
<dd>The list of tags to remove for zonegroup placement modify command.</dd>
</dl><dl> 
<dt><b>--endpoints=&lt;list&gt;</b></dt> 
<dd>The zone endpoints.</dd>
</dl><dl> 
<dt><b>--index-pool=&lt;pool&gt;</b></dt> 
<dd>The placement target index pool.</dd>
</dl><dl> 
<dt><b>--data-pool=&lt;pool&gt;</b></dt> 
<dd>The placement target data pool.</dd>
</dl><dl> 
<dt><b>--data-extra-pool=&lt;pool&gt;</b></dt> 
<dd>The placement target data extra (non-EC) pool.</dd>
</dl><dl> 
<dt><b>--placement-index-type=&lt;type&gt;</b></dt> 
<dd>The placement target index type (normal, indexless, or #id).</dd>
</dl><dl> 
<dt><b>--placement-inline-data=&lt;true&gt;</b></dt> 
<dd>Whether the placement target is configured to store a data chunk inline in head objects.</dd>
</dl><dl> 
<dt><b>--tier-type=&lt;type&gt;</b></dt> 
<dd>The zone tier type.</dd>
</dl><dl> 
<dt><b>--tier-config=&lt;k&gt;=&lt;v&gt;[,...]</b></dt> 
<dd>Set zone tier config keys, values.</dd>
</dl><dl> 
<dt><b>--tier-config-rm=&lt;k&gt;[,...]</b></dt> 
<dd>Unset zone tier config keys.</dd>
</dl><dl> 
<dt><b>--sync-from-all[=false]</b></dt> 
<dd>Set/reset whether zone syncs from all zonegroup peers.</dd>
</dl><dl> 
<dt><b>--sync-from=[zone-name][,...]</b></dt> 
<dd>Set the list of zones from which to sync.</dd>
</dl><dl> 
<dt><b>--sync-from-rm=[zone-name][,...]</b></dt> 
<dd>Remove zone(s) from list of zones from which to sync.</dd>
</dl><dl> 
<dt><b>--bucket-index-max-shards</b></dt> 
<dd>Override a zone's or zonegroup's default number of bucket index shards. This option is accepted by the 'zone create', 'zone modify', 'zonegroup add', and 'zonegroup modify' commands, and applies to buckets that are created after the zone/zonegroup changes take effect.</dd>
</dl><dl> 
<dt><b>--fix</b></dt> 
<dd>Fix the bucket index in addition to checking it.</dd>
</dl><dl> 
<dt><b>--check-objects</b></dt> 
<dd>Bucket check: Rebuilds the bucket index according to actual object state.</dd>
</dl><dl> 
<dt><b>--format=&lt;format&gt;</b></dt> 
<dd>Specify output format for certain operations. Supported formats: xml, json.</dd>
</dl><dl> 
<dt><b>--sync-stats</b></dt> 
<dd>Option for the 'user stats' command. When specified, it will update user stats with the current stats reported by the user's buckets indexes.</dd>
</dl><dl> 
<dt><b>--show-config</b></dt> 
<dd>Show configuration.</dd>
</dl><dl> 
<dt><b>--show-log-entries=&lt;flag&gt;</b></dt> 
<dd>Enable/disable dumping of log entries on log show.</dd>
</dl><dl> 
<dt><b>--show-log-sum=&lt;flag&gt;</b></dt> 
<dd>Enable/disable dump of log summation on log show.</dd>
</dl><dl> 
<dt><b>--skip-zero-entries</b></dt> 
<dd>Log show only dumps entries that don't have zero value in one of the numeric field.</dd>
</dl><dl> 
<dt><b>--infile</b></dt> 
<dd>Specify a file to read when setting data.</dd>
</dl><dl> 
<dt><b>--categories=&lt;list&gt;</b></dt> 
<dd>Comma separated list of categories, used in usage show.</dd>
</dl><dl> 
<dt><b>--caps=&lt;caps&gt;</b></dt> 
<dd>List of capabilities (e.g., &quot;usage=read, write; user=read&quot;).</dd>
</dl><dl> 
<dt><b>--compression=&lt;compression-algorithm&gt;</b></dt> 
<dd>Placement target compression algorithm (lz4|snappy|zlib|zstd).</dd>
</dl><dl> 
<dt><b>--yes-i-really-mean-it</b></dt> 
<dd>Required as a guardrail for certain destructive operations.</dd>
</dl><dl> 
<dt><b>--min-rewrite-size</b></dt> 
<dd>Specify the minimum object size for bucket rewrite (default 4M).</dd>
</dl><dl> 
<dt><b>--max-rewrite-size</b></dt> 
<dd>Specify the maximum object size for bucket rewrite (default ULLONG_MAX).</dd>
</dl><dl> 
<dt><b>--min-rewrite-stripe-size</b></dt> 
<dd>Specify the minimum stripe size for object rewrite (default 0). If the value is set to 0, then the specified object will always be rewritten when restriping.</dd>
</dl><dl> 
<dt><b>--warnings-only</b></dt> 
<dd>When specified with bucket limit check, list only buckets nearing or over the current max objects per shard value.</dd>
</dl><dl> 
<dt><b>--bypass-gc</b></dt> 
<dd>When specified with bucket deletion, triggers object deletion without involving GC.</dd>
</dl><dl> 
<dt><b>--inconsistent-index</b></dt> 
<dd>When specified with bucket deletion and bypass-gc set to true, ignores bucket index consistency.</dd>
</dl><dl> 
<dt><b>--max-concurrent-ios</b></dt> 
<dd>Maximum concurrent bucket operations. Affects operations that scan the bucket index, e.g., listing, deletion, and all scan/search operations such as finding orphans or checking the bucket index. The default is 32.</dd>
</dl><h2>QUOTA OPTIONS</h2> <dl> 
<dt><b>--max-objects</b></dt> 
<dd>Specify the maximum number of objects (negative value to disable).</dd>
</dl><dl> 
<dt><b>--max-size</b></dt> 
<dd>Specify the maximum object size (in B/K/M/G/T, negative value to disable).</dd>
</dl><dl> 
<dt><b>--quota-scope</b></dt> 
<dd>The scope of quota (bucket, user).</dd>
</dl><h2>ORPHANS SEARCH OPTIONS</h2> <dl> 
<dt><b>--num-shards</b></dt> 
<dd>Number of shards to use for temporary scan info</dd>
</dl><dl> 
<dt><b>--orphan-stale-secs</b></dt> 
<dd>Number of seconds to wait before declaring an object to be an orphan. The efault is 86400 (24 hours).</dd>
</dl><dl> 
<dt><b>--job-id</b></dt> 
<dd>Set the job id (for orphans find)</dd>
</dl><h2>ORPHANS LIST-JOBS OPTIONS</h2> <dl> 
<dt><b>--extra-info</b></dt> 
<dd>Provide extra info in the job list.</dd>
</dl><h2>ROLE OPTIONS</h2> <dl> 
<dt><b>--role-name</b></dt> 
<dd>The name of the role to create.</dd>
</dl><dl> 
<dt><b>--path</b></dt> 
<dd>The path to the role.</dd>
</dl><dl> 
<dt><b>--assume-role-policy-doc</b></dt> 
<dd>The trust relationship policy document that grants an entity permission to assume the role.</dd>
</dl><dl> 
<dt><b>--policy-name</b></dt> 
<dd>The name of the policy document.</dd>
</dl><dl> 
<dt><b>--policy-doc</b></dt> 
<dd>The permission policy document.</dd>
</dl><dl> 
<dt><b>--path-prefix</b></dt> 
<dd>The path prefix for filtering the roles.</dd>
</dl><h2>BUCKET NOTIFICATIONS/PUBSUB OPTIONS</h2> <dl> 
<dt><b>--topic</b></dt> 
<dd>The bucket notifications/pubsub topic name.</dd>
</dl><dl> 
<dt><b>--subscription</b></dt> 
<dd>The pubsub subscription name.</dd>
</dl><dl> 
<dt><b>--event-id</b></dt> 
<dd>The event id in a pubsub subscription.</dd>
</dl><h2>EXAMPLES</h2>
<p>Generate a new user:</p> 
<pre>$ radosgw-admin user create --display-name=&quot;johnny rotten&quot; --uid=johnny
{ &quot;user_id&quot;: &quot;johnny&quot;,
  &quot;rados_uid&quot;: 0,
  &quot;display_name&quot;: &quot;johnny rotten&quot;,
  &quot;email&quot;: &quot;&quot;,
  &quot;suspended&quot;: 0,
  &quot;subusers&quot;: [],
  &quot;keys&quot;: [
        { &quot;user&quot;: &quot;johnny&quot;,
          &quot;access_key&quot;: &quot;TCICW53D9BQ2VGC46I44&quot;,
          &quot;secret_key&quot;: &quot;tfm9aHMI8X76L3UdgE+ZQaJag1vJQmE6HDb5Lbrz&quot;}],
  &quot;swift_keys&quot;: []}
</pre>
<p>Remove a user:</p> 
<pre>$ radosgw-admin user rm --uid=johnny
</pre>
<p>Rename a user:</p> 
<pre>$ radosgw-admin user rename --uid=johnny --new-uid=joe
</pre>
<p>Remove a user and all associated buckets with their contents:</p> 
<pre>$ radosgw-admin user rm --uid=johnny --purge-data
</pre>
<p>Remove a bucket:</p> 
<pre>$ radosgw-admin bucket rm --bucket=foo
</pre>
<p>Link bucket to specified user:</p> 
<pre>$ radosgw-admin bucket link --bucket=foo --bucket_id=&lt;bucket id&gt; --uid=johnny
</pre>
<p>Unlink bucket from specified user:</p> 
<pre>$ radosgw-admin bucket unlink --bucket=foo --uid=johnny
</pre>
<p>Rename a bucket:</p> 
<pre>$ radosgw-admin bucket link --bucket=foo --bucket-new-name=bar --uid=johnny
</pre>
<p>Move a bucket from the old global tenant space to a specified tenant:</p> 
<pre>$ radosgw-admin bucket link --bucket=foo --uid='12345678$12345678'
</pre>
<p>Link bucket to specified user and change object ACLs:</p> 
<pre>$ radosgw-admin bucket chown --bucket=foo --uid='12345678$12345678'
</pre>
<p>Show the logs of a bucket from April 1st, 2012:</p> 
<pre>$ radosgw-admin log show --bucket=foo --date=2012-04-01-01 --bucket-id=default.14193.1
</pre>
<p>Show usage information for user from March 1st to (but not including) April 1st, 2012:</p> 
<pre>$ radosgw-admin usage show --uid=johnny \
                --start-date=2012-03-01 --end-date=2012-04-01
</pre>
<p>Show only summary of usage information for all users:</p> 
<pre>$ radosgw-admin usage show --show-log-entries=false
</pre>
<p>Trim usage information for user until March 1st, 2012:</p> 
<pre>$ radosgw-admin usage trim --uid=johnny --end-date=2012-04-01
</pre>
<h2>AVAILABILITY</h2>
<p><b>radosgw-admin</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8) radosgw &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
