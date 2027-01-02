---
title: "mrb(8)"
name: "mrb"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mrb/"
description: "mrb – manage incremental snapshots with rsync/make."
---

<p>mrb – manage incremental snapshots with rsync/make.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mrb command</code></pre><h2>DESCRIPTION</h2>
<p><b>mrb</b> is a simple aid to creating efficient incremental snapshots of a set, or sets, of directories whenever that may be required. It may be used as part of a regular automated backup regime, or for manually checkpointing changes at convenient points in time.</p>
 <h2>COMMANDS</h2>
<p>The following commands are recognised (where '<i>MODULE</i>' is the name of one of your snapshot definitions):</p>
<dl> 
<dt><b>new-</b><i>MODULE</i></dt> 
<dd>Create a skeleton definition for a new snapshot '<i>MODULE</i>'.</dd> 
<dt><b>dest-</b><i>MODULE</i></dt> 
<dd>Create the destination dir for '<i>MODULE</i>'. This directory must exist to create a snapshot.</dd> 
<dt><b>snap-</b><i>MODULE</i></dt> 
<dd>Create a snapshot of '<i>MODULE</i>'.</dd> 
<dt><b>sync</b></dt> 
<dd>Create snapshots of all defined modules. If run as root this may be configured to include the modules of other users too (see MRB_SYNC_USERS in ~/.mrb/defaults).</dd> 
<dt><b>help</b></dt> 
<dd>Show mrb's own help text.  </dd>
</dl> <h2>CONFIGURATION FILES</h2> <h3>Per-user configuration</h3>
<p>The following files may be used to specify global and local configuration options.</p>
<dl> 
<dt><i>/etc/default/mrb</i></dt> 
<dd>system default configuration.</dd> 
<dt><i>~/.mrb/defaults</i></dt> 
<dd>per-user configuration.  </dd>
</dl> <h3>Per-user options</h3>
<p>The following options control behaviour for all of a user's modules.</p>
<dl> 
<dt><b>MRB_SNAPSHOT_LOG</b></dt> 
<dd>An optional file path where transfer details will be recorded. If unset these details will not be logged.</dd> 
<dt><b>MRB_SYNC_USERS</b></dt> 
<dd>A space separated list of users whose modules should be included in a <b>sync</b>. This is mostly only useful for root, as mrb will assume the identity of each user before creating snapshots of their modules. If unset, only the invoking user's modules will be sync'ed.</dd> 
<dt><b>MRB_CONFDIR</b></dt> 
<dd>An space separated list of the directories to search for module definition (*.mrc) files. They will be searched in the order given, with new modules added by default to the last one listed. There should be few reasons to change the default value.  </dd>
</dl> <h3>Per-module configuration</h3>
<p>The default <b>MRB_CONFDIR</b> value will search for module definitions in:</p>
<dl> 
<dt><i>/etc/mrb/*.mrc</i></dt> 
 
<dt><i>~/.mrb/*.mrc</i></dt> 
<dd>Those created by <b>new-</b><i>MODULE</i> will be placed in this latter location by default.  </dd>
</dl> <h3>Per-module options</h3>
<p>In each case <i>module</i> below is the name of the particular module that the value set should apply to. These options should be defined in a file named <i>module</i>.<b>mrc</b>.</p>
<dl> 
<dt><b>module_SRC</b></dt> 
<dd>A space separated list of the files and (top level) directories to include in the snapshots for this module. These may be remote urls.</dd> 
<dt><b>module_DEST</b></dt> 
<dd>The (local) directory root where snapshots of <i>module</i> should be stored.</dd> 
<dt><b>module_INCLUDE</b></dt> 
<dd>An optional list of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) include patterns.</dd> 
<dt><b>module_EXCLUDE</b></dt> 
<dd>An optional list of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) exclude patterns.</dd> 
<dt><b>module_FILTER</b></dt> 
<dd>An optional list of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) filter patterns.</dd> 
<dt><b>module_FILTER_FILE</b></dt> 
<dd>An optional filename for <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) dir-merge filtering support.</dd> 
<dt><b>module_RSYNC_OPTIONS</b></dt> 
<dd>Optional additional <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) options to pass verbatim when it is invoked.</dd> 
<dt><b>module_PRECOMMAND</b></dt> 
<dd>An optional shell command to invoke just prior to creating a new snapshot. If the command does not return a successful exit status, then the snapshot creation will be aborted before it begins. It may be used to mount removable media or similar.</dd> 
<dt><b>module_POSTCOMMAND</b></dt> 
<dd>An optional shell command to execute after making the snapshot. It will not be called if the snaphot creation failed at an earlier stage, and its return status may halt a sync operation if it fails with more modules still to process. It may be used, for example, to unmount removable media again.</dd> 
<dt><b>module_USER</b></dt> 
<dd>An optional user name to check that mrb is running as before performing a snapshot. This can be used to ensure you have the correct permisson to access the files being mirrored before you get too far.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p>mrb was written by Ron &lt;ron@debian.org&gt;.</p>
