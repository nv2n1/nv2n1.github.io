---
title: "lfs-setstripe(1)"
name: "lfs-setstripe"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-setstripe/"
description: "lfs-setstripe – set striping pattern of a file or directory default"
---

<p>lfs-setstripe – set striping pattern of a file or directory default</p> <h2>SYNOPSIS</h2>
<pre><code>lfs setstripe [STRIPE_OPTIONS] DIRECTORY|FILENAME
lfs setstripe -E COMP_END [STRIPE_OPTIONS] ... DIRECTORY|FILENAME
lfs setstripe --comp-add -E COMP_END [STRIPE_OPTIONS] ... FILENAME
lfs setstripe --comp-del [-I COMP_ID|--comp-flags=COMP_FLAGS] FILENAME
lfs setstripe --comp-set [-I COMP_ID|--comp-flags=COMP_FLAGS] FILENAME
lfs setstripe -N[MIRROR_COUNT] [STRIPE_OPTIONS] DIRECTORY|FILENAME
lfs setstripe -d DIRECTORY
lfs setstripe --yaml=YAML_TEMPLATE_FILE.LYL FILENAME
lfs setstripe --copy=SOURCE_TEMPLATE_FILE FILENAME
lfs setstripe --foreign[=FOREIGN_TYPE] [--flags=HEX] --xattr=LAYOUT_STRING FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lfs setstripe</b> command is used to create a new <i>FILENAME</i> in a Lustre filesystem with the specified layout, or to specify the default layout for new files created in <i>DIRECTORY</i>, or anywhere in the filesystem if <i>DIRECTORY</i> is the filesystem root and no other layout takes precedence.</p>
<p>Files with composite layouts allow different <i>STRIPE_OPTIONS</i> to be specified for non-overlapping extents of the file. Files will inherit options not explicitly specified on the command line either from the default layout on the parent directory, or from the filesystem-wide default. New subdirectories created under root directory will not explicitly copy the default layout at creation time, but will implicitly inherit the default layout at runtime. The default layout set on a non-root directory will be copied to any new subdirectories created within that directory at the time they are created. Setstripe can be restricted to privileged users (with<b>CAP_SYS_RESOURCE</b>, see <b><a href="/docs/linux/man/8-setcap/">setcap</a></b>(8)) by setting the parameter <b>llite.*.enable_setstripe_gid=0</b>, to an administrator group (e.g. <b>wheel</b>) by using its numeric group ID, or <b>-1</b> to permit all users this functionality (the default).</p>
<dl> 
<dt><b>lfs setstripe [<i>STRIPE_OPTIONS</i> ...] <i>DIRECTORY</i>|<i>FILENAME</i></b></dt> 
<dd>Create a new <i>FILENAME</i> with specified plain layout using the specified <i>STRIPE_OPTIONS</i>, or replace the default file layout on an existing <i>DIRECTORY</i>.</dd> 
<dt><b>lfs setstripe -E <i>END_OFFSET</i> [<i>STRIPE_OPTIONS</i>] ... <i>DIRECTORY</i>|<i>FILENAME</i></b></dt> 
<dd>Create a new composite <i>FILENAME</i> with one or more component layouts (where <i>END_OFFSET</i> marks the end of the current component), or set or replace the default file layout on an existing <i>DIRECTORY.</i></dd> 
<dt><b>lfs setstripe --component-add -E <i>END_OFFSET</i> [<i>STRIPE_OPTIONS</i>] ... <i>FILENAME</i></b></dt> 
<dd>Add one or more components after the last component of an existing composite file that does not yet have a component at <b>eof</b>.</dd> 
<dt><b>lfs setstripe --comp-del [<b>-I </b><i>COMP_ID</i> | <b>--comp-flags </b><i>COMP_FLAGS</i>] <i>FILENAME</i></b></dt> 
<dd>Remove the component(s) specified by component ID or flags from <i>FILENAME</i>.</dd> 
<dt><b>lfs setstripe --comp-set [<b>-I </b><i>COMP_ID</i> | <b>--comp-flags </b><i>COMP_FLAGS</i>] <i>FILENAME</i></b></dt> 
<dd>Set or clear <i>COMP_FLAGS</i> on the specified component. This command can be only be applied to mirrored files.</dd> 
<dt><b>lfs setstripe -N [<i>MIRROR_COUNT</i>] [<i>COMPONENT_OPTIONS</i>] <i>DIRECTORY</i>|<i>FILENAME</i></b></dt> 
<dd>Create a new <i>FILENAME</i> with the specified number of mirrors and other specified layout options, or set or replace the default file layout on an existing <i>DIRECTORY</i>.</dd> 
<dt><b>lfs setstripe -d <i>DIRECTORY</i></b></dt> 
<dd>Delete the default layout on the specified directory. It is not necessary to delete the default layout on a directory before replacing it, only if the directory should revert from a directory-specific default layout to using the global filesystem default layout stored on the root directory.</dd> 
<dt><b>lfs setstripe --yaml=<i>YAML_TEMPLATE_FILE.LYL</i> <i>FILENAME</i></b></dt> 
<dd>Create a new <i>FILENAME</i> using the Lustre YAML Layout template <i>YAML_TEMPLATE_FILE.LYL</i>, created from <i>EXISTING_FILE</i> via: <br/> <b>lfs getstripe --yaml <i>EXISTING_FILE</i> &gt; <i>YAML_TEMPLATE_FILE.LYL</i></b> <br/> <i>YAML_TEMPLATE_FILE.LYL</i> is a plain-text file that may be saved and/or modified after creation. This allows complex file layouts to be created once and re-used later.</dd> 
<dt><b>lfs setstripe --copy=<i>SOURCE_TEMPLATE_FILE</i> <i>FILENAME</i></b></dt> 
<dd>Create a new <i>file</i> using the same layout as an existing <i>SOURCE_TEMPLATE_FILE</i>. This is similar to the <b>--yaml</b> option but avoids the need for the intermediate <b>.lyl</b> file.</dd> 
<dt><b>lfs setstripe --foreign[=<i>FOREIGN_TYPE</i><b>] [--flags=</b><i>HEX</i><b>] --xattr=</b><i>LAYOUT_STRING</i> <i>FILENAME</i></b></dt> 
<dd>Create a new <i>FILENAME</i> with a foreign/non-lustre layout of type <i>FOREIGN_TYPE (<b>none</b>, <b>daos</b>, ...)</i> with flags <i>HEX</i> and a free-format layout value of <i>LAYOUT_STRING.</i></dd>
</dl> <h2>STRIPE_OPTIONS</h2>
<p>The various OST stripe related options are listed and explained below:</p>
<dl> 
<dt><b>-c, <b>--stripe-count </b><i>STRIPE_COUNT</i></b></dt> 
<dd>The number of OSTs to stripe a file over. <b>0 </b>means to use the filesystem-wide default stripe count (default 1), and <b>-1 </b>means to stripe over all available OSTs.</dd> 
<dt><b>-C, <b>--overstripe-count </b><i>STRIPE_COUNT</i></b></dt> 
<dd>The number of stripes to create, creating &gt; 1 stripe per OST if count exceeds the number of OSTs in the file system. <b>0 </b>means to use the filesystem-wide default stripe count (default 1), and <b> range -1 to -32</b>means to stripe over all available OSTs in multiple of OST count. For example, <b>-1</b> means one stripe per OST, -2 means two stripes per OST, and so on.</dd> 
<dt><b>-S, <b>--stripe-size </b><i>STRIPE_SIZE</i></b></dt> 
<dd>The number of bytes to store on each OST before moving to the next OST. A stripe size of <b>0</b> means the file should use the filesystem-wide default stripe size (default 4MiB). An optional suffix can be used to specify the units in <b>K</b>ibi-, <b>M</b>ebi-, or <b>G</b>ibibytes. The <i>STRIPE_SIZE</i> must be a multiple of 64KiB. Values below 4096 are assumed to be in KiB units.</dd> 
<dt><b>-i, <b>--stripe-index </b><i>START_OST_IDX</i></b></dt> 
<dd>The OST index (starting at 0) on which to start striping for this file. A <i>START_OST_IDX</i> of <b>-1</b> allows the MDS to choose the starting index and it is strongly recommended, as this allows space and load balancing to be done by the MDS as needed.</dd> 
<dt><b>-L</b>, <b>--layout</b> <i>LAYOUT_TYPE</i></dt> 
<dd>The type of layout for that component, which can be one of:</dd>
</dl>
<p><b>raid0 - stripe the file data across</b> <i>STRIPE_COUNT</i> OST objects in units of <i>STRIPE_SIZE</i> chunks. This is the default layout if not specified.</p>
<p><b>mdt - place the first component of the file data on the MDT for faster</b> access where the inode is located. This can be used for small files, and with composite file layouts. The <b>mdt</b> type may only be used for first component of a file. The <i>STRIPE_SIZE</i> of the MDT component is always equal to the component size. There is also a per-MDT tunable parameter <i>lod.dom_stripesize</i> that limits the maximum size of a DoM stripe. It can be changed on the MDS via <b>lctl set_param lod.*.dom_stripesize=<i>STRIPE_SIZE</i> ,</b> where <i>STRIPE_SIZE</i> must be a multiple of 64KiB in size, see also <b>lctl</b>(8) for details.</p>
<dl> 
<dt><b>-o, <b>--ost </b><i>OST_IDX</i></b></dt> 
<dd>Used to specify the exact stripe layout on the file system. <i>OST_IDX</i> is a list of OSTs referenced by their indices, which are specified in decimal or hex form and can be obtained using the <b>lfs osts</b> command. The list format consists of individual OST indices and index ranges separated by commas, e.g. 1,2-4,7. The <b>-o</b> option may be specified multiple times to stripe across the union of all listed OSTs. If the <b>-c</b> option is combined with <b>-o</b> the <i>STRIPE_COUNT</i> must agree with the number of OSTs in <i>OST_IDX</i>. If the <b>-i</b> option is combined with <b>-o</b> the <i>START_OST_IDX</i> must be in the OST list, and it will be used as the index on which to start striping the file. Otherwise the striping will occur in the order specified in <i>OST_IDX</i>.</dd> 
<dt><b>-p, <b>--pool </b><i>POOL_NAME</i></b></dt> 
<dd>Allocate objects from the predefined OST pool <i>POOL_NAME</i> for the layout of this file or component. The <i>STRIPE_COUNT</i>, <i>STRIPE_SIZE</i>, and <i>START_OST_IDX</i> can be used to select a subset of the OSTs within the pool; the <i>START_OST_IDX</i> must be part of the pool or an error will be returned. It is possible to specify a different pool for each component of a file. If no pool is specified, it will be inherited from the previous component (for later components of a composite layout) or the parent or root directory (for plain <b>raid0</b> layouts, or the first component of a composite file). Use <b>pool_name=ignore</b> to force a component without a pool set (no inheritance from last component, root or parent). Use <b>pool_name=''</b> or <b>pool_name=inherit</b> (since Lustre 2.15) to force a component to inherit the pool from the parent or root directory instead of the previous component.</dd> 
<dt><b>--foreign [<i>FOREIGN_TYPE</i>]</b></dt> 
<dd>file layout is non-lustre/free-format and of type <i>FOREIGN_TYPE</i> , if specified (see also <i>--xattr</i> and <i>--flags</i> options). Current known types are <b>none</b> and <b>symlink</b> , default is <b>none</b> <b>-x, <b>--xattr </b><i>LAYOUT_STRING</i></b> Mandatory non-lustre/free-format layout/LOV EA content for <i>foreign</i> file.</dd> 
<dt><b>-F, <b>--flags </b><i>HEX</i></b></dt> 
<dd>Optional bitmap of flags for foreign type.</dd>
</dl> <h2>COMPONENT_OPTIONS</h2>
<p>The various component related options are listed and explained below. The <b>--component-*</b> options can be shortened to <b>--comp-*</b> if desired.</p>
<dl> 
<dt><b>-E, <b>--component-end </b><i>END_OFFSET</i></b></dt> 
<dd>Add a new component to a file using the <i>STRIPE_OPTIONS</i> following the <b>-E</b> argument. These options apply to the component ending at offset <i>END_OFFSET</i> in bytes, or by using a suffix (KMGTP) to specify base-two units, such as 256M for 2^28 bytes. An offset of <b>-1</b> or <b>eof</b> means the following options extend to the end of the file. The first component starts at offset 0, and each subsequent component starts at the end of the previous component, so they must be specified in increasing file offset order, and must be a multiple of 64KiB to align with the minimum <i>STRIPE_SIZE</i> value. Values below 4096 are assumed to be in KiB units.</dd>
</dl>

