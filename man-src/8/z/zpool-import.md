---
title: "zpool-import(8)"
name: "zpool-import"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-import/"
description: "zpool-import – import ZFS storage pools or list available pools"
---

<p><code>zpool-import</code> – import ZFS storage pools or list available pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>import</code> [<code>-D</code>] [<code>-d</code> <var>dir</var>|<var>device</var>]…</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>import</code> <code>-a</code> [<code>-DflmN</code>] [<code>-F</code> [<code>-nTX</code>]] [<code>--rewind-to-checkpoint</code>] [<code>-c</code> <var>cachefile</var>|<code>-d</code> <var>dir</var>|<var>device</var>] [<code>-o</code> <var>mntopts</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>]</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>import</code> [<code>-Dflmt</code>] [<code>-F</code> [<code>-nTX</code>]] [<code>--rewind-to-checkpoint</code>] [<code>-c</code> <var>cachefile</var>|<code>-d</code> <var>dir</var>|<var>device</var>] [<code>-o</code> <var>mntopts</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>] [<code>-s</code>] <var>pool</var>|<var>id</var> [<var>newpool</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zpool</code> <code>import</code> [<code>-D</code>] [<code>-d</code> <var>dir</var>|<var>device</var>]…</dt> 
<dd>Lists pools available to import. If the <code>-d</code> or <code>-c</code> options are not specified, this command searches for devices using libblkid on Linux and geom on FreeBSD. The <code>-d</code> option can be specified multiple times, and all directories are searched. If the device appears to be part of an exported pool, this command displays a summary of the pool with the name of the pool, a numeric identifier, as well as the vdev layout and current health of the device for each device or file. Destroyed pools, pools that were previously destroyed with the <code>zpool</code> <code>destroy</code> command, are not listed unless the <code>-D</code> option is specified. <p>The numeric identifier is unique, and can be used instead of the pool name when multiple exported pools of the same name are available.</p> <dl> 
<dt><code>-c</code> <var>cachefile</var></dt> 
<dd>Reads configuration from the given <var>cachefile</var> that was created with the <b>cachefile</b> pool property. This <var>cachefile</var> is used instead of searching for devices.</dd> 
<dt><code>-d</code> <var>dir</var>|<var>device</var></dt> 
<dd>Uses <var>device</var> or searches for devices or files in <var>dir</var>. The <code>-d</code> option can be specified multiple times.</dd> 
<dt><code>-D</code></dt> 
<dd>Lists destroyed pools only.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>import</code> <code>-a</code> [<code>-DflmN</code>] [<code>-F</code> [<code>-nTX</code>]] [<code>-c</code> <var>cachefile</var>|<code>-d</code> <var>dir</var>|<var>device</var>] [<code>-o</code> <var>mntopts</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>] [<code>-s</code>]</dt> 
<dd>Imports all pools found in the search directories. Identical to the previous command, except that all pools with a sufficient number of devices available are imported. Destroyed pools, pools that were previously destroyed with the <code>zpool</code> <code>destroy</code> command, will not be imported unless the <code>-D</code> option is specified. <dl> 
<dt><code>-a</code></dt> 
<dd>Searches for and imports all pools found.</dd> 
<dt><code>-c</code> <var>cachefile</var></dt> 
<dd>Reads configuration from the given <var>cachefile</var> that was created with the <b>cachefile</b> pool property. This <var>cachefile</var> is used instead of searching for devices.</dd> 
<dt><code>-d</code> <var>dir</var>|<var>device</var></dt> 
<dd>Uses <var>device</var> or searches for devices or files in <var>dir</var>. The <code>-d</code> option can be specified multiple times. This option is incompatible with the <code>-c</code> option.</dd> 
<dt><code>-D</code></dt> 
<dd>Imports destroyed pools only. The <code>-f</code> option is also required.</dd> 
<dt><code>-f</code></dt> 
<dd>Forces import, even if the pool appears to be potentially active.</dd> 
<dt><code>-F</code></dt> 
<dd>Recovery mode for a non-importable pool. Attempt to return the pool to an importable state by discarding the last few transactions. Not all damaged pools can be recovered by using this option. If successful, the data from the discarded transactions is irretrievably lost. This option is ignored if the pool is importable or already imported.</dd> 
<dt><code>-l</code></dt> 
<dd>Indicates that this command will request encryption keys for all encrypted datasets it attempts to mount as it is bringing the pool online. Note that if any datasets have a <b>keylocation</b> of <b>prompt</b> this command will block waiting for the keys to be entered. Without this flag encrypted datasets will be left unavailable until the keys are loaded.</dd> 
<dt><code>-m</code></dt> 
<dd>Allows a pool to import when there is a missing log device. Recent transactions can be lost because the log device will be discarded.</dd> 
<dt><code>-n</code></dt> 
<dd>Used with the <code>-F</code> recovery option. Determines whether a non-importable pool can be made importable again, but does not actually perform the pool recovery. For more details about pool recovery mode, see the <code>-F</code> option, above.</dd> 
<dt><code>-N</code></dt> 
<dd>Import the pool without mounting any file systems.</dd> 
<dt><code>-o</code> <var>mntopts</var></dt> 
<dd>Comma-separated list of mount options to use when mounting datasets within the pool. See zfs(8) for a description of dataset properties and mount options.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property on the imported pool. See the zpoolprops(7) manual page for more information on the available pool properties.</dd> 
<dt><code>-R</code> <var>root</var></dt> 
<dd>Sets the <b>cachefile</b> property to <b>none</b> and the <b>altroot</b> property to <var>root</var>.</dd> 
<dt><code>--rewind-to-checkpoint</code></dt> 
<dd>Rewinds pool to the checkpointed state. Once the pool is imported with this flag there is no way to undo the rewind. All changes and data that were written after the checkpoint are lost! The only exception is when the <b>readonly</b> mounting option is enabled. In this case, the checkpointed state of the pool is opened and an administrator can see how the pool would look like if they were to fully rewind.</dd> 
<dt><code>-s</code></dt> 
<dd>Scan using the default search path, the libblkid cache will not be consulted. A custom search path may be specified by setting the <b>ZPOOL_IMPORT_PATH</b> environment variable.</dd> 
<dt><code>-X</code></dt> 
<dd>Used with the <code>-F</code> recovery option. Determines whether extreme measures to find a valid txg should take place. This allows the pool to be rolled back to a txg which is no longer guaranteed to be consistent. Pools imported at an inconsistent txg may contain uncorrectable checksum errors. For more details about pool recovery mode, see the <code>-F</code> option, above. WARNING: This option can be extremely hazardous to the health of your pool and should only be used as a last resort.</dd> 
<dt><code>-T</code></dt> 
<dd>Specify the txg to use for rollback. Implies <code>-FX</code>. For more details about pool recovery mode, see the <code>-X</code> option, above. WARNING: This option can be extremely hazardous to the health of your pool and should only be used as a last resort.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>import</code> [<code>-Dflmt</code>] [<code>-F</code> [<code>-nTX</code>]] [<code>-c</code> <var>cachefile</var>|<code>-d</code> <var>dir</var>|<var>device</var>] [<code>-o</code> <var>mntopts</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>] [<code>-s</code>] <var>pool</var>|<var>id</var> [<var>newpool</var>]</dt> 
<dd>Imports a specific pool. A pool can be identified by its name or the numeric identifier. If <var>newpool</var> is specified, the pool is imported using the name <var>newpool</var>. Otherwise, it is imported with the same name as its exported name. <p>If a device is removed from a system without running <code>zpool</code> <code>export</code> first, the device appears as potentially active. It cannot be determined if this was a failed export, or whether the device is really in use from another host. To import a pool in this state, the <code>-f</code> option is required.</p> <dl> 
<dt><code>-c</code> <var>cachefile</var></dt> 
<dd>Reads configuration from the given <var>cachefile</var> that was created with the <b>cachefile</b> pool property. This <var>cachefile</var> is used instead of searching for devices.</dd> 
<dt><code>-d</code> <var>dir</var>|<var>device</var></dt> 
<dd>Uses <var>device</var> or searches for devices or files in <var>dir</var>. The <code>-d</code> option can be specified multiple times. This option is incompatible with the <code>-c</code> option.</dd> 
<dt><code>-D</code></dt> 
<dd>Imports destroyed pool. The <code>-f</code> option is also required.</dd> 
<dt><code>-f</code></dt> 
<dd>Forces import, even if the pool appears to be potentially active.</dd> 
<dt><code>-F</code></dt> 
<dd>Recovery mode for a non-importable pool. Attempt to return the pool to an importable state by discarding the last few transactions. Not all damaged pools can be recovered by using this option. If successful, the data from the discarded transactions is irretrievably lost. This option is ignored if the pool is importable or already imported.</dd> 
<dt><code>-l</code></dt> 
<dd>Indicates that this command will request encryption keys for all encrypted datasets it attempts to mount as it is bringing the pool online. Note that if any datasets have a <b>keylocation</b> of <b>prompt</b> this command will block waiting for the keys to be entered. Without this flag encrypted datasets will be left unavailable until the keys are loaded.</dd> 
<dt><code>-m</code></dt> 
<dd>Allows a pool to import when there is a missing log device. Recent transactions can be lost because the log device will be discarded.</dd> 
<dt><code>-n</code></dt> 
<dd>Used with the <code>-F</code> recovery option. Determines whether a non-importable pool can be made importable again, but does not actually perform the pool recovery. For more details about pool recovery mode, see the <code>-F</code> option, above.</dd> 
<dt><code>-o</code> <var>mntopts</var></dt> 
<dd>Comma-separated list of mount options to use when mounting datasets within the pool. See zfs(8) for a description of dataset properties and mount options.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property on the imported pool. See the zpoolprops(7) manual page for more information on the available pool properties.</dd> 
<dt><code>-R</code> <var>root</var></dt> 
<dd>Sets the <b>cachefile</b> property to <b>none</b> and the <b>altroot</b> property to <var>root</var>.</dd> 
<dt><code>-s</code></dt> 
<dd>Scan using the default search path, the libblkid cache will not be consulted. A custom search path may be specified by setting the <b>ZPOOL_IMPORT_PATH</b> environment variable.</dd> 
<dt><code>-X</code></dt> 
<dd>Used with the <code>-F</code> recovery option. Determines whether extreme measures to find a valid txg should take place. This allows the pool to be rolled back to a txg which is no longer guaranteed to be consistent. Pools imported at an inconsistent txg may contain uncorrectable checksum errors. For more details about pool recovery mode, see the <code>-F</code> option, above. WARNING: This option can be extremely hazardous to the health of your pool and should only be used as a last resort.</dd> 
<dt><code>-T</code></dt> 
<dd>Specify the txg to use for rollback. Implies <code>-FX</code>. For more details about pool recovery mode, see the <code>-X</code> option, above. <i>WARNING</i>: This option can be extremely hazardous to the health of your pool and should only be used as a last resort.</dd> 
<dt><code>-t</code></dt> 
<dd>Used with <var>newpool</var>. Specifies that <var>newpool</var> is temporary. Temporary pool names last until export. Ensures that the original pool name will be used in all label updates and therefore is retained upon export. Will also set <code>-o</code> <b>cachefile</b>=<b>none</b> when not explicitly specified.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 9: Importing a ZFS Storage Pool</h3>
<p>The following command displays available pools, and then imports the pool <var>tank</var> for use on the system. The results from this command are similar to the following:</p> <pre># <code>zpool</code> <code>import</code>
  pool: tank
    id: 15451357997522795478
 state: ONLINE
action: The pool can be imported using its name or numeric identifier.
config:

        tank        ONLINE
          mirror    ONLINE
            sda     ONLINE
            sdb     ONLINE

# <code>zpool</code> <code>import</code> <var>tank</var></pre> <h2>SEE ALSO</h2>
<p>zpool-export(8), zpool-list(8), zpool-status(8)</p>
