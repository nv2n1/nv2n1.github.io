---
title: "backup_deletedump(8)"
name: "backup_deletedump"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_deletedump/"
description: "backup_deletedump – Deletes one or more dump records from the Backup Database"
---

<p>backup_deletedump – Deletes one or more dump records from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup deletedump [-dumpid &lt;dump id&gt;+] [-from &lt;date time&gt;+] [-to &lt;date time&gt;+] [-portoffset &lt;TC port offset&gt;] [-groupid &lt;group ID&gt;] [-dbonly] [-force] [-dryrun | -n] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup dele [-d &lt;dump id&gt;+] [-fr &lt;date time&gt;+] [-t &lt;date time&gt;+] [-p &lt;TC port offset&gt;] [-g &lt;group ID&gt;] [-db] [-fo] [-l] [-dryrun | -n] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup deletedump</b> command deletes one or more dump records from the Backup Database. Either use the <b>-dumpid</b> argument to specify the dump ID number of one or more dumps, or use the <b>-from</b> and <b>-to</b> arguments to delete the records for all regular dumps created during the time period bracketed by the specified values.</p>
<p>Use this command to remove dump records that are incorrect (possibly because a dump operation was interrupted or failed), or that correspond to dumps that are expired or otherwise no longer needed.</p> <h2>CAUTIONS</h2>
<p>The only way to remove the dump record for an appended dump is to remove the record for its initial dump, and doing so removes the records for all of the initial dump's associated appended dumps.</p>
<p>The only way to remove the record for a Backup Database dump (created with the <b>backup savedb</b> command) is to specify its dump ID number with the <b>-dumpid</b> argument. Using the <b>-from</b> and <b>-to</b> arguments never removes database dump records.</p>
<p>Removing records of a dump makes it impossible to restore data from the corresponding tapes or from any dump that refers to the deleted dump as its parent, directly or indirectly. That is, restore operations must begin with the full dump and continue with each incremental dump in order. If the records for a specific dump are removed, it is not possible to restore data from later incremental dumps unless the deleted records are restored by running the <b>backup scantape</b> command with the <b>-dbadd</b> flag.</p>
<p>If a dump set contains any dumps that were created outside the time range specified by the <b>-from</b> and <b>-to</b> arguments, the command does not delete any of the records associated with the dump set, even if some of them represent dumps created during the time range.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dumpid</b> &lt;<i>dump id</i>&gt;+</dt> 
<dd>Specifies the dump ID of each dump record to delete. The corresponding dumps must be initial dumps; it is not possible to delete appended dump records directly, but only by deleting the record of their associated initial dump. Using this argument is the only way to delete records of Backup Database dumps (created with the <b>backup savedb</b> command). <p>Provide either this argument or the <b>-to</b> (and optionally <b>-from</b>) argument.</p> </dd> 
<dt><b>-from</b> &lt;<i>date time</i>&gt;+</dt> 
<dd>Specifies the beginning of a range of dates; the record for any dump created during the indicated period of time is deleted. <p>Omit this argument to indicate the default of midnight (00:00 hours) on 1 January 1970 (UNIX time zero), or provide a date value in the format <i>mm/dd/yyyy</i> [<i>hh:MM</i>]. The month (<i>mm</i>), day (<i>dd</i>), and year (<i>yyyy</i>) are required. The hour and minutes (<i>hh:MM</i>) are optional, but if provided must be in 24-hour format (for example, the value &quot;14:36&quot; represents 2:36 p.m.). If omitted, the time defaults to midnight (00:00 hours).</p> <p>The <b>-to</b> argument must be provided along with this one.</p> </dd> 
<dt><b>-to</b> &lt;<i>date time</i>&gt;+</dt> 
<dd>Specifies the end of a range of dates; the record of any dump created during the range is deleted from the Backup Database. <p>Provide either the value &quot;NOW&quot; to indicate the current date and time, or a date value in the same format as for the <b>-from</b> argument. Valid values for the year (<i>yyyy</i>) range from 1970 to 2037; higher values are not valid because the latest possible date in the standard UNIX representation is in February 2038. The command interpreter automatically reduces any later date to the maximum value.</p> <p>If the time portion (<i>hh:MM</i>) is omitted, it defaults to 59 seconds after midnight (00:00:59 hours). Similarly, the <b>backup</b> command interpreter automatically adds 59 seconds to any time value provided. In both cases, adding 59 seconds compensates for how the Backup Database and <b>backup</b> <b>dumpinfo</b> command represent dump creation times in hours and minutes only. For example, the Database records a creation timestamp of &quot;20:55&quot; for any dump operation that begins between 20:55:00 and 20:55:59. Automatically adding 59 seconds to a time thus includes the records for all dumps created during that minute.</p> <p>Provide either this argument, or the <b>-dumpid</b> argument. This argument is required if the <b>-from</b> argument is provided.</p> <p><b>Caution:</b> Specifying the value &quot;NOW&quot; for this argument when the <b>-from</b> argument is omitted deletes all dump records from the Backup Database (except for Backup Database dump records created with the <b>backup savedb</b> command).</p> </dd> 
<dt><b>-groupid</b> &lt;<i>group id</i>&gt;</dt> 
<dd>Delete all dumps associated with the given group ID. If <b>-from</b> and <b>-to</b> are also given, then we only delete dumps that are both a part of this group ID, and fall within the time range specified by <b>-from</b> and <b>-to</b>.</dd> 
<dt><b>-dbonly</b></dt> 
<dd>If this option is specified, only delete the dump from the budb; do not contact the Tape Coordinator at all.</dd> 
<dt><b>-force</b></dt> 
<dd>By default, we attempt to delete the specified dumps from the Tape Coordinator before deleting the dumps from the budb. If the Tape Coordinator operation fails, then we do not delete the dumps from the budb. If the <b>-force</b> option is given, we will delete the specified dumps from the budb, even if deleting the dumps on the Tape Coordinator fails.</dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator to contact for this operation.</dd> 
<dt><b>-dryrun</b> | <b>-n</b></dt> 
<dd>Prints out information about what actions would be taken to run this command, but do not actually perform those actions.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>At the conclusion of processing, the output lists the dump IDs of all dump records deleted in the following format:</p>

<pre>   The following dumps were deleted:
        dump ID 1
        dump ID 2
        etc.
</pre> <h2>EXAMPLES</h2>
<p>The following command deletes the dump record with dump ID 653777462, and for any appended dumps associated with it:</p>

<pre>   % backup deletedump -dumpid 653777462
   The following dumps were deleted:
        653777462
</pre>
<p>The following command deletes the Backup Database record of all dumps created between midnight on 1 January 1997 and 23:59:59 hours on 31 December 1997:</p>

<pre>   % backup deletedump -from 01/01/1997 -to 12/31/1997
   The following dumps were deleted:
        598324045
        598346873
           ...
           ...
        653777523
        653779648
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_dumpinfo</b>(8), <b>backup_scantape</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