<p>The first component specified will inherit default parameters from the parent directory or the root directory like a plain layout, as specified above. Later components will inherit the default layout parameters from the previous component. Multiple <b>-E</b> options are used to separate the <i>STRIPE_OPTIONS</i> parameters for different regions of the file.</p>

<p>If a file does not have a component extending to <b>eof</b> it will generate an error when trying to write beyond the last component <i>end</i>. This can be useful to limit the size of a file to the end of the last specified component, or use <b>--component-add</b> to add more components to the end of the file.</p>
<dl> 
<dt><b>-z, --extension-size, --ext-size <i>EXT_SIZE</i></b></dt> 
<dd>This option modifies the <b>-E</b> option, components which have this option specified are created as pairs of components, extendable and extension ones.</dd>
</dl>

<p>The extendable component starts at offset 0 if this is the first component of the file. In this case it ends at offset <i>EXT_SIZE</i> and it gets the flag <b>init</b> (initialized). The extendable component starts at the end of the previous component if this is not the first component of the file. In this case it ends at the same offset (0-length component).</p><p>The extension component covers the rest of the specified region up to the <i>END_OFFSET</i> specified by <b>-E</b> option and gets the flag <b>extension</b>. This component covers the space reserved for the extendable component but not used immediately, the later extension of the extendable component is done by <i>EXT_SIZE</i> each time until the extension component is used up. This is used to control the space on OSTs the stripe is located on, in case one of them is low on space, the remaining extension component region is added to the next component.</p> <dl> 
<dt><b>--ec, <b>--ec-stripe-count </b><i>DATA_STRIPES</i><b>+</b><i>PARITY_STRIPES</i></b></dt> 
<dd>Enable Erasure Coding (EC) for the file or directory layout by specifying the number of <i>DATA_STRIPES</i> per RAID Set and <i>PARITY_STRIPES</i> per RAID Set in the format <i>DATA+PARITY</i> or <i>DATA:PARITY.</i> For example, <b>--ec 8+2</b> specifies RAID Sets with 8 data stripes and 2 parity stripes each, providing fault tolerance for up to 2 OST failures per RAID Set.</dd>
</dl>

