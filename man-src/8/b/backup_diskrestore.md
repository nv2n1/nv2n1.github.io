---
title: "backup_diskrestore(8)"
name: "backup_diskrestore"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_diskrestore/"
description: "backup_diskrestore – Restores the entire contents of a partition"
---

<p>backup_diskrestore – Restores the entire contents of a partition</p> <h2>SYNOPSIS</h2>
<p>backup diskrestore -server &lt;machine to restore&gt; -partition &lt;partition to restore&gt; [-portoffset &lt;TC port offset&gt;+] [-newserver &lt;destination machine&gt;] [-newpartition &lt;destination partition&gt;] [-extension &lt;new volume name extension&gt;] [-dryrun | -n] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup di -s &lt;machine to restore&gt; -pa &lt;partition to restore&gt; [-po &lt;TC port offset&gt;+] [-news &lt;destination machine&gt;] [-newp &lt;destination partition&gt;] [-e &lt;new volume name extension&gt;] [-dryrun | -n] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup diskrestore</b> command restores all of the volumes for which the Volume Location Database (VLDB) lists a read/write site on the partition specified with the <b>-server</b> and <b>-partition</b> arguments. It is useful if a disk or machine failure corrupts or destroys the data on an entire partition. (To restore any read-only or backup volumes that resided on the partition, use the <b>vos release</b> and <b>vos backup</b> commands, respectively, after restoring the read/write version.)</p>
<p>If restoring only selected volumes to a single site, it is usually more efficient to use the <b>backup volrestore</b> command. To restore multiple volumes to many different sites, use the <b>backup volsetrestore</b> command.</p>
<p>(If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file on the Tape Coordinator machine associated with the specified port offset, then the Backup System restores data from the backup data file listed for that port offset in the Tape Coordinator's <i>/var/lib/openafs/backup/tapeconfig</i> file, instead of from tape. For the sake of clarity, the following text refers to tapes only, but the Backup System handles backup data files in much the same way.)</p>
<p>The Backup System determines whether the read/write or backup version of each volume was dumped more recently, and restores the dumps of that version, starting with the most recent full dump. It resets the creation timestamp of each restored volume to the date and time at which it begins restoring the volume (the creation timestamp appears in the &quot;Creation&quot; field of the output from the <b>vos examine</b> and <b>vos listvol</b> commands).</p>
<p>If all of the full and incremental dumps of all relevant volumes were not written on compatible tape devices, use the <b>-portoffset</b> argument to list multiple port offset numbers in the order in which the tapes are needed (first list the port offset for the full dump, second the port offset for the level 1 incremental dump, and so on). This implies that the full dumps of all relevant volumes must have been written to a type of tape that the first Tape Coordinator can read, the level 1 incremental dumps to a type of tape the second Tape Coordinator can read, and so on. If dumps are on multiple incompatible tape types, use the <b>backup</b> <b>volrestore</b> command to restore individual volumes, or the <b>backup</b> <b>volsetrestore</b> command after defining groups of volumes that were dumped to compatible tape types. For further discussion, see the <i>OpenAFS</i> <i>Administration Guide</i>.</p>
<p>By default, the Backup System restores the contents of the specified partition to that same partition. To restore the contents to an alternate site, combine the following options as indicated. The Backup System removes each volume from the original site, if it still exists, and records the change of site in the VLDB.</p>
<ul> <li>To restore to a different partition on the same file server machine, provide the <b>-newpartition</b> argument.</li> <li>To restore to the partition with the same name on a different file server machine, provide the <b>-newserver</b> argument.</li> <li>To restore to a completely different site, combine the <b>-newserver</b> and <b>-newpartition</b> arguments.</li>
</ul>
<p>By default, the Backup System overwrites the contents of existing volumes with the restored data. To create a new volume to house the restored data instead, use the <b>-extension</b> argument. The Backup System creates the new volume at the site designated by the <b>-newserver</b> and <b>-newpartition</b> arguments if they are used or the <b>-server</b> and <b>-partition</b> arguments otherwise. It derives the volume name by adding the extension to the read/write base name listed in the VLDB, and creates a new VLDB entry. The command does not affect the existing volume in any way. However, if a volume with the specified extension also already exists, the command overwrites it.</p>
<p>To print out a list of the tapes containing the needed dumps, without actually performing the restore operation, include the <b>-dryrun</b> flag along with the other options to be used on the actual command.</p>
<p>The Tape Coordinator's default response to this command is to access the first tape it needs by invoking the &quot;MOUNT&quot; instruction in the local <i>CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, or is the wrong tape, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator. It also invokes the &quot;MOUNT&quot; instruction or prompts for any additional tapes needed to complete the restore operation; the backup operator must arrange to provide them.</p> <h2>CAUTIONS</h2>
<p>If issuing this command to recover data after a disk crash or other damage, be sure not to issue the <b>vos syncserv</b> command first. Doing so destroys the VLDB record of the volumes that resided on the partition.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine to restore</i>&gt;</dt> 
<dd>Names the file server machine that the VLDB lists as the site of the volumes that need to be restored.</dd> 
<dt><b>-partition</b> &lt;<i>partition to restore</i>&gt;</dt> 
<dd>Names the partition that the VLDB lists as the site of the volumes that need to be restored.</dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;+</dt> 
<dd>Specifies one or more port offset numbers (up to a maximum of 128), each corresponding to a Tape Coordinator to use in the operation. If there is more than one value, the Backup System uses the first one when restoring the full dump of each volume, the second one when restoring the level 1 incremental dump of each volume, and so on. It uses the final value in the list when restoring dumps at the corresponding depth in the dump hierarchy and at all lower levels. <p>Provide this argument unless the default value of 0 (zero) is appropriate for all dumps. If 0 is just one of the values in the list, provide it explicitly in the appropriate order.</p> </dd> 
<dt><b>-newserver</b> &lt;<i>destination machine</i>&gt;</dt> 
<dd>Names an alternate file server machine to which to restore the volumes. If this argument is omitted, the volumes are restored to the file server machine named by the <b>-server</b> argument.</dd> 
<dt><b>-newpartition</b> &lt;<i>destination partition</i>&gt;</dt> 
<dd>Names an alternate partition to which to restore the data. If this argument is omitted, the volumes are restored to the partition named by the <b>-partition</b> argument.</dd> 
<dt><b>-extension</b> &lt;<i>new volume name extension</i>&gt;</dt> 
<dd>Creates a new volume for each volume being restored, to house the restored data. The Backup System derives the new volume's name by appending the specified string to the read/write base name listed in the VLDB, and creates a new VLDB volume entry. The Backup System preserves the contents of the volumes on the partition, if any still exist. Any string other than &quot;.readonly&quot; or &quot;.backup&quot; is acceptable, but the combination of the base name and extension cannot exceed 22 characters in length. To use a period to separate the extension from the name, specify it as the first character of the string (as in &quot;.rst&quot;, for example).</dd> 
<dt><b>-dryrun</b> | <b>-n</b></dt> 
<dd>Displays a list of the tapes necessary to perform the requested restore, without actually performing the operation.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If a tape error occurs during the restore operation, the Tape Coordinator displays the following messages:</p>

<pre>   Restore operation on volume I&lt;name&gt; failed due to tape error
   Do you want to continue (y/n)?
</pre>
<p>where <i>name</i> is the name of the volume that was being restored when the tape error occurred. Enter the value <b>y</b> to continue the operation without restoring the indicated volume or the value &quot;n&quot; to terminate the operation. In the latter case, the operator can then attempt to determine the cause of the tape error.</p>
<p>If the issuer includes the <b>-dryrun</b> flag with the command, the following string appears at the head of the list of the tapes necessary to perform the restore operation:</p>

<pre>   Tapes needed:
</pre> <h2>EXAMPLES</h2>
<p>The following command restores the volumes for which the VLDB lists a read/write site on the <i>/vicepd</i> partition of the machine &quot;fs5.example.com&quot;. The Tape Coordinator associated with port offset 3 performs the operation.</p>

<pre>   % backup diskrestore -server fs5.example.com   \
                        -partition /vicepd -portoffset 3
</pre>
<p>The following command restores the volumes for which the VLDB lists a read/write site on the <i>/vicepb</i> partition of the machine &quot;fs1.example.com&quot; to a new site: the <i>/vicepa</i> partition on the machine &quot;fs3.example.com&quot;. The Tape Coordinator associated with port offset 0 performs the operation. (The command appears here on two lines only for legibility.)</p>

<pre>   % backup diskrestore  -server fs1.example.com -partition /vicepb   \
                         -newserver fs3.example.com -newpartition /vicepa
</pre>
<p>The following command lists the tapes required to restore the volumes for which the VLDB lists a read/write site on the <i>/vicepm</i> partition of the machine &quot;fs4.example.com&quot;:</p>

<pre>   % backup diskrestore -server fs4.example.com -partition /vicepm -dryrun
   Tapes needed:
   user.sunday1.1
   user.sunday1.2
   user.monday1.1
   user.tuesday1.1
   user.wednesday1.1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server or Volume Location (VL) Server is running, and on every file server machine that houses an affected volume. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_dump</b>(8), <b>backup_volrestore</b>(8), <b>backup_volsetrestore</b>(8), <b>butc</b>(8), <b>vos_backup</b>(1), <b>vos_examine</b>(1), <b>vos_listvol</b>(1), <b>vos_release</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
