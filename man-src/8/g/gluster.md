---
title: "gluster(8)"
name: "gluster"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gluster/"
description: "gluster – Gluster Console Manager (command line utility)"
---

<p>gluster – Gluster Console Manager (command line utility)</p> <h2>SYNOPSIS</h2>
<p>gluster</p><p>To run the program and display gluster prompt:</p><p>gluster [--remote-host=&lt;gluster_node&gt;] [--mode=script] [--xml]</p><pre><code>(or)</code></pre><p>To specify a command directly:</p><p>gluster [commands] [options] [--remote-host=&lt;gluster_node&gt;] [--mode=script] [--xml]</p><h2>DESCRIPTION</h2>
<p>The Gluster Console Manager is a command line utility for elastic volume management. You can run the gluster command on any export server. The command enables administrators to perform cloud operations, such as creating, expanding, shrinking, rebalancing, and migrating volumes without needing to schedule server downtime.</p> <h2>COMMANDS</h2> <h3>Volume Commands</h3>
<dl> 
<dt><b> volume info [all|&lt;VOLNAME&gt;] </b></dt> 
<dd>Display information about all volumes, or the specified volume.</dd> 
<dt><b> volume list </b></dt> 
<dd>List all volumes in cluster</dd> 
<dt><b> volume status [all | &lt;VOLNAME&gt; [nfs|shd|&lt;BRICK&gt;|quotad]] [detail|clients|mem|inode|fd|callpool|tasks|client-list] </b></dt> 
<dd>Display status of all or specified volume(s)/brick</dd> 
<dt><b> volume create &lt;NEW-VOLNAME&gt; [stripe &lt;COUNT&gt;] [[replica &lt;COUNT&gt; [arbiter &lt;COUNT&gt;]]|[replica 2 thin-arbiter 1]] [disperse [&lt;COUNT&gt;]] [disperse-data &lt;COUNT&gt;] [redundancy &lt;COUNT&gt;] [transport &lt;tcp|rdma|tcp,rdma&gt;] &lt;NEW-BRICK&gt; ... &lt;TA-BRICK&gt; </b></dt> 
<dd>Create a new volume of the specified type using the specified bricks and transport type (the default transport type is tcp). To create a volume with both transports (tcp and rdma), give 'transport tcp,rdma' as an option.</dd> 
<dt><b> volume delete &lt;VOLNAME&gt; </b></dt> 
<dd>Delete the specified volume.</dd> 
<dt><b> volume start &lt;VOLNAME&gt; </b></dt> 
<dd>Start the specified volume.</dd> 
<dt><b> volume stop &lt;VOLNAME&gt; [force] </b></dt> 
<dd>Stop the specified volume.</dd> 
<dt><b> volume set &lt;VOLNAME&gt; &lt;OPTION&gt; &lt;PARAMETER&gt; [&lt;OPTION&gt; &lt;PARAMETER&gt;] ... </b></dt> 
<dd>Set the volume options.</dd> 
<dt><b> volume get &lt;VOLNAME/all&gt; &lt;OPTION/all&gt; </b></dt> 
<dd>Get the value of the all options or given option for volume &lt;VOLNAME&gt; or all option. gluster volume get all all is to get all global options</dd> 
<dt><b> volume reset &lt;VOLNAME&gt; [option] [force] </b></dt> 
<dd>Reset all the reconfigured options</dd> 
<dt><b> volume barrier &lt;VOLNAME&gt; {enable|disable} </b></dt> 
<dd>Barrier/unbarrier file operations on a volume</dd> 
<dt><b> volume clear-locks &lt;VOLNAME&gt; &lt;path&gt; kind {blocked|granted|all}{inode [range]|entry [basename]|posix [range]} </b></dt> 
<dd>Clear locks held on path</dd> 
<dt><b> volume help </b></dt> 
<dd>Display help for the volume command.</dd>
</dl> <h3>Brick Commands</h3>
<dl> 
<dt><b> volume add-brick &lt;VOLNAME&gt; &lt;NEW-BRICK&gt; ... </b></dt> 
<dd>Add the specified brick to the specified volume.</dd> 
<dt><b> volume remove-brick &lt;VOLNAME&gt; &lt;BRICK&gt; ... </b></dt> 
<dd>Remove the specified brick from the specified volume.</dd>
<dd><b>Note:</b> If you remove the brick, the data stored in that brick will not be available. You can migrate data from one brick to another using <b>replace-brick</b> option.</dd></dl>
<dl> 
<dt><b> volume reset-brick &lt;VOLNAME&gt; &lt;SOURCE-BRICK&gt; {{start} | {&lt;NEW-BRICK&gt; commit}} </b></dt> 
<dd>Brings down or replaces the specified source brick with the new brick.</dd> 
<dt><b> volume replace-brick &lt;VOLNAME&gt; &lt;SOURCE-BRICK&gt; &lt;NEW-BRICK&gt; commit force </b></dt> 
<dd>Replace the specified source brick with a new brick.</dd> 
<dt><b> volume rebalance &lt;VOLNAME&gt; start </b></dt> 
<dd>Start rebalancing the specified volume.</dd> 
<dt><b> volume rebalance &lt;VOLNAME&gt; stop </b></dt> 
<dd>Stop rebalancing the specified volume.</dd> 
<dt><b> volume rebalance &lt;VOLNAME&gt; status </b></dt> 
<dd>Display the rebalance status of the specified volume.</dd>
</dl> <h3>Log Commands</h3>
<dl> 
<dt><b> volume log &lt;VOLNAME&gt; rotate [BRICK] </b><b></b></dt> 
<dd>Rotate the log file for corresponding volume/brick.</dd> 
<dt><b> volume profile &lt;VOLNAME&gt; {start|info [peek|incremental [peek]|cumulative|clear]|stop} [nfs] </b></dt> 
<dd>Profile operations on the volume. Once started, volume profile &lt;volname&gt; info provides cumulative statistics of the FOPs performed.</dd> 
<dt><b> volume top &lt;VOLNAME&gt; {open|read|write|opendir|readdir|clear} [nfs|brick &lt;brick&gt;] [list-cnt &lt;value&gt;] | {read-perf|write-perf} [bs &lt;size&gt; count &lt;count&gt;] [brick &lt;brick&gt;] [list-cnt &lt;value&gt;] </b></dt> 
<dd>Generates a profile of a volume representing the performance and bottlenecks/hotspots of each brick.</dd> 
<dt><b> volume statedump &lt;VOLNAME&gt; [[nfs|quotad] [all|mem|iobuf|callpool|priv|fd|inode|history]... | [client &lt;hostname:process-id&gt;]] </b></dt> 
<dd>Dumps the in memory state of the specified process or the bricks of the volume.</dd> 
<dt><b> volume sync &lt;HOSTNAME&gt; [all|&lt;VOLNAME&gt;] </b></dt> 
<dd>Sync the volume information from a peer</dd>
</dl> <h3>Peer Commands</h3>
<dl> 
<dt><b> peer probe &lt;HOSTNAME&gt; </b></dt> 
<dd>Probe the specified peer. In case the &lt;HOSTNAME&gt; given belongs to an already probed peer, the peer probe command will add the hostname to the peer if required.</dd> 
<dt><b> peer detach &lt;HOSTNAME&gt; </b></dt> 
<dd>Detach the specified peer.</dd> 
<dt><b> peer status </b></dt> 
<dd>Display the status of peers.</dd> 
<dt><b> pool list </b></dt> 
<dd>List all the nodes in the pool (including localhost)</dd> 
<dt><b> peer help </b></dt> 
<dd>Display help for the peer command.</dd>
</dl> <h3>Quota Commands</h3>
<dl> 
<dt><b> volume quota &lt;VOLNAME&gt; enable </b></dt> 
<dd>Enable quota on the specified volume. This will cause all the directories in the filesystem hierarchy to be accounted and updated thereafter on each operation in the the filesystem. To kick start this accounting, a crawl is done over the hierarchy with an auxiliary client.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; disable </b></dt> 
<dd>Disable quota on the volume. This will disable enforcement and accounting in the filesystem. Any configured limits will be lost.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; limit-usage &lt;PATH&gt; &lt;SIZE&gt; [&lt;PERCENT&gt;] </b></dt> 
<dd>Set a usage limit on the given path. Any previously set limit is overridden to the new value. The soft limit can optionally be specified (as a percentage of hard limit). If soft limit percentage is not provided the default soft limit value for the volume is used to decide the soft limit.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; limit-objects &lt;PATH&gt; &lt;SIZE&gt; [&lt;PERCENT&gt;] </b></dt> 
<dd>Set an inode limit on the given path. Any previously set limit is overridden to the new value. The soft limit can optionally be specified (as a percentage of hard limit). If soft limit percentage is not provided the default soft limit value for the volume is used to decide the soft limit.</dd> 
<dt>NOTE: valid units of SIZE are : B, KB, MB, GB, TB, PB. If no unit is specified, the unit defaults to bytes.</dt> 
 