<p>When <b>--ec</b> is specified, a parity mirror is automatically created that matches the structure of the data mirror using Lustre's File Level Replication (FLR) mechanism. The parity mirror contains the erasure coding information needed to reconstruct data in case of OST failures.</p><p>The current EC implementation is &quot;read-only&quot; or &quot;offline&quot; erasure coding. Any write operation to the file causes the parity mirror to become stale. While stale, the parity information cannot be used for data reconstruction. The parity mirror must be resynchronized using the <b>lfs-mirror-resync</b>(1) command to bring it back into sync with the data mirror. Once resynchronized, the parity mirror provides protection for read operations, allowing data recovery in case of OST failures. This behavior is identical to how non-parity Lustre mirrors work. See <b>lfs-mirror-create</b>(1) and <b>lfs-mirror-resync</b>(1) for more information on mirror operations.</p>
<p>For data components with <i>STRIPE_COUNT</i> greater than <i>DATA_STRIPES</i>, the data component's stripes are divided into one or more independent RAID sets, each containing at most <i>DATA_STRIPES</i> data stripes, each with <i>PARITY_STRIPES</i> parity stripes. Each RAID Set is an independent protection domain. For example, a 16-stripe RAID0 data component with <b>--ec 8+2</b> is divided into 2 RAID Sets of 8+2 (requiring 4 total parity stripes in two independent domains). A 15-stripe data component with <b>--ec 8+2</b> is divided into one 8+2 RAID set and one 7+2 RAID Set.</p>
<p>The <i>DATA_STRIPES</i> value must be at least 2, and <i>PARITY_STRIPES</i> must be at least 1 and less than or equal to <i>DATA_STRIPES.</i> The supported limits are 32 data stripes and 4 parity stripes. The sum <i>DATA_STRIPES</i> + <i>PARITY_STRIPES</i> must not exceed 256. This is a theoretical limit of the underlying Cauchy matrix construction over GF(2^8) and applies even with <b>--ec-expert</b>.</p>
<p>For 1-stripe components the EC mirror will be created with only 1 parity stripe (ie. only single device redundancy). If 2 (or more) device redundancy is required for all components, then files should be created with <i>STRIPE_COUNT=2</i> (or more) data stripes.</p>
<p><b>EC Option Inheritance and Order Independence</b></p>
<p>The <b>--ec</b> option can appear anywhere in the command line and applies to all components within the same mirror to ensure the file data can be recovered even when <i>PARITY_STRIPES</i> OSTs used by the file have failed. When a single <b>--ec</b> option is specified, it applies to all components in the parity mirror. When multiple <b>--ec</b> options are used, each one inherits to subsequent components until it is replaced by another <b>--ec</b> option. The first <b>--ec</b> option applies to any components earlier in the command.</p>
<p>The <b>--ec</b> option is per-mirror and only applies within a single mirror definition (specified by <b>-N</b>). Different mirrors can have different EC configurations or no EC at all.</p> <dl> 
<dt><b>--ec-expert</b></dt> 
<dd>Equivalent to <b>--ec</b> but allows EC stripe counts that exceed the supported limits of 32 data stripes or 4 parity stripes. This option is intended for expert users who understand the performance and reliability implications, or for testing purposes.</dd>
</dl>

