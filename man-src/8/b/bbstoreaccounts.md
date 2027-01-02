---
title: "bbstoreaccounts(8)"
name: "bbstoreaccounts"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbstoreaccounts/"
description: "bbstoreaccounts – Box Backup store accounts manager"
---

<p>bbstoreaccounts – Box Backup store accounts manager</p> <h2>SYNOPSIS</h2>
<pre><code>bbstoreaccounts [-c config-file] command account-id [command-specific arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>bbstoreaccounts</b> is the tool for managing accounts on the store server. It can be used to view information related to accounts, as well as create, change and delete accounts on the store server.</p>
<p><b>bbstoreaccounts</b> always takes at least 2 parameters: the command name and the account ID. Some commands require additional parameters, and some commands have optional parameters.</p> <h3>Options</h3>
<p><b>-c config-file</b></p>
<p>The configfile to use for connecting to the store. Default is <i>/etc/box/bbstored.conf</i>.</p> <h3>Commands</h3>
<p>The commands tells bbstoreaccounts what action to perform.</p>
<p><b>check</b> <i>account-id</i> [fix]</p>
<p>The <b>check</b> command verifies the integrity of the store account given, and optionally fixes any corruptions. <b>Note</b>: It is recommended to run the 'simple' check command (without <b>fix</b>) before using the <b>fix</b> option. This gives an overview of the extent of any problems, before attempting to fix them.</p>
<p><b>create</b> <i>account-id</i> <i>disc-set</i> <i>soft-limit</i> <i>hard-limit</i></p>
<p>Creates a new store account with the parameters given. The parameters are as follows:</p><p><b>account-id</b></p>
<p>The ID of the new account to be created. A 32-bit hexadecimal number. Cannot already exist on the server.</p>
<p><b>disc-set</b></p>
<p>The disc set from <b>raidfile.conf</b>(5) where the backups for this client will be stored. A number. Each RAID-file set has a number in raidfile.conf. This number is what's used.</p>
<p><b>soft-limit</b></p>
<p>The soft limit is the amount of storage that the server will guarantee to be available for storage.</p>
<p><b>hard-limit</b></p>
<p>The amount of storage that the the server will allow, before rejecting uploads, and starting to eliminate old and deleted files to get back down to soft-limit.</p> <p><b>delete</b> <i>account-id</i> [yes]</p>
<p>Deletes the account from the store server completely. Removes all backups and deletes all references to the account in the config files.</p><p><b>delete</b> will ask for confirmation from the user, when called. Using the <b>yes</b> flag, eliminates that need. This is useful when deleting accounts from within a script or some other automated means. 0</p> <p><b>info</b> <i>account-id</i></p>
<p>Display information about the given account. Example:</p> <pre>[root]# bbstoreaccounts info 1
                  Account ID: 00000001
              Last object ID: 58757
                 Blocks used: 9864063 (38531.50Mb)
    Blocks used by old files: 62058 (242.41Mb)
Blocks used by deleted files: 34025 (132.91Mb)
  Blocks used by directories: 6679 (26.09Mb)
            Block soft limit: 11796480 (46080.00Mb)
            Block hard limit: 13107200 (51200.00Mb)
         Client store marker: 1139559852000000</pre> <p>Explanation:</p>
<p>Account ID</p>
<p>The account ID being displayed.</p>
<p>Last Object ID</p>
<p>A counter that keeps track of the objects that have been backed up. This number refers to the last file that was written to the store. The ID is displayed as a decimal number, and the object ID can be converted to a path name to a file as follows: convert the number to hex (e.g.: 58757 =&gt; 0xE585); The last backed up file will be (relative from the client's store root): <i>e5/o85.rfw</i>. Longer numbers infer more directories in the structure, so as an example 3952697264 as the last object ID gives 0xEB995FB0, which translates to a backup pathname of <i>eb/99/5f/ob0.rfw</i>.</p>
<p>Blocks used</p>
<p>The number of blocks used by the store. The size in Mb depends on the number of blocks, as well as the block size for the disc set given in <b>raidfile.conf</b>(5). In this case the block size is 4096.</p>
<p>Blocks used by old files</p>
<p>The number of blocks occupied by files that have newer versions in the store. This data is at risk for being removed during housekeeping.</p>
<p>Blocks used by deleted files</p>
<p>The number of blocks used by files that have been deleted on the client. This data is at risk for being removed during housekeeping.</p>
<p>Blocks used by directories</p>
<p>The number of blocks used by directories in the store.</p>
<p>Block soft limit</p>
<p>The soft limit in blocks. The soft limit is the maximum guaranteed storage space available to the account. When housekeeping starts, and the old and deleted files are removed, they are removed in chronological order (oldest first), until the data used is less than the soft limit.</p>
<p>Block hard limit</p>
<p>The hard limit in blocks. The hard limit is the most amount of storage the server will allow in an account. Any data above this amount will be rejected. Housekeeping will reduce the storage use, so more data can be uploaded.</p>
<p>Client store marker</p>
<p><b>bbstored</b>(8) uses this number to determine if it needs to rescan the entire store. If this number is different from the last time it checked, a rescan will take place.</p> <p><b>setlimit</b> <i>account-id</i> <i>soft-limit</i> <i>hard-limit</i></p>
<p>Changes the storage space allocation for the given account. No server restart is needed.</p><p>Parameters:</p>
<p><b>account-id</b></p>
<p>The ID of the account to be modified.</p>
<p><b>soft-limit</b></p>
<p>The soft limit is the amount of storage that the server will guarantee to be available for storage.</p>
<p><b>hard-limit</b></p>
<p>The amount of storage that the the server will allow before rejecting uploads and starting to eliminate old and deleted files to get back down to <b>soft-limit</b>.</p> <h2>EXAMPLES</h2>
<p>Create an account with ID 3af on disc set 0, with a 20GB soft-limit and a 22GB hard-limit:</p>
 <pre>bbstoreaccounts create 3af 0 20G 22G</pre> <p>Alter existing account ID 20 to have a 50GB soft-limit and a 55GB hard-limit:</p>
 <pre>bbstoreaccounts setlimit 20 50G 55G</pre> <h2>FILES</h2>
<p><i>/etc/box/bbstored/accounts.txt</i></p> <h2>SEE ALSO</h2>
<p><b>bbstored</b>(8), <b>bbstored-config</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
