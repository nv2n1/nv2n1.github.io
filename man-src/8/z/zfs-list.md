---
title: "zfs-list(8)"
name: "zfs-list"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-list/"
description: "zfs-list – list properties of ZFS datasets"
---

<p><code>zfs-list</code> – list properties of ZFS datasets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>list</code> [<code>-r</code>|<code>-d</code> <var>depth</var>] [<code>-Hp</code>] [<code>-j</code> [<var>--json-int</var>]] [<code>-o</code> <var>property</var>[,<var>property</var>]…] [<code>-s</code> <var>property</var>]… [<code>-S</code> <var>property</var>]… [<code>-t</code> <var>type</var>[,<var>type</var>]…] [<var>filesystem</var>|<var>volume</var>|<var>snapshot</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>By default, all file systems and volumes are displayed, with the following fields: <b>name</b>, <b>used</b>, <b>available</b>, <b>referenced</b>, <b>mountpoint</b>. Snapshots are displayed if the <b>listsnapshots</b> pool property is <b>on</b> (the default is <b>off</b>) or if the <code>-t</code> <b>snapshot</b> or <code>-t</code> <b>all</b> options are specified.</p>
<dl> 
<dt><code>-H</code></dt> 
<dd>Used for scripting mode. Do not print headers, and separate fields by a single tab instead of arbitrary white space.</dd> 
<dt><code>-j</code>, <code>--json</code> [<var>--json-int</var>]</dt> 
<dd>Print the output in JSON format. Specify <b>--json-int</b> to print the numbers in integer format instead of strings in JSON output.</dd> 
<dt><code>-d</code> <var>depth</var></dt> 
<dd>Recursively display any children of the dataset, limiting the recursion to <var>depth</var>. A <var>depth</var> of <b>1</b> will display only the dataset and its direct children.</dd> 
<dt><code>-o</code> <var>property</var></dt> 
<dd>A comma-separated list of properties to display. Each property must be: <ul> <li>One of the properties described in the Native Properties section of zfsprops(7)</li> <li>A user property</li> <li>The value <b>name</b> to display the dataset name</li> <li>The value <b>space</b> to display space usage properties on file systems and volumes. This is a shortcut for specifying <code>-o</code> <b>name</b>,<b>avail</b>,<b>used</b>,<b>usedsnap</b>,<b>usedds</b>,<b>usedrefreserv</b>,<b>usedchild</b> <code>-t</code> <b>filesystem</b>,<b>volume</b>.</li> </ul> </dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively display any children of the dataset on the command line.</dd> 
<dt><code>-s</code> <var>property</var></dt> 
<dd>A property for sorting the output by column in ascending order based on the value of the property. The property must be one of the properties described in the Properties section of zfsprops(7) or the value <b>name</b> to sort by the dataset name. Multiple properties can be specified to operate together using multiple <code>-s</code> or <code>-S</code> options. Multiple <code>-s</code> and <code>-S</code> options are evaluated from left to right to supply sort keys in decreasing order of priority. Property types operate as follows: <ul> <li>Numeric types sort in numeric order.</li> <li>String types sort in alphabetical order.</li> <li>Types inappropriate for a row sort that row to the literal bottom, regardless of the specified ordering.</li> </ul> <p>If no sort columns are specified, or if two lines of output would sort equally across all specified columns, then datasets and bookmarks are sorted by name, whereas snapshots are sorted first by the name of their dataset and then by the time of their creation. When no sort columns are specified but snapshots are listed, this default behavior causes snapshots to be grouped under their datasets in chronological order by creation time.</p> </dd> 
<dt><code>-S</code> <var>property</var></dt> 
<dd>Same as <code>-s</code>, but sorts by <var>property</var> in descending order.</dd> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>A comma-separated list of types to display, where <var>type</var> is one of <b>filesystem</b>, <b>snapshot</b>, <b>volume</b>, <b>bookmark</b>, or <b>all</b>. For example, specifying <code>-t</code> <b>snapshot</b> displays only snapshots. <b>fs</b>, <b>snap</b>, or <b>vol</b> can be used as aliases for <b>filesystem</b>, <b>snapshot</b>, or <b>volume</b>.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Listing ZFS Datasets</h3>
<p>The following command lists all active file systems and volumes in the system. Snapshots are displayed if <b>listsnaps</b>=<b>on</b>. The default is <b>off</b>. See zpoolprops(7) for more information on pool properties.</p> <pre># <code>zfs</code> <code>list</code>
NAME                      USED  AVAIL  REFER  MOUNTPOINT
pool                      450K   457G    18K  /pool
pool/home                 315K   457G    21K  /export/home
pool/home/anne             18K   457G    18K  /export/home/anne
pool/home/bob             276K   457G   276K  /export/home/bob</pre> <h3>Example 2: Listing ZFS filesystems and snapshots in JSON format</h3> <pre># <code>zfs</code> <code>list</code> <code>-j</code> <code>-t</code> <var>filesystem,snapshot</var> | <code>jq</code>
{
  &quot;output_version&quot;: {
    &quot;command&quot;: &quot;zfs list&quot;,
    &quot;vers_major&quot;: 0,
    &quot;vers_minor&quot;: 1
  },
  &quot;datasets&quot;: {
    &quot;pool&quot;: {
      &quot;name&quot;: &quot;pool&quot;,
      &quot;type&quot;: &quot;FILESYSTEM&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;properties&quot;: {
        &quot;used&quot;: {
          &quot;value&quot;: &quot;290K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;available&quot;: {
          &quot;value&quot;: &quot;30.5G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;referenced&quot;: {
          &quot;value&quot;: &quot;24K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;/pool&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;DEFAULT&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    },
    &quot;pool/home&quot;: {
      &quot;name&quot;: &quot;pool/home&quot;,
      &quot;type&quot;: &quot;FILESYSTEM&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;properties&quot;: {
        &quot;used&quot;: {
          &quot;value&quot;: &quot;48K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;available&quot;: {
          &quot;value&quot;: &quot;30.5G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;referenced&quot;: {
          &quot;value&quot;: &quot;24K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;/mnt/home&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;LOCAL&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    },
    &quot;pool/home/bob&quot;: {
      &quot;name&quot;: &quot;pool/home/bob&quot;,
      &quot;type&quot;: &quot;FILESYSTEM&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;properties&quot;: {
        &quot;used&quot;: {
          &quot;value&quot;: &quot;24K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;available&quot;: {
          &quot;value&quot;: &quot;30.5G&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;referenced&quot;: {
          &quot;value&quot;: &quot;24K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;/mnt/home/bob&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;INHERITED&quot;,
            &quot;data&quot;: &quot;pool/home&quot;
          }
        }
      }
    },
    &quot;pool/home/bob@v1&quot;: {
      &quot;name&quot;: &quot;pool/home/bob@v1&quot;,
      &quot;type&quot;: &quot;SNAPSHOT&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;dataset&quot;: &quot;pool/home/bob&quot;,
      &quot;snapshot_name&quot;: &quot;v1&quot;,
      &quot;properties&quot;: {
        &quot;used&quot;: {
          &quot;value&quot;: &quot;0B&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;available&quot;: {
          &quot;value&quot;: &quot;-&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;referenced&quot;: {
          &quot;value&quot;: &quot;24K&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        },
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;-&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;NONE&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    }
  }
}</pre> <h2>SEE ALSO</h2>
<p>zfsprops(7), zfs-get(8)</p>