<p>The maximum allowed values are 255 for <i>DATA</i> and 15 for <i>PARITY</i>, with <i>DATA</i> + <i>PARITY</i> not exceeding 256 (Cauchy-matrix-over-GF(2^8) limit).</p>
<dl> 
<dt><b>--component-add</b></dt> 
<dd>Add components to the end an existing composite file. It is not possible to add components incrementally to the default directory layout, since the entire default layout can be replaced with a single <b>lfs setstripe</b> command. Adding components to mirrored files is not currently allowed.</dd> 
<dt><b>--component-del</b></dt> 
<dd>Delete specified the components from an existing file using either the <b>--component-id</b>|<b>-I</b> or <b>--component-flags</b>. Deletion must start with the last component. The ID specified by the <b>-I</b> option is the numerical unique ID of the component, it can be obtained using the <b>lfs getstripe -I</b> command. It is not possible to delete components from a default directory layout, since the entire default layout can be replaced with a single <b>lfs setstripe</b> call. The <b>--component-flags</b> option is used to specify certain type of components. The only allowed component flag for deleting a component is <b>^init</b> to indicate an uninstantiated component. Deleting a single component from mirrored files is not currently allowed, see the <b>lfs-mirror-split</b>(1) command.</dd> 
<dt><b>--component-flags <i>COMP_FLAGS</i></b></dt> 
<dd>Find, set, or clear <b>flags</b> on a specific component. Allowed <i>flags</i> are:</dd>
</dl>
<p><b>* init - component is initialized (has allocated objects). Used with</b> <b>--component-del --component-flags ^init</b> to find uninitialized components.</p>
<p><b>* prefer - component preferred for read/write in a mirrored file</b></p>
<p><b>* prefrd - component preferred for read in a mirrored file</b></p>
<p><b>* prefwr - component preferred for write in a mirrored file</b></p>
<p><b>* stale - component has outdated data in a mirrored file. This flag is</b> not allowed to be set on a component of the last non-stale mirror. Once a component is marked <b>stale</b>, it isn't permitted to clear this flag directly. <b>lfs-mirror-resync</b>(1) is required to clear the flag.</p>
<p><b>* nosync - mirror components will not be resynched by default when the</b> <b>lfs-mirror-resync</b>(1) command is run. This option is useful to freeze a file mirror as an old version or snapshot of the file.</p>
<p>A leading '^' before <i>flags</i> clears the flags, or finds components not matching the flags. Multiple flags can be separated by comma(s).</p>
<dl> 
<dt><b>-I, <b>--component-id </b><i>COMP_ID</i></b></dt> 
<dd>The numerical unique component ID to identify a component to be modified.</dd> 
<dt><b>-N,</b><b>--mirror-count</b><b><b></b>[<i>MIRROR_COUNT</i>]</b></dt> 
<dd>Create a file with <i>MIRROR_COUNT</i> identical replicas on the file or directory. The <i>MIRROR_COUNT</i> argument is optional and defaults to 1 if it's not specified; if specified, it must follow the <b>-N</b> option without a space. The maximum possible value for the mirror count is 16. <br/> The <i>STRIPE_OPTIONS</i> specify the specific layout for the mirror. It can be a plain layout with specific striping pattern or a composite layout. If not specified, the stripe options are inherited from the previous component. If there is no previous component, the <i>STRIPE_COUNT</i> and <i>STRIPE_SIZE</i> options are inherited from filesystem-wide default values, and OST <i>POOL_NAME</i> will be inherited from the parent directory. <br/> Multiple <b>-N</b> options may be specified, each with its own <i>STRIPE_OPTIONS</i> if there is a reason to have different layouts for the replicas, such as flash pools and archive pools (see <b>lfs-mirror-create</b>(1) for full details). <br/> <b>NOTE</b> that in the current client implementation, only <b>one</b> replica will be written by client nodes, and the other replicas need to be resynched using the <b>lfs mirror resync</b> command, or an external resync agent.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>lfs setstripe -S 128K -c 2 /mnt/lustre/file1</b></dt> 
<dd>This creates a file striped on two OSTs with 128KiB on each stripe.</dd> 
<dt><b>lfs setstripe -d /mnt/lustre/dir</b></dt> 
<dd>This deletes a default stripe pattern on dir. New files created in that directory will use the filesystem global default instead.</dd> 
<dt><b>lfs setstripe -N2 -E 1M -E eof -c -1 /mnt/lustre/dir1</b></dt> 
<dd>This sets a default mirror layout on a directory with 2 PFL mirrors. Each mirror has the same specified PFL layout.</dd> 
<dt><b>lfs setstripe -N -E 1M -L mdt -E eof --component-flags=prefer -p flash -N -E 1G -c 1 -p disk -E eof -c -1 /mnt/lustre/file1</b></dt> 
<dd>This creates a mirrored file with 2 replicas. The first replica is using the MDT for files smaller than 1MB, and the remainder of the file is on the <b>flash</b> OST pool with filesystem-wide default values. The second replica is on the <b>disk</b> OST pool, with 1 stripe for the first 1GB of the file, and striped across all OSTs in the <b>disk pool for the remainder of the file. Clients will</b> <b>prefer</b> the first (flash) replica for both reads and writes.</dd> 
<dt><b>lfs setstripe -E 4M -c 1 -E 64M -c 4 -E -1 -c -1 /mnt/lustre/file1</b></dt> 
<dd>This creates a file with composite layout, the component has 1 stripe and covers [0, 4MiB), the second component has 4 stripes and covers [4MiB, 64MiB), the last component stripes over all available OSTs and covers [64MiB, EOF).</dd> 
<dt><b>lfs setstripe -E -1 -z 64M /mnt/lustre/file1</b></dt> 
<dd>This creates a file with a composite layout, the component one covers [0, 64MiB) and the second component the rest [64MiB, EOF) originally. Once written beyond 64MiB the component one is extended to [0, 128MiB), once written beyond 128MiB it is extended to [0, 192MiB), etc; the second component is shortened appropriately.</dd>
</dl>

