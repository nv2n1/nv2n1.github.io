---
title: "zpool-status(8)"
name: "zpool-status"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-status/"
description: "zpool-status – show detailed health status for ZFS storage pools"
---

<p><code>zpool-status</code> – show detailed health status for ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>status</code> [<code>-DdegiLPpstvx</code>] [<code>-c</code> <var>script1</var>[,<var>script2</var>,…]] [<code>-j|--json</code> [<code>--json-flat-vdevs</code>] [<code>--json-int</code>] [<code>--json-pool-key-guid</code>]] [<code>-T</code> <var>d|u</var>] [<code>--power</code>] [<var>pool</var>] [<var>interval</var> [<var>count</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Displays the detailed health status for the given pools. If no <var>pool</var> is specified, then the status of each pool in the system is displayed. For more information on pool and device health, see the Device Failure and Recovery section of zpoolconcepts(7).</p>
<p>If a scrub or resilver is in progress, this command reports the percentage done and the estimated time to completion. Both of these are only approximate, because the amount of data in the pool and the other workloads on the system can change.</p>
<dl> 
<dt><code>-c</code> <var>script1</var>[,<var>script2</var>,…]</dt> 
<dd>Run a script (or scripts) on each vdev and include the output as a new column in the <code>zpool</code> <code>status</code> output. See the <code>-c</code> option of <code>zpool</code> <code>iostat</code> for complete details.</dd> 
<dt><code>-D</code></dt> 
<dd>Display a histogram of deduplication statistics, showing the allocated (physically present on disk) and referenced (logically referenced in the pool) block counts and sizes by reference count. If repeated, (-DD), also shows statistics on how much of the DDT is resident in the ARC.</dd> 
<dt><code>-d</code></dt> 
<dd>Display the number of Direct I/O read/write checksum verify errors that have occurred on a top-level VDEV. See zfs_vdev_direct_write_verify in zfs(4) for details about the conditions that can cause Direct I/O write checksum verify failures to occur. Direct I/O reads checksum verify errors can also occur if the contents of the buffer are being manipulated after the I/O has been issued and is in flight. In the case of Direct I/O read checksum verify errors, the I/O will be reissued through the ARC.</dd> 
<dt><code>-e</code></dt> 
<dd>Only show unhealthy vdevs (not-ONLINE or with errors).</dd> 
<dt><code>-g</code></dt> 
<dd>Display vdev GUIDs instead of the normal device names These GUIDs can be used in place of device names for the zpool detach/offline/remove/replace commands.</dd> 
<dt><code>-i</code></dt> 
<dd>Display vdev initialization status.</dd> 
<dt><code>-j</code>, <code>--json</code> [<code>--json-flat-vdevs</code>] [<code>--json-int</code>] [<code>--json-pool-key-guid</code>]</dt> 
<dd>Display the status for ZFS pools in JSON format. Specify <b>--json-flat-vdevs</b> to display vdevs in flat hierarchy instead of nested vdev objects. Specify <b>--json-int</b> to display numbers in integer format instead of strings. Specify <b>--json-pool-key-guid</b> to set pool GUID as key for pool objects instead of pool names.</dd> 
<dt><code>-L</code></dt> 
<dd>Display real paths for vdevs resolving all symbolic links. This can be used to look up the current block device name regardless of the /dev/disk/ path used to open it.</dd> 
<dt><code>-P</code></dt> 
<dd>Display full paths for vdevs instead of only the last component of the path. This can be used in conjunction with the <code>-L</code> flag.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> 
<dt><code>--power</code></dt> 
<dd>Display vdev enclosure slot power status (on or off).</dd> 
<dt><code>-s</code></dt> 
<dd>Display the number of leaf vdev slow I/O operations. This is the number of I/O operations that didn't complete in <b>zio_slow_io_ms</b> milliseconds (<b>30000</b> by default). This does not necessarily mean the I/O operations failed to complete, just took an unreasonably long amount of time. This may indicate a problem with the underlying storage.</dd> 
<dt><code>-T</code> <b>d</b>|<b>u</b></dt> 
<dd>Display a time stamp. Specify <b>d</b> for standard date format. See <a href="/docs/linux/man/1-date/">date</a>(1). Specify <b>u</b> for a printed representation of the internal representation of time. See <a href="/docs/linux/man/1-time/">time</a>(1).</dd> 
<dt><code>-t</code></dt> 
<dd>Display vdev TRIM status.</dd> 
<dt><code>-v</code></dt> 
<dd>Displays verbose data error information, printing out a complete list of all data errors since the last complete pool scrub. If the head_errlog feature is enabled and files containing errors have been removed then the respective filenames will not be reported in subsequent runs of this command.</dd> 
<dt><code>-x</code></dt> 
<dd>Only display status for pools that are exhibiting errors or are otherwise unavailable. Warnings about pools not using the latest on-disk format will not be included.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Adding output columns</h3>
<p>Additional columns can be added to the <code>zpool</code> <code>status</code> and <code>zpool</code> <code>iostat</code> output with <code>-c</code>.</p> <pre># <code>zpool</code> <code>status</code> <code>-c</code> vendor,model,size
   NAME     STATE  READ WRITE CKSUM vendor  model        size
   tank     ONLINE 0    0     0
   mirror-0 ONLINE 0    0     0
   U1       ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U10      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U11      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U12      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U13      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U14      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T

# <code>zpool</code> <code>iostat</code> <code>-vc</code> size
              capacity     operations     bandwidth
pool        alloc   free   read  write   read  write  size
----------  -----  -----  -----  -----  -----  -----  ----
rpool       14.6G  54.9G      4     55   250K  2.69M
  sda1      14.6G  54.9G      4     55   250K  2.69M   70G
----------  -----  -----  -----  -----  -----  -----  ----</pre> <h3>Example 2: Display the status output in JSON format</h3>
<p><code>zpool</code> <code>status</code> can output in JSON format if <code>-j</code> is specified. <code>-c</code> can be used to run a script on each VDEV.</p> <pre># <code>zpool</code> <code>status</code> <code>-j</code> <code>-c</code> vendor,model,size | <code>jq</code>
{
  &quot;output_version&quot;: {
    &quot;command&quot;: &quot;zpool status&quot;,
    &quot;vers_major&quot;: 0,
    &quot;vers_minor&quot;: 1
  },
  &quot;pools&quot;: {
    &quot;tank&quot;: {
      &quot;name&quot;: &quot;tank&quot;,
      &quot;state&quot;: &quot;ONLINE&quot;,
      &quot;guid&quot;: &quot;3920273586464696295&quot;,
      &quot;txg&quot;: &quot;16597&quot;,
      &quot;spa_version&quot;: &quot;5000&quot;,
      &quot;zpl_version&quot;: &quot;5&quot;,
      &quot;status&quot;: &quot;OK&quot;,
      &quot;vdevs&quot;: {
        &quot;tank&quot;: {
          &quot;name&quot;: &quot;tank&quot;,
          &quot;alloc_space&quot;: &quot;62.6G&quot;,
          &quot;total_space&quot;: &quot;15.0T&quot;,
          &quot;def_space&quot;: &quot;11.3T&quot;,
          &quot;read_errors&quot;: &quot;0&quot;,
          &quot;write_errors&quot;: &quot;0&quot;,
          &quot;checksum_errors&quot;: &quot;0&quot;,
          &quot;vdevs&quot;: {
            &quot;raidz1-0&quot;: {
              &quot;name&quot;: &quot;raidz1-0&quot;,
              &quot;vdev_type&quot;: &quot;raidz&quot;,
              &quot;guid&quot;: &quot;763132626387621737&quot;,
              &quot;state&quot;: &quot;HEALTHY&quot;,
              &quot;alloc_space&quot;: &quot;62.5G&quot;,
              &quot;total_space&quot;: &quot;10.9T&quot;,
              &quot;def_space&quot;: &quot;7.26T&quot;,
              &quot;rep_dev_size&quot;: &quot;10.9T&quot;,
              &quot;read_errors&quot;: &quot;0&quot;,
              &quot;write_errors&quot;: &quot;0&quot;,
              &quot;checksum_errors&quot;: &quot;0&quot;,
              &quot;vdevs&quot;: {
                &quot;ca1eb824-c371-491d-ac13-37637e35c683&quot;: {
                  &quot;name&quot;: &quot;ca1eb824-c371-491d-ac13-37637e35c683&quot;,
                  &quot;vdev_type&quot;: &quot;disk&quot;,
                  &quot;guid&quot;: &quot;12841765308123764671&quot;,
                  &quot;path&quot;: &quot;/dev/disk/by-partuuid/ca1eb824-c371-491d-ac13-37637e35c683&quot;,
                  &quot;state&quot;: &quot;HEALTHY&quot;,
                  &quot;rep_dev_size&quot;: &quot;3.64T&quot;,
                  &quot;phys_space&quot;: &quot;3.64T&quot;,
                  &quot;read_errors&quot;: &quot;0&quot;,
                  &quot;write_errors&quot;: &quot;0&quot;,
                  &quot;checksum_errors&quot;: &quot;0&quot;,
                  &quot;vendor&quot;: &quot;ATA&quot;,
                  &quot;model&quot;: &quot;WDC WD40EFZX-68AWUN0&quot;,
                  &quot;size&quot;: &quot;3.6T&quot;
                },
                &quot;97cd98fb-8fb8-4ac4-bc84-bd8950a7ace7&quot;: {
                  &quot;name&quot;: &quot;97cd98fb-8fb8-4ac4-bc84-bd8950a7ace7&quot;,
                  &quot;vdev_type&quot;: &quot;disk&quot;,
                  &quot;guid&quot;: &quot;1527839927278881561&quot;,
                  &quot;path&quot;: &quot;/dev/disk/by-partuuid/97cd98fb-8fb8-4ac4-bc84-bd8950a7ace7&quot;,
                  &quot;state&quot;: &quot;HEALTHY&quot;,
                  &quot;rep_dev_size&quot;: &quot;3.64T&quot;,
                  &quot;phys_space&quot;: &quot;3.64T&quot;,
                  &quot;read_errors&quot;: &quot;0&quot;,
                  &quot;write_errors&quot;: &quot;0&quot;,
                  &quot;checksum_errors&quot;: &quot;0&quot;,
                  &quot;vendor&quot;: &quot;ATA&quot;,
                  &quot;model&quot;: &quot;WDC WD40EFZX-68AWUN0&quot;,
                  &quot;size&quot;: &quot;3.6T&quot;
                },
                &quot;e9ddba5f-f948-4734-a472-cb8aa5f0ff65&quot;: {
                  &quot;name&quot;: &quot;e9ddba5f-f948-4734-a472-cb8aa5f0ff65&quot;,
                  &quot;vdev_type&quot;: &quot;disk&quot;,
                  &quot;guid&quot;: &quot;6982750226085199860&quot;,
                  &quot;path&quot;: &quot;/dev/disk/by-partuuid/e9ddba5f-f948-4734-a472-cb8aa5f0ff65&quot;,
                  &quot;state&quot;: &quot;HEALTHY&quot;,
                  &quot;rep_dev_size&quot;: &quot;3.64T&quot;,
                  &quot;phys_space&quot;: &quot;3.64T&quot;,
                  &quot;read_errors&quot;: &quot;0&quot;,
                  &quot;write_errors&quot;: &quot;0&quot;,
                  &quot;checksum_errors&quot;: &quot;0&quot;,
                  &quot;vendor&quot;: &quot;ATA&quot;,
                  &quot;model&quot;: &quot;WDC WD40EFZX-68AWUN0&quot;,
                  &quot;size&quot;: &quot;3.6T&quot;
                }
              }
            }
          }
        }
      },
      &quot;dedup&quot;: {
        &quot;mirror-2&quot;: {
          &quot;name&quot;: &quot;mirror-2&quot;,
          &quot;vdev_type&quot;: &quot;mirror&quot;,
          &quot;guid&quot;: &quot;2227766268377771003&quot;,
          &quot;state&quot;: &quot;HEALTHY&quot;,
          &quot;alloc_space&quot;: &quot;89.1M&quot;,
          &quot;total_space&quot;: &quot;3.62T&quot;,
          &quot;def_space&quot;: &quot;3.62T&quot;,
          &quot;rep_dev_size&quot;: &quot;3.62T&quot;,
          &quot;read_errors&quot;: &quot;0&quot;,
          &quot;write_errors&quot;: &quot;0&quot;,
          &quot;checksum_errors&quot;: &quot;0&quot;,
          &quot;vdevs&quot;: {
            &quot;db017360-d8e9-4163-961b-144ca75293a3&quot;: {
              &quot;name&quot;: &quot;db017360-d8e9-4163-961b-144ca75293a3&quot;,
              &quot;vdev_type&quot;: &quot;disk&quot;,
              &quot;guid&quot;: &quot;17880913061695450307&quot;,
              &quot;path&quot;: &quot;/dev/disk/by-partuuid/db017360-d8e9-4163-961b-144ca75293a3&quot;,
              &quot;state&quot;: &quot;HEALTHY&quot;,
              &quot;rep_dev_size&quot;: &quot;3.63T&quot;,
              &quot;phys_space&quot;: &quot;3.64T&quot;,
              &quot;read_errors&quot;: &quot;0&quot;,
              &quot;write_errors&quot;: &quot;0&quot;,
              &quot;checksum_errors&quot;: &quot;0&quot;,
              &quot;vendor&quot;: &quot;ATA&quot;,
              &quot;model&quot;: &quot;WDC WD40EFZX-68AWUN0&quot;,
              &quot;size&quot;: &quot;3.6T&quot;
            },
            &quot;952c3baf-b08a-4a8c-b7fa-33a07af5fe6f&quot;: {
              &quot;name&quot;: &quot;952c3baf-b08a-4a8c-b7fa-33a07af5fe6f&quot;,
              &quot;vdev_type&quot;: &quot;disk&quot;,
              &quot;guid&quot;: &quot;10276374011610020557&quot;,
              &quot;path&quot;: &quot;/dev/disk/by-partuuid/952c3baf-b08a-4a8c-b7fa-33a07af5fe6f&quot;,
              &quot;state&quot;: &quot;HEALTHY&quot;,
              &quot;rep_dev_size&quot;: &quot;3.63T&quot;,
              &quot;phys_space&quot;: &quot;3.64T&quot;,
              &quot;read_errors&quot;: &quot;0&quot;,
              &quot;write_errors&quot;: &quot;0&quot;,
              &quot;checksum_errors&quot;: &quot;0&quot;,
              &quot;vendor&quot;: &quot;ATA&quot;,
              &quot;model&quot;: &quot;WDC WD40EFZX-68AWUN0&quot;,
              &quot;size&quot;: &quot;3.6T&quot;
            }
          }
        }
      },
      &quot;special&quot;: {
        &quot;25d418f8-92bd-4327-b59f-7ef5d5f50d81&quot;: {
          &quot;name&quot;: &quot;25d418f8-92bd-4327-b59f-7ef5d5f50d81&quot;,
          &quot;vdev_type&quot;: &quot;disk&quot;,
          &quot;guid&quot;: &quot;3935742873387713123&quot;,
          &quot;path&quot;: &quot;/dev/disk/by-partuuid/25d418f8-92bd-4327-b59f-7ef5d5f50d81&quot;,
          &quot;state&quot;: &quot;HEALTHY&quot;,
          &quot;alloc_space&quot;: &quot;37.4M&quot;,
          &quot;total_space&quot;: &quot;444G&quot;,
          &quot;def_space&quot;: &quot;444G&quot;,
          &quot;rep_dev_size&quot;: &quot;444G&quot;,
          &quot;phys_space&quot;: &quot;447G&quot;,
          &quot;read_errors&quot;: &quot;0&quot;,
          &quot;write_errors&quot;: &quot;0&quot;,
          &quot;checksum_errors&quot;: &quot;0&quot;,
          &quot;vendor&quot;: &quot;ATA&quot;,
          &quot;model&quot;: &quot;Micron_5300_MTFDDAK480TDS&quot;,
          &quot;size&quot;: &quot;447.1G&quot;
        }
      },
      &quot;error_count&quot;: &quot;0&quot;
    }
  }
}</pre> <h2>SEE ALSO</h2>
<p>zpool-events(8), zpool-history(8), zpool-iostat(8), zpool-list(8), zpool-resilver(8), zpool-scrub(8), zpool-wait(8)</p>
