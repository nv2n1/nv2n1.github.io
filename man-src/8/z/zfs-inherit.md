---
title: "zfs-inherit(8)"
name: "zfs-inherit"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-inherit/"
description: "zfs-set – set properties on ZFS datasets"
---

<p><code>zfs-set</code> – set properties on ZFS datasets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>set</code> [<code>-u</code>] <var>property</var>=<var>value</var> [<var>property</var>=<var>value</var>]… <var>filesystem</var>|<var>volume</var>|<var>snapshot</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>get</code> [<code>-r</code>|<code>-d</code> <var>depth</var>] [<code>-Hp</code>] [<code>-j</code> [<var>--json-int</var>]] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>source</var>[,<var>source</var>]…] [<code>-t</code> <var>type</var>[,<var>type</var>]…] <code>all</code>|<var>property</var>[,<var>property</var>]… [<var>filesystem</var>|<var>volume</var>|<var>snapshot</var>|<var>bookmark</var>]…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>inherit</code> [<code>-rS</code>] <var>property</var> <var>filesystem</var>|<var>volume</var>|<var>snapshot</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>set</code> [<code>-u</code>] <var>property</var>=<var>value</var> [<var>property</var>=<var>value</var>]… <var>filesystem</var>|<var>volume</var>|<var>snapshot</var>…</dt> 
<dd>Only some properties can be edited. See zfsprops(7) for more information on what properties can be set and acceptable values. Numeric values can be specified as exact values, or in a human-readable form with a suffix of <b>B</b>, <b>K</b>, <b>M</b>, <b>G</b>, <b>T</b>, <b>P</b>, <b>E</b>, <b>Z</b> (for bytes, kilobytes, megabytes, gigabytes, terabytes, petabytes, exabytes, or zettabytes, respectively). User properties can be set on snapshots. For more information, see the <i>User Properties</i> section of zfsprops(7). <dl> 
<dt><code>-u</code></dt> 
<dd>Update mountpoint, sharenfs, sharesmb property but do not mount or share the dataset.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>get</code> [<code>-r</code>|<code>-d</code> <var>depth</var>] [<code>-Hp</code>] [<code>-j</code> [<var>--json-int</var>]] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>source</var>[,<var>source</var>]…] [<code>-t</code> <var>type</var>[,<var>type</var>]…] <code>all</code>|<var>property</var>[,<var>property</var>]… [<var>filesystem</var>|<var>volume</var>|<var>snapshot</var>|<var>bookmark</var>]…</dt> 
<dd>Displays properties for the given datasets. If no datasets are specified, then the command displays properties for all datasets on the system. For each property, the following columns are displayed: <dl> 
<dt><b>name</b></dt> 
<dd>Dataset name</dd> 
<dt><b>property</b></dt> 
<dd>Property name</dd> 
<dt><b>value</b></dt> 
<dd>Property value</dd> 
<dt><b>source</b></dt> 
<dd>Property source <b>local</b>, <b>default</b>, <b>inherited</b>, <b>temporary</b>, <b>received</b>, or <b>-</b> (none).</dd> </dl> <p>All columns are displayed by default, though this can be controlled by using the <code>-o</code> option. This command takes a comma-separated list of properties as described in the Native Properties and User Properties sections of zfsprops(7).</p> <p>The value <b>all</b> can be used to display all properties that apply to the given dataset's type (<b>filesystem</b>, <b>volume</b>, <b>snapshot</b>, or <b>bookmark</b>).</p> <dl> 
<dt><code>-j</code>, <code>--json</code> [<var>--json-int</var>]</dt> 
<dd>Display the output in JSON format. Specify <b>--json-int</b> to display numbers in integer format instead of strings for JSON output.</dd> 
<dt><code>-H</code></dt> 
<dd>Display output in a form more easily parsed by scripts. Any headers are omitted, and fields are explicitly separated by a single tab instead of an arbitrary amount of space.</dd> 
<dt><code>-d</code> <var>depth</var></dt> 
<dd>Recursively display any children of the dataset, limiting the recursion to <var>depth</var>. A depth of <b>1</b> will display only the dataset and its direct children.</dd> 
<dt><code>-o</code> <var>field</var></dt> 
<dd>A comma-separated list of columns to display, defaults to <b>name</b>,<b>property</b>,<b>value</b>,<b>source</b>.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively display properties for any children.</dd> 
<dt><code>-s</code> <var>source</var></dt> 
<dd>A comma-separated list of sources to display. Those properties coming from a source other than those in this list are ignored. Each source must be one of the following: <b>local</b>, <b>default</b>, <b>inherited</b>, <b>temporary</b>, <b>received</b>, or <b>none</b>. The default value is all sources.</dd> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>A comma-separated list of types to display, where <var>type</var> is one of <b>filesystem</b>, <b>snapshot</b>, <b>volume</b>, <b>bookmark</b>, or <b>all</b>. <b>fs</b>, <b>snap</b>, or <b>vol</b> can be used as aliases for <b>filesystem</b>, <b>snapshot</b>, or <b>volume</b>.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>inherit</code> [<code>-rS</code>] <var>property</var> <var>filesystem</var>|<var>volume</var>|<var>snapshot</var>…</dt> 
<dd>Clears the specified property, causing it to be inherited from an ancestor, restored to default if no ancestor has the property set, or with the <code>-S</code> option reverted to the received value if one exists. See zfsprops(7) for a listing of default values, and details on which properties can be inherited. <dl> 
<dt><code>-r</code></dt> 
<dd>Recursively inherit the given property for all children.</dd> 
<dt><code>-S</code></dt> 
<dd>Revert the property to the received value, if one exists; otherwise, for non-inheritable properties, to the default; otherwise, operate as if the <code>-S</code> option was not specified.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Creating a ZFS File System Hierarchy</h3>
<p>The following commands create a file system named <var>pool/home</var> and a file system named <var>pool/home/bob</var>. The mount point /export/home is set for the parent file system, and is automatically inherited by the child file system.</p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home</var></code></p>
<p><code># <code>zfs</code> <code>set</code> <b>mountpoint</b>=<var>/export/home pool/home</var></code></p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home/bob</var></code></p> <h3>Example 2: Disabling and Enabling File System Compression</h3>
<p>The following command disables the <b>compression</b> property for all file systems under <var>pool/home</var>. The next command explicitly enables <b>compression</b> for <var>pool/home/anne</var>.</p>
<p><code># <code>zfs</code> <code>set</code> <b>compression</b>=<b>off</b> <var>pool/home</var></code></p>
<p><code># <code>zfs</code> <code>set</code> <b>compression</b>=<b>on</b> <var>pool/home/anne</var></code></p> <h3>Example 3: Setting a Quota on a ZFS File System</h3>
<p>The following command sets a quota of 50 Gbytes for <var>pool/home/bob</var>:</p>
<p><code># <code>zfs</code> <code>set</code> <b>quota</b>=<var>50G pool/home/bob</var></code></p> <h3>Example 4: Listing ZFS Properties</h3>
<p>The following command lists all properties for <var>pool/home/bob</var>:</p> <pre># <code>zfs</code> <code>get</code> <b>all</b> <var>pool/home/bob</var>
NAME           PROPERTY              VALUE                  SOURCE
pool/home/bob  type                  filesystem             -
pool/home/bob  creation              Tue Jul 21 15:53 2009  -
pool/home/bob  used                  21K                    -
pool/home/bob  available             20.0G                  -
pool/home/bob  referenced            21K                    -
pool/home/bob  compressratio         1.00x                  -
pool/home/bob  mounted               yes                    -
pool/home/bob  quota                 20G                    local
pool/home/bob  reservation           none                   default
pool/home/bob  recordsize            128K                   default
pool/home/bob  mountpoint            /pool/home/bob         default
pool/home/bob  sharenfs              off                    default
pool/home/bob  checksum              on                     default
pool/home/bob  compression           on                     local
pool/home/bob  atime                 on                     default
pool/home/bob  devices               on                     default
pool/home/bob  exec                  on                     default
pool/home/bob  setuid                on                     default
pool/home/bob  readonly              off                    default
pool/home/bob  zoned                 off                    default
pool/home/bob  snapdir               hidden                 default
pool/home/bob  acltype               off                    default
pool/home/bob  aclmode               discard                default
pool/home/bob  aclinherit            restricted             default
pool/home/bob  canmount              on                     default
pool/home/bob  xattr                 on                     default
pool/home/bob  copies                1                      default
pool/home/bob  version               4                      -
pool/home/bob  utf8only              off                    -
pool/home/bob  normalization         none                   -
pool/home/bob  casesensitivity       sensitive              -
pool/home/bob  vscan                 off                    default
pool/home/bob  nbmand                off                    default
pool/home/bob  sharesmb              off                    default
pool/home/bob  refquota              none                   default
pool/home/bob  refreservation        none                   default
pool/home/bob  primarycache          all                    default
pool/home/bob  secondarycache        all                    default
pool/home/bob  usedbysnapshots       0                      -
pool/home/bob  usedbydataset         21K                    -
pool/home/bob  usedbychildren        0                      -
pool/home/bob  usedbyrefreservation  0                      -</pre> <p>The following command gets a single property value:</p> <pre># <code>zfs</code> <code>get</code> <code>-H</code> <code>-o</code> <b>value compression</b> <var>pool/home/bob</var>
on</pre> <p>The following command gets a single property value recursively in JSON format:</p> <pre># <code>zfs</code> <code>get</code> <code>-j</code> <code>-r</code> <b>mountpoint</b> <var>pool/home</var> | <code>jq</code>
{
  &quot;output_version&quot;: {
    &quot;command&quot;: &quot;zfs get&quot;,
    &quot;vers_major&quot;: 0,
    &quot;vers_minor&quot;: 1
  },
  &quot;datasets&quot;: {
    &quot;pool/home&quot;: {
      &quot;name&quot;: &quot;pool/home&quot;,
      &quot;type&quot;: &quot;FILESYSTEM&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;createtxg&quot;: &quot;10&quot;,
      &quot;properties&quot;: {
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;/pool/home&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;DEFAULT&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    },
    &quot;pool/home/bob&quot;: {
      &quot;name&quot;: &quot;pool/home/bob&quot;,
      &quot;type&quot;: &quot;FILESYSTEM&quot;,
      &quot;pool&quot;: &quot;pool&quot;,
      &quot;createtxg&quot;: &quot;1176&quot;,
      &quot;properties&quot;: {
        &quot;mountpoint&quot;: {
          &quot;value&quot;: &quot;/pool/home/bob&quot;,
          &quot;source&quot;: {
            &quot;type&quot;: &quot;DEFAULT&quot;,
            &quot;data&quot;: &quot;-&quot;
          }
        }
      }
    }
  }
}</pre> <p>The following command lists all properties with local settings for <var>pool/home/bob</var>:</p> <pre># <code>zfs</code> <code>get</code> <code>-r</code> <code>-s</code> <b>local</b> <code>-o</code> <b>name</b>,<b>property</b>,<b>value all</b> <var>pool/home/bob</var>
NAME           PROPERTY              VALUE
pool/home/bob  quota                 20G
pool/home/bob  compression           on</pre> <h3>Example 5: Inheriting ZFS Properties</h3>
<p>The following command causes <var>pool/home/bob</var> and <var>pool/home/anne</var> to inherit the <b>checksum</b> property from their parent.</p>
<p><code># <code>zfs</code> <code>inherit</code> <b>checksum</b> <var>pool/home/bob pool/home/anne</var></code></p> <h3>Example 6: Setting User Properties</h3>
<p>The following example sets the user-defined <var>com.example</var>:<var>department</var> property for a dataset:</p>
<p><code># <code>zfs</code> <code>set</code> <var>com.example</var>:<var>department</var>=<var>12345 tank/accounting</var></code></p> <h3>Example 7: Setting sharenfs Property Options on a ZFS File System</h3>
<p>The following commands show how to set <b>sharenfs</b> property options to enable read-write access for a set of IP addresses and to enable root access for system &quot;neo&quot; on the <var>tank/home</var> file system:</p>
<p><code># <code>zfs</code> <code>set</code> <b>sharenfs</b>='<var>rw</var>=@123.123.0.0/16:[::1],root=<var>neo</var>' tank/home</code></p>
<p>If you are using DNS for host name resolution, specify the fully-qualified hostname.</p> <h2>SEE ALSO</h2>
<p>zfsprops(7), zfs-list(8)</p>
