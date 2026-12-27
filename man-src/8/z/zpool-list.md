---
title: "zpool-list(8)"
name: "zpool-list"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-list/"
description: "zpool-list – list information about ZFS storage pools"
---

<p><code>zpool-list</code> – list information about ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>list</code> [<code>-HgLpPv</code>] [<code>-j</code> [<var>--json-int, --json-pool-key-guid</var>]] [<code>-o</code> <var>property</var>[,<var>property</var>]…] [<code>-T</code> <b>u</b>|<b>d</b>] [<var>pool</var>]… [<var>interval</var> [<var>count</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Lists the given pools along with a health status and space usage. If no <var>pool</var>s are specified, all pools in the system are listed. When given an <var>interval</var>, the information is printed every <var>interval</var> seconds until killed. If <var>count</var> is specified, the command exits after <var>count</var> reports are printed.</p>
<dl> 
<dt><code>-j</code>, <code>--json</code> [<var>--json-int, --json-pool-key-guid</var>]</dt> 
<dd>Display the list of pools in JSON format. Specify <b>--json-int</b> to display the numbers in integer format instead of strings. Specify <b>--json-pool-key-guid</b> to set pool GUID as key for pool objects instead of pool names.</dd> 
<dt><code>-g</code></dt> 
<dd>Display vdev GUIDs instead of the normal device names. These GUIDs can be used in place of device names for the zpool detach/offline/remove/replace commands.</dd> 
<dt><code>-H</code></dt> 
<dd>Scripted mode. Do not display headers, and separate fields by a single tab instead of arbitrary space.</dd> 
<dt><code>-o</code> <var>property</var></dt> 
<dd>Comma-separated list of properties to display. See the zpoolprops(7) manual page for a list of valid properties. The default list is <b>name</b>, <b>size</b>, <b>allocated</b>, <b>free</b>, <b>checkpoint, expandsize</b>, <b>fragmentation</b>, <b>capacity</b>, <b>dedupratio</b>, <b>health</b>, <b>altroot</b>.</dd> 
<dt><code>-L</code></dt> 
<dd>Display real paths for vdevs resolving all symbolic links. This can be used to look up the current block device name regardless of the /dev/disk path used to open it.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> 
<dt><code>-P</code></dt> 
<dd>Display full paths for vdevs instead of only the last component of the path. This can be used in conjunction with the <code>-L</code> flag.</dd> 
<dt><code>-T</code> <b>u</b>|<b>d</b></dt> 
<dd>Display a time stamp. Specify <b>u</b> for a printed representation of the internal representation of time. See <a href="/docs/linux/man/1-time/">time</a>(1). Specify <b>d</b> for standard date format. See <a href="/docs/linux/man/1-date/">date</a>(1).</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose statistics. Reports usage statistics for individual vdevs within the pool, in addition to the pool-wide statistics.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Listing Available ZFS Storage Pools</h3>
<p>The following command lists all available pools on the system. In this case, the pool <var>zion</var> is faulted due to a missing device. The results from this command are similar to the following:</p> <pre># <code>zpool</code> <code>list</code>
NAME    SIZE  ALLOC   FREE  EXPANDSZ   FRAG    CAP  DEDUP  HEALTH  ALTROOT
rpool  19.9G  8.43G  11.4G         -    33%    42%  1.00x  ONLINE  -
tank   61.5G  20.0G  41.5G         -    48%    32%  1.00x  ONLINE  -
zion       -      -      -         -      -      -      -  FAULTED -</pre> <h3>Example 2: Displaying expanded space on a device</h3>
<p>The following command displays the detailed information for the pool <var>data</var>. This pool is comprised of a single raidz vdev where one of its devices increased its capacity by 10 GiB. In this example, the pool will not be able to utilize this extra capacity until all the devices under the raidz vdev have been expanded.</p> <pre># <code>zpool</code> <code>list</code> <code>-v</code> <var>data</var>
NAME         SIZE  ALLOC   FREE  EXPANDSZ   FRAG    CAP  DEDUP  HEALTH  ALTROOT
data        23.9G  14.6G  9.30G         -    48%    61%  1.00x  ONLINE  -
  raidz1    23.9G  14.6G  9.30G         -    48%
    sda         -      -      -         -      -
    sdb         -      -      -       10G      -
    sdc         -      -      -         -      -</pre> <h3>Example 3: Displaying expanded space on a device</h3>
<p>The following command lists all available pools on the system in JSON format.</p> <pre># <code>zpool</code> <code>list</code> <code>-j</code> | <code>jq</code>
{
  &quot;output_version&quot;: {
    &quot;command&quot;: &quot;zpool list&quot;,
    &quot;vers_major&quot;: 0,
    &quot;vers_minor&quot;: 1
  },
  &quot;pools&quot;: {
    &quot;tank&quot;: {
      &quot;name&quot;: &quot;tank&quot;,
      &quot;type&quot;: &quot;POOL&quot;,
      &quot;state&quot;: &quot;ONLINE&quot;,
      &quot;guid&quot;: &quot;15220353080205405147&quot;,
      &quot;txg&quot;: &quot;2671&quot;,
      &quot;spa_version&quot;: &quot;5000&quot;,
      &quot;zpl_version&quot;: &quot;5&quot;,
      &quot;properties&quot;: {
        &quot;size&quot;: {
          &quot;value&quot;: &quot;111G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;allocated&quot;: {
          &quot;value&quot;: &quot;30.8G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;free&quot;: {
          &quot;value&quot;: &quot;80.2G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;checkpoint&quot;: {
          &quot;value&quot;: &quot;-&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;expandsize&quot;: {
          &quot;value&quot;: &quot;-&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;fragmentation&quot;: {
          &quot;value&quot;: &quot;0%&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;capacity&quot;: {
          &quot;value&quot;: &quot;27%&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;dedupratio&quot;: {
          &quot;value&quot;: &quot;1.00x&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;health&quot;: {
          &quot;value&quot;: &quot;ONLINE&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;altroot&quot;: {
          &quot;value&quot;: &quot;-&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;DEFAULT&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    }
  }
}

</pre> <h2>SEE ALSO</h2>
<p>zpool-import(8), zpool-status(8)</p>
