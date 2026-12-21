---
title: "FS_IOC_GETFSMAP(2)"
name: "fs_ioc_getfsmap"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fs_ioc_getfsmap/"
description: "ioctl_fsmap, FS_IOC_GETFSMAP – retrieve the physical layout of the filesystem"
---

<p>ioctl_fsmap, FS_IOC_GETFSMAP – retrieve the physical layout of the filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fsmap.h&gt;  /* Definition of FS_IOC_GETFSMAP,
                             FM?_OF_*, and *FMR_OWN_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FS_IOC_GETFSMAP, struct fsmap_head * arg);</code></pre><h2>DESCRIPTION</h2>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation retrieves physical extent mappings for a filesystem. This information can be used to discover which files are mapped to a physical block, examine free space, or find known bad blocks, among other things.</p>
<p>The sole argument to this operation should be a pointer to a single <i>struct fsmap_head</i>:</p>

<pre>struct fsmap {
    __u32 fmr_device;      /* Device ID */
    __u32 fmr_flags;       /* Mapping flags */
    __u64 fmr_physical;    /* Device offset of segment */
    __u64 fmr_owner;       /* Owner ID */
    __u64 fmr_offset;      /* File offset of segment */
    __u64 fmr_length;      /* Length of segment */
    __u64 fmr_reserved[3]; /* Must be zero */
};
struct fsmap_head {
    __u32 fmh_iflags;       /* Control flags */
    __u32 fmh_oflags;       /* Output flags */
    __u32 fmh_count;        /* # of entries in array including input */
    __u32 fmh_entries;      /* # of entries filled in (output) */
    __u64 fmh_reserved[6];  /* Must be zero */
    struct fsmap fmh_keys[2];  /* Low and high keys for
                                  the mapping search */
    struct fsmap fmh_recs[];   /* Returned records */
};
</pre><p>The two <i>fmh_keys</i> array elements specify the lowest and highest reverse-mapping key for which the application would like physical mapping information. A reverse mapping key consists of the tuple (device, block, owner, offset). The owner and offset fields are part of the key because some filesystems support sharing physical blocks between multiple files and therefore may return multiple mappings for a given physical block.</p>
<p>Filesystem mappings are copied into the <i>fmh_recs</i> array, which immediately follows the header data.</p> <h3>Fields of struct fsmap_head</h3>
<p>The <i>fmh_iflags</i> field is a bit mask passed to the kernel to alter the output. No flags are currently defined, so the caller must set this value to zero.</p>
<p>The <i>fmh_oflags</i> field is a bit mask of flags set by the kernel concerning the returned mappings. If <b>FMH_OF_DEV_T</b> is set, then the <i>fmr_device</i> field represents a <i>dev_t</i> structure containing the major and minor numbers of the block device.</p>
<p>The <i>fmh_count</i> field contains the number of elements in the array being passed to the kernel. If this value is 0, <i>fmh_entries</i> will be set to the number of records that would have been returned had the array been large enough; no mapping information will be returned.</p>
<p>The <i>fmh_entries</i> field contains the number of elements in the <i>fmh_recs</i> array that contain useful information.</p>
<p>The <i>fmh_reserved</i> fields must be set to zero.</p> <h3>Keys</h3>
<p>The two key records in <i>fsmap_head.fmh_keys</i> specify the lowest and highest extent records in the keyspace that the caller wants returned. A filesystem that can share blocks between files likely requires the tuple (<i>device</i>, <i>physical</i>, <i>owner</i>, <i>offset</i>, <i>flags</i>) to uniquely index any filesystem mapping record. Classic non-sharing filesystems might be able to identify any record with only (<i>device</i>, <i>physical</i>, <i>flags</i>). For example, if the low key is set to (8:0, 36864, 0, 0, 0), the filesystem will only return records for extents starting at or above 36 KiB on disk. If the high key is set to (8:0, 1048576, 0, 0, 0), only records below 1 MiB will be returned. The format of <i>fmr_device</i> in the keys must match the format of the same field in the output records, as defined below. By convention, the field <i>fsmap_head.fmh_keys[0]</i> must contain the low key and <i>fsmap_head.fmh_keys[1]</i> must contain the high key for the operation.</p>
<p>For convenience, if <i>fmr_length</i> is set in the low key, it will be added to <i>fmr_block</i> or <i>fmr_offset</i> as appropriate. The caller can take advantage of this subtlety to set up subsequent calls by copying <i>fsmap_head.fmh_recs[fsmap_head.fmh_entries - 1]</i> into the low key. The function <i>fsmap_advance</i> (defined in <i>linux/fsmap.h</i>) provides this functionality.</p> <h3>Fields of struct fsmap</h3>
<p>The <i>fmr_device</i> field uniquely identifies the underlying storage device. If the <b>FMH_OF_DEV_T</b> flag is set in the header's <i>fmh_oflags</i> field, this field contains a <i>dev_t</i> from which major and minor numbers can be extracted. If the flag is not set, this field contains a value that must be unique for each unique storage device.</p>
<p>The <i>fmr_physical</i> field contains the disk address of the extent in bytes.</p>
<p>The <i>fmr_owner</i> field contains the owner of the extent. This is an inode number unless <b>FMR_OF_SPECIAL_OWNER</b> is set in the <i>fmr_flags</i> field, in which case the value is determined by the filesystem. See the section below about owner values for more details.</p>
<p>The <i>fmr_offset</i> field contains the logical address in the mapping record in bytes. This field has no meaning if the <b>FMR_OF_SPECIAL_OWNER</b> or <b>FMR_OF_EXTENT_MAP</b> flags are set in <i>fmr_flags</i>.</p>
<p>The <i>fmr_length</i> field contains the length of the extent in bytes.</p>
<p>The <i>fmr_flags</i> field is a bit mask of extent state flags. The bits are:</p> <dl> 
<dt><b>FMR_OF_PREALLOC</b></dt> 
<dd>The extent is allocated but not yet written.</dd> 
<dt><b>FMR_OF_ATTR_FORK</b></dt> 
<dd>This extent contains extended attribute data.</dd> 
<dt><b>FMR_OF_EXTENT_MAP</b></dt> 
<dd>This extent contains extent map information for the owner.</dd> 
<dt><b>FMR_OF_SHARED</b></dt> 
<dd>Parts of this extent may be shared.</dd> 
<dt><b>FMR_OF_SPECIAL_OWNER</b></dt> 
<dd>The <i>fmr_owner</i> field contains a special value instead of an inode number.</dd> 
<dt><b>FMR_OF_LAST</b></dt> 
<dd>This is the last record in the data set.</dd>
</dl> <p>The <i>fmr_reserved</i> field will be set to zero.</p> <h3>Owner values</h3>
<p>Generally, the value of the <i>fmr_owner</i> field for non-metadata extents should be an inode number. However, filesystems are under no obligation to report inode numbers; they may instead report <b>FMR_OWN_UNKNOWN</b> if the inode number cannot easily be retrieved, if the caller lacks sufficient privilege, if the filesystem does not support stable inode numbers, or for any other reason. If a filesystem wishes to condition the reporting of inode numbers based on process capabilities, it is strongly urged that the <b>CAP_SYS_ADMIN</b> capability be used for this purpose.</p>
<dl> 
<dt>The following special owner values are generic to all filesystems:</dt> 
<dd></dd>
</dl> <dl> 
<dt><b>FMR_OWN_FREE</b></dt> 
<dd>Free space.</dd> 
<dt><b>FMR_OWN_UNKNOWN</b></dt> 
<dd>This extent is in use but its owner is not known or not easily retrieved.</dd> 
<dt><b>FMR_OWN_METADATA</b></dt> 
<dd>This extent is filesystem metadata.</dd>
</dl> <p>XFS can return the following special owner values:</p> <dl> 
<dt><b>XFS_FMR_OWN_FREE</b></dt> 
<dd>Free space.</dd> 
<dt><b>XFS_FMR_OWN_UNKNOWN</b></dt> 
<dd>This extent is in use but its owner is not known or not easily retrieved.</dd> 
<dt><b>XFS_FMR_OWN_FS</b></dt> 
<dd>Static filesystem metadata which exists at a fixed address. These are the AG superblock, the AGF, the AGFL, and the AGI headers.</dd> 
<dt><b>XFS_FMR_OWN_LOG</b></dt> 
<dd>The filesystem journal.</dd> 
<dt><b>XFS_FMR_OWN_AG</b></dt> 
<dd>Allocation group metadata, such as the free space btrees and the reverse mapping btrees.</dd> 
<dt><b>XFS_FMR_OWN_INOBT</b></dt> 
<dd>The inode and free inode btrees.</dd> 
<dt><b>XFS_FMR_OWN_INODES</b></dt> 
<dd>Inode records.</dd> 
<dt><b>XFS_FMR_OWN_REFC</b></dt> 
<dd>Reference count information.</dd> 
<dt><b>XFS_FMR_OWN_COW</b></dt> 
<dd>This extent is being used to stage a copy-on-write.</dd> 
<dt><b>XFS_FMR_OWN_DEFECTIVE:</b></dt> 
<dd>This extent has been marked defective either by the filesystem or the underlying device.</dd>
</dl> <p>ext4 can return the following special owner values:</p> <dl> 
<dt><b>EXT4_FMR_OWN_FREE</b></dt> 
<dd>Free space.</dd> 
<dt><b>EXT4_FMR_OWN_UNKNOWN</b></dt> 
<dd>This extent is in use but its owner is not known or not easily retrieved.</dd> 
<dt><b>EXT4_FMR_OWN_FS</b></dt> 
<dd>Static filesystem metadata which exists at a fixed address. This is the superblock and the group descriptors.</dd> 
<dt><b>EXT4_FMR_OWN_LOG</b></dt> 
<dd>The filesystem journal.</dd> 
<dt><b>EXT4_FMR_OWN_INODES</b></dt> 
<dd>Inode records.</dd> 
<dt><b>EXT4_FMR_OWN_BLKBM</b></dt> 
<dd>Block bit map.</dd> 
<dt><b>EXT4_FMR_OWN_INOBM</b></dt> 
<dd>Inode bit map.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The error placed in <i>errno</i> can be one of, but is not limited to, the following:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not open for reading.</dd> 
<dt><b>EBADMSG</b></dt> 
<dd>The filesystem has detected a checksum error in the metadata.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The pointer passed in was not mapped to a valid memory address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The array is not long enough, the keys do not point to a valid part of the filesystem, the low key points to a higher point in the filesystem's physical storage address space than the high key, or a nonzero value was passed in one of the fields that must be zero.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to process the operation.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The filesystem does not support this operation.</dd> 
<dt><b>EUCLEAN</b></dt> 
<dd>The filesystem metadata is corrupt and needs repair.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p>
<p>Not all filesystems support it.</p> <h2>HISTORY</h2>
<p>Linux 4.12.</p> <h2>EXAMPLES</h2>
<p>See <i>io/fsmap.c</i> in the <i>xfsprogs</i> distribution for a sample program.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
