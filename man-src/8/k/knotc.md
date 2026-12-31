---
title: "knotc(8)"
name: "knotc"
section: "8"
letter: "k"
url: "/docs/linux/man/8-knotc/"
description: "knotc – Knot DNS control utility"
---

<p>knotc – Knot DNS control utility</p> <h2>SYNOPSIS</h2>
<pre><code>knotc [config_option] [options] [action]</code></pre><h2>DESCRIPTION</h2>
<p>This program controls a running <i>knotd</i> process using a socket.</p>
<p>If an <i>action</i> is specified, it is performed and <i>knotc</i> exits, otherwise the program is executed in the interactive mode.</p> <h3>Config options</h3> <dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use a textual configuration file (default is <b>/usr/local/etc/knot/knot.conf</b>).</dd> 
<dt><b>-C</b>, <b>--confdb</b> <i>directory</i></dt> 
<dd>Use a binary configuration database directory (default is <b>/usr/local/var/lib/knot/confdb</b>). The default configuration database, if exists, has a preference to the default configuration file.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-m</b>, <b>--max-conf-size</b> <i>MiB</i></dt> 
<dd>Set maximum size of the configuration database (default is 500 MiB, maximum 10000 MiB).</dd> 
<dt><b>-s</b>, <b>--socket</b> <i>path</i></dt> 
<dd>Use a control UNIX socket path (default is <b>/usr/local/var/run/knot/knot.sock</b>).</dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>seconds</i></dt> 
<dd>Use a control timeout in seconds. Set to 0 for infinity (default is 60). The control socket operations are also subject to the <i>timeout</i> parameter set on the server side in server's Control configuration section.</dd> 
<dt><b>-b</b>, <b>--blocking</b></dt> 
<dd>Zone event trigger commands wait until the event is finished. Control timeout is set to infinity if not forced by explicit timeout specification.</dd> 
<dt><b>-e</b>, <b>--extended</b></dt> 
<dd>Show extended output (even empty items in zone status).</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Forced operation. Overrides some checks.</dd> 
<dt><b>-x</b>, <b>--mono</b></dt> 
<dd>Don't generate colorized output.</dd> 
<dt><b>-X</b>, <b>--color</b></dt> 
<dd>Force colorized output in extended output or to a pipe.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h3>Actions</h3> <dl> 
<dt><b>status</b> [<i>detail</i>]</dt> 
<dd>Check if the server is running. Details are <b>version</b> for the running server version, <b>workers</b> for the numbers of worker threads, <b>configure</b> for the configure summary, or <b>cert-key</b> for the public key pin of the currently used certificate.</dd>
</dl><dl> 
<dt><b>stop</b></dt> 
<dd>Stop the server if running.</dd>
</dl><dl> 
<dt><b>reload</b></dt> 
<dd>Reload the server configuration and modified zone files, and reopen the log files if they are configured. All open zone transactions will be aborted!</dd>
</dl><dl> 
<dt><b>stats</b> [<i>module</i>[<b>.</b><i>counter</i>]]</dt> 
<dd>Show global statistics counter(s). To print also counters with value 0, use force option.</dd>
</dl><dl> 
<dt><b>zone-check</b> [<i>zone</i>...]</dt> 
<dd>Test if the server can load the zone. Semantic checks are executed if enabled in the configuration. If invoked with the force option, an error is returned when semantic check warning appears. (*)</dd>
</dl><dl> 
<dt><b>zone-status</b> [<i>zone</i>...] [<i>filter</i>]</dt> 
<dd>Show the zone status. Filters are <b>+role</b>, <b>+serial</b>, <b>+transaction</b>, <b>+events</b>, <b>+freeze</b>, and <b>+catalog</b>. Empty zone parameters are omitted, unless the <b>--extended</b> option is used. A single dash in the output represents an unset value. Automatic colorization can be overruled using the <b>--mono</b> and <b>--color</b> options. <p>The color code is: <i>green</i> - zone acts as a master / <i>red</i> - zone acts as a slave, <i>bold font (highlited)</i> - zone is active / <i>normal</i> - zone is empty, <i>underscored</i> - zone is an interpreted catalog member.</p> </dd>
</dl><dl> 
<dt><b>zone-reload</b> [<i>zone</i>...]</dt> 
<dd>Trigger a zone reload from a disk without checking its modification time. For secondary zone, the refresh event from primary server(s) is scheduled; for primary zone, the notify event to secondary server(s) is scheduled. An open zone transaction will be aborted! If invoked with the force option, also zone modules will be re-loaded, but blocking mode might not work reliably. (#)</dd>
</dl><dl> 
<dt><b>zone-refresh</b> [<i>zone</i>...]</dt> 
<dd>Trigger a check for the zone serial on the zone's primary server. If the primary server has a newer zone, a transfer is scheduled. This command is valid for secondary zones. (#)</dd>
</dl><dl> 
<dt><b>zone-retransfer</b> [<i>zone</i>...]</dt> 
<dd>Trigger a zone transfer from the zone's primary server. The server doesn't check the serial of the primary server's zone. This command is valid for secondary zones. (#)</dd>
</dl><dl> 
<dt><b>zone-notify</b> [<i>zone</i>...]</dt> 
<dd>Trigger a NOTIFY message to all configured remotes. This can help in cases when previous NOTIFY had been lost or the secondary servers have been offline. (#)</dd>
</dl><dl> 
<dt><b>zone-flush</b> [<i>zone</i>...] [<b>+outdir</b> <i>directory</i>]</dt> 
<dd>Trigger a zone journal flush to the configured zone file. If zonefile synchronization is disabled, the force option must be used. If an output directory is specified, the current zone is immediately dumped (in the blocking mode) to a zone file in the specified directory. See <i>Notes</i> below about the directory permissions. (#)</dd>
</dl><dl> 
<dt><b>zone-backup</b> [<i>zone</i>...] <b>+backupdir</b> <i>directory</i> [<i>filter</i>...]</dt> 
<dd>Trigger a zone data and metadata backup to a specified directory. Available filters are <b>+zonefile</b>, <b>+journal</b>, <b>+timers</b>, <b>+kaspdb</b>, <b>+keysonly</b>, <b>+catalog</b>, <b>+quic</b>, and their negative counterparts <b>+nozonefile</b>, <b>+nojournal</b>, <b>+notimers</b>, <b>+nokaspdb</b>, <b>+nokeysonly</b>, <b>+nocatalog</b>, and <b>+noquic</b>. With these filters set, zone contents, zone's journal, zone-related timers, zone-related data in the KASP database together with keys (or keys without the KASP database), zone's catalog, and the server QUIC key and certificate, respectively, are backed up, or omitted from the backup. By default, filters <b>+zonefile</b>, <b>+timers</b>, <b>+kaspdb</b>, <b>+catalog</b>, <b>+quic</b>, <b>+nojournal</b>, and <b>+nokeysonly</b> are set for backup. The same defaults are set for restore, with the only difference being <b>+noquic</b>. Setting a filter for an item doesn't change the default settings for other items. The only exception is <b>+keysonly</b>, which disables all other filters by default, but they can still be turned on explicitly. If zone flushing is disabled, the original zone file is backed up instead of writing out zone contents to a file. When backing-up a catalog zone, it is recommended to prevent ongoing changes to it by use of <b>zone-freeze</b>. The force option allows an already existing backupdir to be overwritten. See <i>Notes</i> below about the directory permissions. (#)</dd>
</dl><dl> 
<dt><b>zone-restore</b> [<i>zone</i>...] <b>+backupdir</b> <i>directory</i> [<i>filter</i>...]</dt> 
<dd>Trigger a zone data and metadata restore from a specified backup directory. Optional filters are equivalent to the same filters of <b>zone-backup</b>. Restore from backups created by Knot DNS releases prior to 3.1 is possible with the force option. See <i>Notes</i> below about the directory permissions. (#)</dd>
</dl><dl> 
<dt><b>zone-sign</b> [<i>zone</i>...]</dt> 
<dd>Trigger a DNSSEC re-sign of the zone. Existing signatures will be dropped. This command is valid for zones with DNSSEC signing enabled. (#)</dd>
</dl><dl> 
<dt><b>zone-validate</b> [<i>zone</i>...]</dt> 
<dd>Trigger a DNSSEC validation of the zone. If the validation fails and the zone is secondary, the zone expires immediately! (#)</dd>
</dl><dl> 
<dt><b>zone-keys-load</b> [<i>zone</i>...]</dt> 
<dd>Trigger a load of DNSSEC keys and other signing material from KASP database (which might have been altered manually). If suitable, re-sign the zone afterwards (keeping valid signatures intact). (#)</dd>
</dl><dl> 
<dt><b>zone-key-rollover</b> <i>zone</i> <i>key_type</i></dt> 
<dd>Trigger immediate key rollover. Publish new key and start a key rollover, even when the key has a lifetime to go. Key type can be <b>ksk</b> (also for CSK) or <b>zsk</b>. This command is valid for zones with DNSSEC signing and automatic key management enabled. Note that complete key rollover consists of several steps and the blocking mode relates to the initial one only! (#)</dd>
</dl><dl> 
<dt><b>zone-ksk-submitted</b> <i>zone</i>... [<b>+ttl</b> <i>seconds</i>]</dt> 
<dd>Use when the zone's KSK rollover is in submission phase. By calling this command the user confirms manually that the parent zone contains DS record for the new KSK in submission phase and the old KSK can be retired. The optional <b>+ttl</b> parameter specifies the parent DS's TTL and possibly other delays, with the effect that the removal of old KSK is postponed by this number of seconds. (#)</dd>
</dl><dl> 
<dt><b>zone-freeze</b> [<i>zone</i>...]</dt> 
<dd>Trigger a zone freeze. All running events will be finished and all new and pending (planned) zone-changing events (load, refresh, update, flush, and DNSSEC signing) will be held up until the zone is thawed. Up to 8 (this limit is hardcoded) DDNS updates per zone will be queued, subsequent updates will be refused. Zone freeze state does not persist across server restarts! (#)</dd>
</dl><dl> 
<dt><b>zone-thaw</b> [<i>zone</i>...]</dt> 
<dd>Trigger dismissal of zone freeze. (#)</dd>
</dl><dl> 
<dt><b>zone-xfr-freeze</b> [<i>zone</i>...]</dt> 
<dd>Temporarily disable outgoing AXFR/IXFR for the zone(s). Zone transfer freeze state persists across server restarts. (#)</dd>
</dl><dl> 
<dt><b>zone-xfr-thaw</b> [<i>zone</i>...]</dt> 
<dd>Dismiss outgoing XFR freeze. (#)</dd>
</dl><dl> 
<dt><b>zone-read</b> <i>zone</i> [<i>owner</i> [<i>type</i>]]</dt> 
<dd>Get zone data that are currently being presented.</dd>
</dl><dl> 
<dt><b>zone-begin</b> <i>zone</i>... [<b>+benevolent</b>]</dt> 
<dd>Begin a zone transaction. If <b>+benevolent</b> is used, the transaction will be committed even if it contains removals of non-existent records or additions of existing records.</dd>
</dl><dl> 
<dt><b>zone-commit</b> <i>zone</i>...</dt> 
<dd>Commit the zone transaction. All changes are applied to the zone.</dd>
</dl><dl> 
<dt><b>zone-abort</b> <i>zone</i>...</dt> 
<dd>Abort the zone transaction. All changes are discarded.</dd>
</dl><dl> 
<dt><b>zone-diff</b> <i>zone</i></dt> 
<dd>Get zone changes within the transaction.</dd>
</dl><dl> 
<dt><b>zone-get</b> <i>zone</i> [<i>owner</i> [<i>type</i>]]</dt> 
<dd>Get zone data within the transaction.</dd>
</dl><dl> 
<dt><b>zone-set</b> <i>zone</i> <i>owner</i> [<i>ttl</i>] <i>type</i> <i>rdata</i></dt> 
<dd>Add zone record within the transaction. The first record in a rrset requires a ttl value specified.</dd>
</dl><dl> 
<dt><b>zone-unset</b> <i>zone</i> <i>owner</i> [<i>type</i> [<i>rdata</i>]]</dt> 
<dd>Remove zone data within the transaction.</dd>
</dl><dl> 
<dt><b>zone-purge</b> <i>zone</i>... [<b>+orphan</b>] [<i>filter</i>...]</dt> 
<dd>Purge zone data, zone file, journal, timers, and/or KASP data of specified zones. Available filters are <b>+expire</b>, <b>+zonefile</b>, <b>+journal</b>, <b>+timers</b>, <b>+kaspdb</b>, and <b>+catalog</b>. If no filter is specified, all filters are enabled. If the zone is no longer configured, add <b>+orphan</b> parameter (zone file cannot be purged in this case). When purging orphans, always check the server log for possible errors. For proper operation, it's necessary to prevent ongoing changes to the zone and triggering of zone related events during purge; use of <b>zone-freeze</b> is advisable. This command always requires the force option. (#)</dd>
</dl><dl> 
<dt><b>zone-stats</b> <i>zone</i> [<i>module</i>[<b>.</b><i>counter</i>]]</dt> 
<dd>Show zone statistics counter(s). To print also counters with value 0, use force option.</dd>
</dl><dl> 
<dt><b>zone-serial-set</b> <i>zone</i> [[<b>+</b>]<i>serial</i>]</dt> 
<dd>Set the zone SOA serial to the specified value. If the argument is prefixed with <b>+</b>, the serial is incremented by that value (the special constant <b>MAX</b> can be used to increment by the maximum allowed value 2147483647). If the zone transaction is open, both reading and writing of the SOA serial occur within that transaction. Otherwise, a short-lived transaction is created and committed solely for setting the new SOA serial. If no argument is specified, the current zone SOA serial is returned.</dd>
</dl><dl> 
<dt><b>conf-init</b></dt> 
<dd>Initialize the configuration database. If the database doesn't exist yet, execute this command as an intended user to ensure the server is permitted to access the database (e.g. <i>sudo -u knot knotc conf-init</i>). (*)</dd>
</dl><dl> 
<dt><b>conf-check</b></dt> 
<dd>Check the server configuration. (*)</dd>
</dl><dl> 
<dt><b>conf-import</b> <i>filename</i> [<b>+nopurge</b>]</dt> 
<dd>Import a configuration file into the configuration database. If the database doesn't exist yet, execute this command as an intended user to ensure the server is permitted to access the database (e.g. <i>sudo -u knot knotc conf-import ...</i>). An optional filter <b>+nopurge</b> prevents possibly existing configuration database from purging before the import itself. Also ensure the server is not using the configuration database at the same time! (*)</dd>
</dl><dl> 
<dt><b>conf-export</b> [<i>filename</i>] [<b>+schema</b>]</dt> 
<dd>Export the configuration database (or JSON schema) into a file or stdout. (*)</dd>
</dl><dl> 
<dt><b>conf-list</b> [<i>item</i>]</dt> 
<dd>List the configuration database sections or section items.</dd>
</dl><dl> 
<dt><b>conf-read</b> [<i>item</i>]</dt> 
<dd>Read the item from the active configuration database.</dd>
</dl><dl> 
<dt><b>conf-begin</b></dt> 
<dd>Begin a writing configuration database transaction. Only one transaction can be opened at a time.</dd>
</dl><dl> 
<dt><b>conf-commit</b></dt> 
<dd>Commit the configuration database transaction.</dd>
</dl><dl> 
<dt><b>conf-abort</b></dt> 
<dd>Rollback the configuration database transaction.</dd>
</dl><dl> 
<dt><b>conf-diff</b> [<i>item</i>]</dt> 
<dd>Get the item difference in the transaction.</dd>
</dl><dl> 
<dt><b>conf-get</b> [<i>item</i>]</dt> 
<dd>Get the item data from the transaction.</dd>
</dl><dl> 
<dt><b>conf-set</b> <i>item</i> [<i>data</i>...]</dt> 
<dd>Set the item data in the transaction.</dd>
</dl><dl> 
<dt><b>conf-unset</b> [<i>item</i>] [<i>data</i>...]</dt> 
<dd>Unset the item data in the transaction.</dd>
</dl><h3>Notes</h3>
<p>Empty or <b>--</b> <i>zone</i> parameter means all zones or all zones with a transaction.</p>
<p>Use <b>@</b> <i>owner</i> to denote the zone name.</p>
<p>Type <i>item</i> parameter in the form of <i>section</i>[<b>[</b><i>id</i><b>]</b>][<b>.</b><i>name</i>].</p>
<p>(*) indicates a local operation which requires a configuration.</p>
<p>(#) indicates an optionally blocking operation.</p>
<p>The <b>-b</b> and <b>-f</b> options can be placed right after the command name.</p>
<p>Responses returned by <i>knotc</i> commands depend on the mode:</p> <ul> <li>In the blocking mode, <i>knotc</i> reports if an error occurred during processing of the command by the server. If an error is reported, a more detailed information about the failure can usually be found in the server log.</li> <li>In the non-blocking (default) mode, <i>knotc</i> doesn't report processing errors. The <i>OK</i> response to triggering commands means that the command has been successfully sent to the server. To verify if the operation succeeded, it's necessary to check the server log.</li>
</ul><p>Actions <b>zone-flush</b>, <b>zone-backup</b>, and <b>zone-restore</b> are carried out by the <i>knotd</i> process. The directory specified must be accessible to the user account that <i>knotd</i> runs under and if the directory already exists, its permissions must be appropriate for that user account.</p> <h3>Interactive mode</h3>
<p>The utility provides interactive mode with basic line editing functionality, command completion, and command history.</p>
<p>Interactive mode behavior can be customized in <i>~/.editrc</i>. Refer to <b><a href="/docs/linux/man/5-editrc/">editrc</a>(5)</b> for details.</p>
<p>Command history is saved in <i>~/.knotc_history</i>.</p> <h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2> <h3>Reload the whole server configuration</h3> 
<pre>$ knotc reload
</pre>
<h3>Flush the example.com and example.org zones</h3> 
<pre>$ knotc zone-flush example.com example.org
</pre>
<h3>Get the current server configuration</h3> 
<pre>$ knotc conf-read server
</pre>
<h3>Get the list of the current zones</h3> 
<pre>$ knotc conf-read zone.domain
</pre>
<h3>Get the primary servers for the example.com zone</h3> 
<pre>$ knotc conf-read 'zone[example.com].master'
</pre>
<h3>Add example.org zone with a zonefile location</h3> 
<pre>$ knotc conf-begin
$ knotc conf-set 'zone[example.org]'
$ knotc conf-set 'zone[example.org].file' '/var/zones/example.org.zone'
$ knotc conf-commit
</pre>
<h3>Get the SOA record for each configured zone</h3> 
<pre>$ knotc zone-read -- @ SOA
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-knotd/">knotd</a>(8)</b>, <b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>, <b><a href="/docs/linux/man/5-editrc/">editrc</a>(5)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