<dt><b> volume quota &lt;VOLNAME&gt; remove &lt;PATH&gt; </b></dt> 
<dd>Remove any usage limit configured on the specified directory. Note that if any limit is configured on the ancestors of this directory (previous directories along the path), they will still be honored and enforced.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; remove-objects &lt;PATH&gt; </b></dt> 
<dd>Remove any inode limit configured on the specified directory. Note that if any limit is configured on the ancestors of this directory (previous directories along the path), they will still be honored and enforced.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; list &lt;PATH&gt; </b></dt> 
<dd>Lists the usage and limits configured on directory(s). If a path is given only the limit that has been configured on the directory(if any) is displayed along with the directory's usage. If no path is given, usage and limits are displayed for all directories that has limits configured.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; list-objects &lt;PATH&gt; </b></dt> 
<dd>Lists the inode usage and inode limits configured on directory(s). If a path is given only the limit that has been configured on the directory(if any) is displayed along with the directory's inode usage. If no path is given, usage and limits are displayed for all directories that has limits configured.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; default-soft-limit &lt;PERCENT&gt; </b></dt> 
<dd>Set the percentage value for default soft limit for the volume.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; soft-timeout &lt;TIME&gt; </b></dt> 
<dd>Set the soft timeout for the volume. The interval in which limits are retested before the soft limit is breached.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; hard-timeout &lt;TIME&gt; </b></dt> 
<dd>Set the hard timeout for the volume. The interval in which limits are retested after the soft limit is breached.</dd> 
<dt><b> volume quota &lt;VOLNAME&gt; alert-time &lt;TIME&gt; </b></dt> 
<dd>Set the frequency in which warning messages need to be logged (in the brick logs) once soft limit is breached.</dd> 
<dt><b> volume inode-quota &lt;VOLNAME&gt; enable/disable </b></dt> 
<dd>Enable/disable inode-quota for &lt;VOLNAME&gt;</dd> 
<dt><b> volume quota help </b></dt> 
<dd>Display help for volume quota commands</dd> 
<dt>NOTE: valid units of time and their symbols are : hours(h/hr), minutes(m/min), seconds(s/sec), weeks(w/wk), Days(d/days).</dt> 