<p>When one of the OSTs of the first component layout is low on space, e.g. while writing beyond 192MiB, the first component is left as [0, 192MiB), and a new component is allocated between them, its layout repeats the first component layout but initialized on different OSTs so that the full OSTs are avoided. It is allocated and immediately extended to [192MiB, 256MiB), the following extension component is shortened again.</p>
<dl> 
<dt><b>lfs setstripe -E 1G -z 64M -E 100G -z 256M -E -1 -z 1G /mnt/lustre/file1</b></dt> 
<dd>This creates a file with a composite layout, the component one covers [0, 64MiB), the third component covers [1G, 1G), the fifth component covers [100GiB, 100GiB) originally. The second, fourth and sixth extension components cover the left space accordingly. The process of writing is similar to above, but when one of the OSTs of the first component layout is low on space, e.g. while writing beyond 192MiB in the example above, the first component is left as [0, 192MiB), the second (extension) component is removed, and its range spills over to the third and the fourth components - they are moved left to start at 192MiB instead of 100GiB; the third component is immediately extended and becomes [192MiB, 448MiB), the fourth (the extension one) component becomes [448MiB, 100GiB).</dd> 
<dt><b>lfs setstripe --component-add -E eof -c 4 /mnt/lustre/file1</b></dt> 
<dd>This add a component which starts at the end of last existing component to the end of file.</dd> 
<dt><b>lfs setstripe --component-del -I 1 /mnt/lustre/file1</b></dt> 
<dd>This deletes the component with ID equal to 1 from an existing file.</dd> 
<dt><b>lfs setstripe --comp-set -I 1 --comp-flags=^prefer,stale /mnt/lustre/file1</b></dt> 
<dd>This command will clear the <b>prefer</b> flag and set the <b>stale</b> flag on <b>file1</b> component ID 1.</dd> 
<dt><b>lfs setstripe -E 1M -L mdt -E -1 /mnt/lustre/file1</b></dt> 
<dd>Create <b>file1</b> with Data-on-MDT layout. The first 1MiB of the file data is placed on the MDT and rest of file is placed on OST(s) with default striping.</dd> 
<dt><b>lfs setstripe --yaml=/tmp/layout_yaml /mnt/lustre/file2</b></dt> 
<dd>This creates <b>file2</b> with layout stored in the layout template file <b>layout_yaml</b> which can be created with the <b>lfs getstripe --yaml</b> command.</dd> 
<dt><b>lfs setstripe --foreign=symlink --flags=0xda08 	--xattr=PUUID:CUUID /mnt/lustre/file1</b></dt> 
<dd>This creates foreign <b>file1</b> of type <b>symlink</b> with non-lustre/free-format <b>PUUID:CUUID</b> layout/LOV EA and flags <b>0xda08</b></dd> 
<dt><b>lfs setstripe -E -1 -c 8 --ec 8+2 /mnt/lustre/file1</b></dt> 
<dd>This creates <b>file1</b> with an Erasure Coding layout using 8 data stripes and 2 parity stripes. The file will have two mirrors: a data mirror with 8 stripes and a parity mirror with the erasure coding information. Since the data component has 8 stripes and the EC specification is 8+2, this creates a single RAID Set with 8 data stripes and 2 parity stripes, providing fault tolerance for up to 2 OST failures with 25% storage overhead.</dd> 
<dt><b>lfs setstripe --ec 8+2 -E -1 -c 8 /mnt/lustre/file1a</b></dt> 
<dd>This is equivalent to the previous example, demonstrating if only a single <b>--ec</b> option is specified, it applies to all components.</dd> 
<dt><b>lfs setstripe -E 1G -c 4 --ec 4+2 -E -1 -c 8 --ec 8+2 /mnt/lustre/file2</b></dt> 
<dd>This creates <b>file2</b> with a composite EC layout. The first component (0 to 1GiB) uses 4 data stripes with 2 parity stripes (4+2 EC), and the second component (1GiB to EOF) uses 8 data stripes with 2 parity stripes (8+2 EC). Each component has both data and parity mirrors.</dd> 
<dt><b>lfs setstripe -E 128M --ec 8+2 -E -1 -c 4 /mnt/lustre/file2a</b></dt> 
<dd>This creates <b>file2a</b> with a composite EC layout where a single <b>--ec 8+2</b> applies to all components. Both the first component (0 to 128MiB) and the second component (128MiB to EOF) will use 8+2 EC, demonstrating that one <b>--ec</b> option applies to all components in the parity mirror.</dd> 
<dt><b>lfs setstripe -E 128M --ec 4+2 -E 512M -E -1 --ec 8+2 /mnt/lustre/file2b</b></dt> 
<dd>This creates <b>file2b</b> with three components demonstrating multiple <b>--ec</b> options. The first component (0 to 128MiB) uses 4+2 EC. The second component (128MiB to 512MiB) also uses 4+2 EC (inherited from the first <b>--ec</b>). The third component (512MiB to EOF) uses 8+2 EC, as specified by the second <b>--ec</b> option.</dd> 
<dt><b>lfs setstripe -E -1 -c 16 --ec 8+2 /mnt/lustre/file3</b></dt> 
<dd>This creates <b>file3</b> with 16 data stripes divided into 2 independent RAID Sets. Each RAID Set contains 8 data stripes and 2 parity stripes (8+2), for a total of 4 parity stripes across both RAID Sets. Each RAID Set can tolerate up to 2 OST failures independently.</dd> 
<dt><b>lfs setstripe -E -1 -c 20 --ec 8+2 /mnt/lustre/file3a</b></dt> 
<dd>This creates <b>file3a</b> with 20 data stripes; this does not evenly divide into 8+2 RAID Sets. The stripes are automatically divided into multiple RAID Sets of optimal size: two 7+2 RAID Sets (14 data stripes, 4 parity stripes) and one 6+2 RAID Set (6 data stripes, 2 parity stripes). This maintains the requested level of redundancy while creating RAID Sets which are as close to the requested dimensions as possible.</dd> 
<dt><b>lfs setstripe -E -1 -c 256 --ec-expert 64+4 /mnt/lustre/file4</b></dt> 
<dd>This creates <b>file4</b> with an EC layout that exceeds the supported limits (32 data stripes, 4 parity stripes). The <b>--ec-expert</b> option allows the use of up to 255 data stripes and up to 15 parity stripes per RAID Set. With 256 data stripes and 64+4 EC, this creates four 64+4 RAID Sets, for a total of 16 parity stripes. This is intended for advanced users who understand the performance and reliability implications.</dd> 
<dt><b>lfs setstripe -N -E 128M -E -1 --ec 8+2 -N -E 256M -E -1 /mnt/lustre/file5</b></dt> 
<dd>This creates <b>file5</b> with two mirrors. The first mirror has two components with 8+2 EC applied to both. The second mirror has two components with no EC (plain RAID0). This demonstrates that <b>--ec</b> is per-mirror: the <b>--ec 8+2</b> only applies to the first mirror (between the first and second <b>-N</b>), and does not affect the second mirror.</dd> 
<dt><b>lfs setstripe -E -1 -c 8 --ec 8+2 /mnt/lustre/dir1</b></dt> 
<dd>This sets the default EC layout on <b>dir1</b> so that new files created in this directory will automatically use an 8+2 EC layout with 8 data stripes and 2 parity stripes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lctl</b>(1), <b>lfs</b>(1), <b>lfs-migrate</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-split</b>(1), <b>lustre</b>(7) <b><a href="/docs/linux/man/8-setcap/">setcap</a></b>(8)</p>
