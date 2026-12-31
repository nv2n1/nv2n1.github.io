---
title: "xfsinvutil(8)"
name: "xfsinvutil"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfsinvutil/"
description: "xfsinvutil – xfsdump inventory database checking and pruning utility"
---

<p>xfsinvutil – xfsdump inventory database checking and pruning utility</p> <h2>SYNOPSIS</h2>
<pre><code>xfsinvutil [-F|-i] [-m media_label] -M mount_point mm/dd/yyyy
xfsinvutil [-F|-i] [-m media_label] -u UUID mm/dd/yyyy
xfsinvutil [-F] -s SESSION_ID
xfsinvutil -i
xfsinvutil -C</code></pre><h2>DESCRIPTION</h2>
<p><i>xfsdump</i> maintains an online dump inventory in <i>/var/lib/xfsdump/inventory</i>. The <b>-I</b> option of xfsdump displays the inventory contents hierarchically. The levels of the hierarchy are: filesystem, dump session, stream, and media file.</p>
<p><i>xfsinvutil</i> is a utility to check this inventory database for consistency, to remove entries of dump sessions which may no longer be of relevance, and to browse the contents of the inventory.</p>
<p>The following command line options are available:</p>
<dl> 
<dt><b>-F</b></dt> 
<dd>Don't prompt the operator. When <i>xfsinvutil</i> encounters a matching dump session, <i>xfsinvutil</i> will normally ask the operator for permission to delete the entry. With this option the deletion is performed, no questions asked.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode. Causes <i>xfsinvutil</i> to run in a mode that will allow the operator to browse and modify the contents of the inventory. Please refer to the <b>Interactive Mode</b> section below for more information.</dd> 
<dt><b>-M</b> <i>mount_point mm/dd/yyyy</i></dt> 
<dd>Prunes dump sessions identified by the given mount point which were created prior to the specified date. Optionally <b>-m</b> may be be specified to further limit the matching dump sessions by media label. <i>xfsinvutil</i> will prompt the operator prior to pruning a dump session unless the <b>-F</b> or <b>-i</b> options are given.</dd> 
<dt><b>-u</b> <i>UUID mm/dd/yyyy</i></dt> 
<dd>Like <b>-M</b>, except the matching filesystem is specified using its universally unique identifier (UUID) instead of its mount point.</dd> 
<dt><b>-m</b> <i>media_label</i></dt> 
<dd>If specified, only sessions with at least one media file whose label matches this value will be eligible for pruning. This restriction is in addition to those imposed by the date and the <b>-M</b> or <b>-u</b> options. This option allows the pruning of all inventory references to media which may have been overwritten or lost. Note that this option does not apply to sessions with no media files.</dd> 
<dt><b>-s</b> <i>SESSION_ID</i></dt> 
<dd>Prunes the dump session identified by the given session id. <i>xfsinvutil</i> will prompt the operator prior to pruning a dump session unless the <b>-F</b> option is given.</dd> 
<dt><b>-C</b></dt> 
<dd>With this option, <i>xfsinvutil</i> performs consistency checks for all entries in the inventory database. It fixes any problems found. If no consistent entries are found , the corresponding inventory database file is removed.</dd>
</dl> <h3>Interactive Mode</h3>
<p>When run with <b>-i</b>, <i>xfsinvutil</i> will present the operator with a hierarchical representation of the <i>xfsdump</i> inventory. In this mode, the operator can use the arrow keys (or the <b>h</b> <b>j</b> <b>k</b> <b>l</b> keys) to navigate the inventory and also use the following keys and functionality:</p>
<dl> 
<dt><b>+</b></dt> 
<dd>Expand a branch of the tree.</dd> 
<dt><b>-</b></dt> 
<dd>Collapse a branch of the tree.</dd> 
<dt><b>*</b></dt> 
<dd>Fully expand a branch of the tree.</dd> 
<dt><b>%</b></dt> 
<dd>Fully collapse a branch of the tree.</dd> 
<dt><b>h</b></dt> 
<dd>Move selection to the parent entry.</dd> 
<dt><b>l</b></dt> 
<dd>Move selection to the child entry.</dd> 
<dt><b>j</b></dt> 
<dd>Move selection to next entry.</dd> 
<dt><b>k</b></dt> 
<dd>Move selection to previous entry.</dd> 
<dt><b>d</b></dt> 
<dd>Mark the current record, and all sub-records, to be deleted.</dd> 
<dt><b>u</b></dt> 
<dd>Clear the current record and all parent records from being deleted.</dd> 
<dt><b>i</b></dt> 
<dd>Import another <i>xfsdump</i> inventory.</dd> 
<dt><b>?</b></dt> 
<dd>Show help window.</dd> 
<dt><b>x</b></dt> 
<dd>Commit any changes made to the inventory, and exit the program.</dd> 
<dt><b>q</b></dt> 
<dd>Exit the program without committing any changes to the inventory.</dd>
</dl>
<p>Inventories from other hosts can be imported to create a larger common inventory. It is recommended that the contents of <i>/var/lib/xfsdump/inventory</i> on the remote host be copied to a temporary local directory prior to running <i>xfsinvutil</i>. When <i>xfsinvutil</i> is run in interactive mode, and the operator hits <b>i</b>, they will be prompted for the path to the inventory to be imported. <i>xfsinvutil</i> will then add the contents of the imported inventory to the main window, and all entries will be marked as imported. The operator can then delete any of these entries that are not to be imported. When the operator commits the changes, <i>xfsinvutil</i> will import any entries which were not marked as deleted. Deleted entries are not actually deleted from the original imported inventory.</p> <h2>NOTES</h2> <h3>Inventory</h3>
<p>Each dump session updates an inventory database in <i>/var/lib/xfsdump/inventory</i>. <i>xfsdump</i> uses the inventory to determine the base of incremental and resumed dumps.</p>
<p>This database can be displayed by invoking <i>xfsdump</i> with the <b>-I</b> option. The display uses tabbed indentation to present the inventory hierarchically. The first level is filesystem. The second level is session. The third level is media stream (currently only one stream is supported). The fourth level lists the media files sequentially composing the stream.</p> <h2>FILES</h2>
<dl> 
<dt>/var/lib/xfsdump/inventory</dt> 
<dd>dump inventory database</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-xfsdump/">xfsdump</a>(8), <a href="/docs/linux/man/8-xfsrestore/">xfsrestore</a>(8).</p>