</dl> <h3>Geo-replication Commands</h3>
<dl> 
<dt><i> Note</i>: password-less ssh, from the primary node (where these commands are executed) to the secondary node &lt;SECONDARY_HOST&gt;, is a prerequisite for the geo-replication commands.</dt> 
 
<dt><b> system:: execute gsec_create</b></dt> 
<dd>Generates pem keys which are required for push-pem</dd> 
<dt><b> volume geo-replication &lt;PRIMARY_VOL&gt; &lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt; create [[ssh-port n][[no-verify]|[push-pem]]] [force]</b></dt> 
<dd>Create a new geo-replication session from &lt;PRIMARY_VOL&gt; to &lt;SECONDARY_HOST&gt; host machine having &lt;SECONDARY_VOL&gt;. Use ssh-port n if custom SSH port is configured in secondary nodes. Use no-verify if the rsa-keys of nodes in primary volume is distributed to secondary nodes through an external agent. Use push-pem to push the keys automatically.</dd> 
<dt><b> volume geo-replication &lt;PRIMARY_VOL&gt; &lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt; {start|stop} [force] </b></dt> 
<dd>Start/stop the geo-replication session from &lt;PRIMARY_VOL&gt; to &lt;SECONDARY_HOST&gt; host machine having &lt;SECONDARY_VOL&gt;.</dd> 
<dt><b> volume geo-replication [&lt;PRIMARY_VOL&gt; [&lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt;]] status [detail] </b></dt> 
<dd>Query status of the geo-replication session from &lt;PRIMARY_VOL&gt; to &lt;SECONDARY_HOST&gt; host machine having &lt;SECONDARY_VOL&gt;.</dd> 
<dt><b> volume geo-replication &lt;PRIMARY_VOL&gt; &lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt; {pause|resume} [force] </b></dt> 
<dd>Pause/resume the geo-replication session from &lt;PRIMARY_VOL&gt; to &lt;SECONDARY_HOST&gt; host machine having &lt;SECONDARY_VOL&gt;.</dd> 
<dt><b> volume geo-replication &lt;PRIMARY_VOL&gt; &lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt; delete [reset-sync-time]</b></dt> 
<dd>Delete the geo-replication session from &lt;PRIMARY_VOL&gt; to &lt;SECONDARY_HOST&gt; host machine having &lt;SECONDARY_VOL&gt;. Optionally you can also reset the sync time in case you need to resync the entire volume on session recreate.</dd> 
<dt><b> volume geo-replication &lt;PRIMARY_VOL&gt; &lt;SECONDARY_HOST&gt;::&lt;SECONDARY_VOL&gt; config [[!]&lt;options&gt; [&lt;value&gt;]] </b></dt> 
<dd>View (when no option provided) or set configuration for this geo-replication session. Use &quot;!&lt;OPTION&gt;&quot; to reset option &lt;OPTION&gt; to default value.</dd>
</dl> <h3>Bitrot Commands</h3>
<dl> 
<dt><b> volume bitrot &lt;VOLNAME&gt; {enable|disable} </b></dt> 
<dd>Enable/disable bitrot for volume &lt;VOLNAME&gt;</dd> 
<dt><b> volume bitrot &lt;VOLNAME&gt; signing-time &lt;time-in-secs&gt; </b></dt> 
<dd>Waiting time for an object after last fd is closed to start signing process.</dd> 
<dt><b> volume bitrot &lt;VOLNAME&gt; signer-threads &lt;count&gt; </b></dt> 
<dd>Number of signing process threads. Usually set to number of available cores.</dd> 
<dt><b> volume bitrot &lt;VOLNAME&gt; scrub-throttle {lazy|normal|aggressive} </b></dt> 
<dd>Scrub-throttle value is a measure of how fast or slow the scrubber scrubs the filesystem for volume &lt;VOLNAME&gt;</dd> 
<dt><b> volume bitrot &lt;VOLNAME&gt; scrub-frequency {hourly|daily|weekly|biweekly|monthly} </b></dt> 
<dd>Scrub frequency for volume &lt;VOLNAME&gt;</dd> 
<dt><b> volume bitrot &lt;VOLNAME&gt; scrub {pause|resume|status|ondemand} </b></dt> 
<dd>Pause/Resume scrub. Upon resume, scrubber continues where it left off. status option shows the statistics of scrubber. ondemand option starts the scrubbing immediately if the scrubber is not paused or already running.</dd> 
<dt><b> volume bitrot help </b></dt> 
<dd>Display help for volume bitrot commands</dd>
</dl> <h3>Snapshot Commands</h3>
<dl> 
<dt><b> snapshot create &lt;snapname&gt; &lt;volname&gt; [no-timestamp] [description &lt;description&gt;] [force] </b></dt> 
<dd>Creates a snapshot of a GlusterFS volume. User can provide a snap-name and a description to identify the snap. Snap will be created by appending timestamp in GMT. User can override this behaviour using &quot;no-timestamp&quot; option. The description cannot be more than 1024 characters. To be able to take a snapshot, volume should be present and it should be in started state.</dd> 
<dt><b> snapshot restore &lt;snapname&gt; </b></dt> 
<dd>Restores an already taken snapshot of a GlusterFS volume. Snapshot restore is an offline activity therefore if the volume is online (in started state) then the restore operation will fail. Once the snapshot is restored it will not be available in the list of snapshots.</dd> 
<dt><b> snapshot clone &lt;clonename&gt; &lt;snapname&gt; </b></dt> 
<dd>Create a clone of a snapshot volume, the resulting volume will be GlusterFS volume. User can provide a clone-name. To be able to take a clone, snapshot should be present and it should be in activated state.</dd> 
<dt><b> snapshot delete ( all | &lt;snapname&gt; | volume &lt;volname&gt; ) </b></dt> 
<dd>If snapname is specified then mentioned snapshot is deleted. If volname is specified then all snapshots belonging to that particular volume is deleted. If keyword *all* is used then all snapshots belonging to the system is deleted.</dd> 
<dt><b> snapshot list [volname] </b></dt> 
<dd>Lists all snapshots taken. If volname is provided, then only the snapshots belonging to that particular volume is listed.</dd> 
<dt><b> snapshot info [snapname | (volume &lt;volname&gt;)] </b></dt> 
<dd>This command gives information such as snapshot name, snapshot UUID, time at which snapshot was created, and it lists down the snap-volume-name, number of snapshots already taken and number of snapshots still available for that particular volume, and the state of the snapshot. If snapname is specified then info of the mentioned snapshot is displayed. If volname is specified then info of all snapshots belonging to that volume is displayed. If both snapname and volname is not specified then info of all the snapshots present in the system are displayed.</dd> 
<dt><b> snapshot status [snapname | (volume &lt;volname&gt;)] </b></dt> 
<dd>This command gives status of the snapshot. The details included are snapshot brick path, volume group(LVM details), status of the snapshot bricks, PID of the bricks, data percentage filled for that particular volume group to which the snapshots belong to, and total size of the logical volume. <p>If snapname is specified then status of the mentioned snapshot is displayed. If volname is specified then status of all snapshots belonging to that volume is displayed. If both snapname and volname is not specified then status of all the snapshots present in the system are displayed.</p> </dd> 
<dt><b> snapshot config [volname] ([snap-max-hard-limit &lt;count&gt;] [snap-max-soft-limit &lt;percent&gt;]) | ([auto-delete &lt;enable|disable&gt;]) | ([activate-on-create &lt;enable|disable&gt;])</b></dt> 
<dd>Displays and sets the snapshot config values. <p>snapshot config without any keywords displays the snapshot config values of all volumes in the system. If volname is provided, then the snapshot config values of that volume is displayed.</p> <p>Snapshot config command along with keywords can be used to change the existing config values. If volname is provided then config value of that volume is changed, else it will set/change the system limit.</p> <p>snap-max-soft-limit and auto-delete are global options, that will be inherited by all volumes in the system and cannot be set to individual volumes.</p> <p>snap-max-hard-limit can be set globally, as well as per volume. The lowest limit between the global system limit and the volume specific limit, becomes the &quot;Effective snap-max-hard-limit&quot; for a volume.</p> <p>snap-max-soft-limit is a percentage value, which is applied on the &quot;Effective snap-max-hard-limit&quot; to get the &quot;Effective snap-max-soft-limit&quot;.</p> <p>When auto-delete feature is enabled, then upon reaching the &quot;Effective snap-max-soft-limit&quot;, with every successful snapshot creation, the oldest snapshot will be deleted.</p> <p>When auto-delete feature is disabled, then upon reaching the &quot;Effective snap-max-soft-limit&quot;, the user gets a warning with every successful snapshot creation.</p> <p>When auto-delete feature is disabled, then upon reaching the &quot;Effective snap-max-hard-limit&quot;, further snapshot creations will not be allowed.</p> <p>activate-on-create is disabled by default. If you enable activate-on-create, then further snapshot will be activated during the time of snapshot creation.</p> </dd> 
<dt><b> snapshot activate &lt;snapname&gt; </b></dt> 
<dd>Activates the mentioned snapshot. <p>Note : By default the snapshot is activated during snapshot creation.</p> </dd> 
<dt><b> snapshot deactivate &lt;snapname&gt; </b></dt> 
<dd>Deactivates the mentioned snapshot.</dd> 
<dt><b> snapshot help </b></dt> 
<dd>Display help for the snapshot commands.</dd>
</dl> <h3>Self-heal Commands</h3>
<dl> 
<dt><b> volume heal &lt;VOLNAME&gt;</b></dt> 
<dd>Triggers index self heal for the files that need healing.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; [enable | disable]</b></dt> 
<dd>Enable/disable self-heal-daemon for volume &lt;VOLNAME&gt;.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; full</b></dt> 
<dd>Triggers self heal on all the files.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; info </b></dt> 
<dd>Lists the files that need healing.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; info split-brain </b></dt> 
<dd>Lists the files which are in split-brain state.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; statistics </b></dt> 
<dd>Lists the crawl statistics.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; statistics heal-count </b></dt> 
<dd>Displays the count of files to be healed.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; statistics heal-count replica &lt;HOSTNAME:BRICKNAME&gt; </b></dt> 
<dd>Displays the number of files to be healed from a particular replica subvolume to which the brick &lt;HOSTNAME:BRICKNAME&gt; belongs.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; split-brain bigger-file &lt;FILE&gt; </b></dt> 
<dd>Performs healing of &lt;FILE&gt; which is in split-brain by choosing the bigger file in the replica as source.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; split-brain source-brick &lt;HOSTNAME:BRICKNAME&gt; </b></dt> 
<dd>Selects &lt;HOSTNAME:BRICKNAME&gt; as the source for all the files that are in split-brain in that replica and heals them.  </dd> 
<dt><b> volume heal &lt;VOLNAME&gt; split-brain source-brick &lt;HOSTNAME:BRICKNAME&gt; &lt;FILE&gt; </b></dt> 
<dd>Selects the split-brained &lt;FILE&gt; present in &lt;HOSTNAME:BRICKNAME&gt; as source and completes heal.</dd>
</dl> <h3>Other Commands</h3>
<dl> 
<dt><b> get-state [&lt;daemon&gt;] [[odir &lt;/path/to/output/dir/&gt;] [file &lt;filename&gt;]] [detail|volumeoptions] </b></dt> 
<dd>Get local state representation of mentioned daemon and store data in provided path information</dd> 
<dt><b> help </b></dt> 
<dd>Display the command options.</dd> 
<dt><b> quit </b></dt> 
<dd>Exit the gluster command line interface.  </dd>
</dl> <h2>FILES</h2>
<p>/var/lib/glusterd/*</p> <h2>SEE ALSO</h2>
<pre><b>fusermount</b>(1), <b>mount.glusterfs</b>(8), <b>glusterfs</b>(8), <b>glusterd</b>(8)
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright(c) 2006-2011  Gluster, Inc.  &lt;http://www.gluster.com&gt;</pre>
