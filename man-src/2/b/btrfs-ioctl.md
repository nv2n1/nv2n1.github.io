---
title: "btrfs-ioctl(2)"
name: "btrfs-ioctl"
section: "2"
letter: "b"
url: "/docs/linux/man/2-btrfs-ioctl/"
description: "btrfs-ioctl – documentation for the ioctl interface to btrfs"
---

<p>btrfs-ioctl – documentation about btrfs ioctls</p> <h2>NAME</h2>
<p>btrfs-ioctl - documentation for the ioctl interface to btrfs</p> <h2>DESCRIPTION</h2>
<p>The ioctl() system call is a way how to request custom actions performed on a filesystem beyond the standard interfaces (like syscalls). An ioctl is specified by a number and an associated data structure that implement a feature, usually not available in other filesystems. The number of ioctls grows over time and in some cases get promoted to a VFS-level ioctl once other filesystems adopt the functionality. Backward compatibility is maintained and a formerly private ioctl number could become available on the VFS level.</p> <h2>OVERVIEW</h2>
<p>The ioctls are defined by a number and associated with a data structure that contains further information. All ioctls use file descriptor (<i>fd</i>) as a reference point, it could be the filesystem or a directory inside the filesystem.</p>
<p>An ioctl can be used in the following schematic way:</p> 
<pre>struct btrfs_ioctl_args args;
memset(&amp;args, 0, sizeof(args));
args.key = value;
ret = ioctl(fd, BTRFS_IOC_NUMBER, &amp;args);
</pre>
<p>The <i>fd</i> is the entry point to the filesystem and for most ioctls it does not matter which directory is that. A distinction between files and directories sometimes matter, when it matters it's explicitly mentioned. The <i>args</i> is the associated data structure for the request. It's strongly recommended to initialize the whole structure to zeros as this is future-proof when the ioctl gets further extensions. Not doing that could lead to mismatch of old userspace and new kernel versions, or vice versa. The <i>BTRFS_IOC_NUMBER</i> is says which operation should be done on the given arguments. Some ioctls take a specific data structure, some of them share a common one, no argument structure ioctls exist too. The data passed to an ioctl can be input, output or both.</p>
<p>The library <i>libbtrfsutil</i> wraps a few ioctls for convenience. Using raw ioctls is not discouraged but may be cumbersome though it does not need additional library dependency. Backward compatibility is guaranteed and incompatible changes usually lead to a new version of the ioctl. Enhancements of existing ioctls can happen and depend on additional flags to be set. Zeroed unused space is commonly understood as a mechanism to communicate the compatibility between kernel and userspace and thus <i>zeroing is really important</i>. In exceptional cases this is not enough and further flags need to be passed to distinguish between zero as implicit unused initialization and a valid zero value. Such cases are documented.</p>
<p>File descriptors of regular files are obtained by <b>int fd = open()</b>, directories opened as <b>DIR *dir = opendir()</b> can be converted to the corresponding file descriptor by <b>fd = dirfd(dir)</b>.</p> <h2>LIST OF IOCTLS</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Description</td> <td>Data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SNAP_CREATE</td> <td style="border-right-style: solid;">(obsolete) create a snapshot of a subvolume</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEFRAG</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_RESIZE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SCAN_DEV</td> <td style="border-right-style: solid;">scan and register a given device path with filesystem module</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SYNC</td> <td style="border-right-style: solid;">Sync the filesystem, possibly process queued up work</td> <td>NULL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_CLONE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_ADD_DEV</td> <td style="border-right-style: solid;">add a device to the filesystem by path</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_RM_DEV</td> <td style="border-right-style: solid;">delete a device from the filesystem by path</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_BALANCE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_CLONE_RANGE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SUBVOL_CREATE</td> <td style="border-right-style: solid;">(obsolete) create a subvolume</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SNAP_DESTROY</td> <td style="border-right-style: solid;">(obsolete) delete a subvolume</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEFRAG_RANGE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_TREE_SEARCH</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_TREE_SEARCH_V2</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_INO_LOOKUP</td> <td style="border-right-style: solid;">resolve inode number to path, or lookup containing subvolume id</td> <td>struct btrfs_ioctl_ino_lookup_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEFAULT_SUBVOL</td> <td style="border-right-style: solid;">set the default subvolume id</td> <td>uint64_t</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SPACE_INFO</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_START_SYNC</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_WAIT_SYNC</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SNAP_CREATE_V2</td> <td style="border-right-style: solid;">create a snapshot of a subvolume</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SUBVOL_CREATE_V2</td> <td style="border-right-style: solid;">create a subvolume</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SUBVOL_GETFLAGS</td> <td style="border-right-style: solid;">get flags of a subvolume</td> <td>uint64_t</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SUBVOL_SETFLAGS</td> <td style="border-right-style: solid;">set flags of a subvolume</td> <td>uint64_t</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SCRUB</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SCRUB_CANCEL</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SCRUB_PROGRESS</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEV_INFO</td> <td style="border-right-style: solid;">get information about a device (UUIDs, used size, total size)</td> <td>struct btrfs_ioctl_dev_info_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_FS_INFO</td> <td style="border-right-style: solid;">get information about filesystem (device count, fsid, ...)</td> <td>struct btrfs_ioctl_fs_info_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_BALANCE_V2</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_BALANCE_CTL</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_BALANCE_PROGRESS</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_INO_PATHS</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_LOGICAL_INO</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SET_RECEIVED_SUBVOL</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SEND</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEVICES_READY</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QUOTA_CTL</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QGROUP_ASSIGN</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QGROUP_CREATE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QGROUP_LIMIT</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QUOTA_RESCAN</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QUOTA_RESCAN_STATUS</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_QUOTA_RESCAN_WAIT</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_FSLABEL</td> <td style="border-right-style: solid;">read filesystem label</td> <td>char buffer[BTRFS_LABEL_SIZE]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SET_FSLABEL</td> <td style="border-right-style: solid;">set the filesystem label</td> <td>char buffer[BTRFS_LABEL_SIZE]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_DEV_STATS</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_DEV_REPLACE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_FILE_EXTENT_SAME</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_FEATURES</td> <td style="border-right-style: solid;">get features set on the filesystem</td> <td>struct btrfs_ioctl_feature_flags</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SET_FEATURES</td> <td style="border-right-style: solid;">set features on the filesystem</td> <td>struct btrfs_ioctl_feature_flags</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_SUPPORTED_FEATURES</td> <td style="border-right-style: solid;">get available filesystem feature sets</td> <td>struct btrfs_ioctl_feature_flags[3]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_RM_DEV_V2</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_LOGICAL_INO_V2</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_SUBVOL_INFO</td> <td style="border-right-style: solid;">get information about a subvolume</td> <td>struct btrfs_ioctl_get_subvol_info_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_GET_SUBVOL_ROOTREF</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_INO_LOOKUP_USER</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SNAP_DESTROY_V2</td> <td style="border-right-style: solid;">destroy a (snapshot or regular) subvolume</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_ENCODED_READ</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_ENCODED_WRITE</td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SUBVOL_SYNC_WAIT</td> <td style="border-right-style: solid;">Wait until a deleted subvolume is cleaned or query the state.</td> <td>struct btrfs_ioctl_subvol_wait</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_IOC_SHUTDOWN</td> <td style="border-right-style: solid;">Force filesystem IO shutdown and turn it read-only.</td> <td>uint64_t</td> </tr> <tr> <td style="border-right-style: solid;">BTRFS_IOC_GET_CSUMS</td> <td style="border-right-style: solid;">read raw checksums from file range</td> <td></td> </tr>
</table> <h2>DATA STRUCTURES AND DEFINITIONS</h2> 
<pre>struct btrfs_ioctl_vol_args {
        __s64 fd;
        char name[BTRFS_PATH_NAME_MAX + 1];
};
</pre>

<pre>#define BTRFS_SUBVOL_RDONLY                  (1ULL &lt;&lt; 1)
#define BTRFS_SUBVOL_QGROUP_INHERIT          (1ULL &lt;&lt; 2)
#define BTRFS_DEVICE_SPEC_BY_ID              (1ULL &lt;&lt; 3)
#define BTRFS_SUBVOL_SPEC_BY_ID              (1ULL &lt;&lt; 4)
struct btrfs_ioctl_vol_args_v2 {
        __s64 fd;
        __u64 transid;
        __u64 flags;
        union {
                struct {
                        __u64 size;
                        struct btrfs_qgroup_inherit __user *qgroup_inherit;
                };
                __u64 unused[4];
        };
        union {
                char name[BTRFS_SUBVOL_NAME_MAX + 1];
                __u64 devid;
                __u64 subvolid;
        };
};
</pre>

<pre>#define BTRFS_FEATURE_COMPAT_RO_FREE_SPACE_TREE         (1ULL &lt;&lt; 0)
/*
 * Older kernels (&lt; 4.9) on big-endian systems produced broken free space tree
 * bitmaps, and btrfs-progs also used to corrupt the free space tree (versions
 * &lt; 4.7.3).  If this bit is clear, then the free space tree cannot be trusted.
 * btrfs-progs can also intentionally clear this bit to ask the kernel to
 * rebuild the free space tree, however this might not work on older kernels
 * that do not know about this bit. If not sure, clear the cache manually on
 * first mount when booting older kernel versions.
 */
#define BTRFS_FEATURE_COMPAT_RO_FREE_SPACE_TREE_VALID   (1ULL &lt;&lt; 1)
#define BTRFS_FEATURE_COMPAT_RO_VERITY                  (1ULL &lt;&lt; 2)
#define BTRFS_FEATURE_COMPAT_RO_BLOCK_GROUP_TREE        (1ULL &lt;&lt; 3)
#define BTRFS_FEATURE_INCOMPAT_MIXED_BACKREF            (1ULL &lt;&lt; 0)
#define BTRFS_FEATURE_INCOMPAT_DEFAULT_SUBVOL           (1ULL &lt;&lt; 1)
#define BTRFS_FEATURE_INCOMPAT_MIXED_GROUPS             (1ULL &lt;&lt; 2)
#define BTRFS_FEATURE_INCOMPAT_COMPRESS_LZO             (1ULL &lt;&lt; 3)
#define BTRFS_FEATURE_INCOMPAT_COMPRESS_ZSTD            (1ULL &lt;&lt; 4)
#define BTRFS_FEATURE_INCOMPAT_BIG_METADATA             (1ULL &lt;&lt; 5)
#define BTRFS_FEATURE_INCOMPAT_EXTENDED_IREF            (1ULL &lt;&lt; 6)
#define BTRFS_FEATURE_INCOMPAT_RAID56                   (1ULL &lt;&lt; 7)
#define BTRFS_FEATURE_INCOMPAT_SKINNY_METADATA          (1ULL &lt;&lt; 8)
#define BTRFS_FEATURE_INCOMPAT_NO_HOLES                 (1ULL &lt;&lt; 9)
#define BTRFS_FEATURE_INCOMPAT_METADATA_UUID            (1ULL &lt;&lt; 10)
#define BTRFS_FEATURE_INCOMPAT_RAID1C34                 (1ULL &lt;&lt; 11)
#define BTRFS_FEATURE_INCOMPAT_ZONED                    (1ULL &lt;&lt; 12)
#define BTRFS_FEATURE_INCOMPAT_EXTENT_TREE_V2           (1ULL &lt;&lt; 13)
#define BTRFS_FEATURE_INCOMPAT_RAID_STRIPE_TREE         (1ULL &lt;&lt; 14)
#define BTRFS_FEATURE_INCOMPAT_SIMPLE_QUOTA             (1ULL &lt;&lt; 16)
struct btrfs_ioctl_feature_flags {
        __u64 compat_flags;
        __u64 compat_ro_flags;
        __u64 incompat_flags;
};
</pre>

<pre>struct btrfs_ioctl_get_subvol_info_args {
        /* Id of this subvolume */
        __u64 treeid;
        /* Name of this subvolume, used to get the real name at mount point */
        char name[BTRFS_VOL_NAME_MAX + 1];
        /*
         * Id of the subvolume which contains this subvolume.
         * Zero for top-level subvolume or a deleted subvolume.
         */
        __u64 parent_id;
        /*
         * Inode number of the directory which contains this subvolume.
         * Zero for top-level subvolume or a deleted subvolume
         */
        __u64 dirid;
        /* Latest transaction id of this subvolume */
        __u64 generation;
        /* Flags of this subvolume */
        __u64 flags;
        /* UUID of this subvolume */
        __u8 uuid[BTRFS_UUID_SIZE];
        /*
         * UUID of the subvolume of which this subvolume is a snapshot.
         * All zero for a non-snapshot subvolume.
         */
        __u8 parent_uuid[BTRFS_UUID_SIZE];
        /*
         * UUID of the subvolume from which this subvolume was received.
         * All zero for non-received subvolume.
         */
        __u8 received_uuid[BTRFS_UUID_SIZE];
        /* Transaction id indicating when change/create/send/receive happened */
        __u64 ctransid;
        __u64 otransid;
        __u64 stransid;
        __u64 rtransid;
        /* Time corresponding to c/o/s/rtransid */
        struct btrfs_ioctl_timespec ctime;
        struct btrfs_ioctl_timespec otime;
        struct btrfs_ioctl_timespec stime;
        struct btrfs_ioctl_timespec rtime;
        /* Must be zero */
        __u64 reserved[8];
};
</pre>

<pre>#define BTRFS_QGROUP_INHERIT_SET_LIMITS         (1ULL &lt;&lt; 0)
struct btrfs_qgroup_inherit {
        __u64 flags;
        __u64 num_qgroups;
        __u64 num_ref_copies;
        __u64 num_excl_copies;
        struct btrfs_qgroup_limit lim;
        __u64 qgroups[];
};
</pre>

<pre>#define BTRFS_QGROUP_LIMIT_MAX_RFER             (1ULL &lt;&lt; 0)
#define BTRFS_QGROUP_LIMIT_MAX_EXCL             (1ULL &lt;&lt; 1)
#define BTRFS_QGROUP_LIMIT_RSV_RFER             (1ULL &lt;&lt; 2)
#define BTRFS_QGROUP_LIMIT_RSV_EXCL             (1ULL &lt;&lt; 3)
#define BTRFS_QGROUP_LIMIT_RFER_CMPR            (1ULL &lt;&lt; 4)
#define BTRFS_QGROUP_LIMIT_EXCL_CMPR            (1ULL &lt;&lt; 5)
struct btrfs_qgroup_limit {
        __u64 flags;
        __u64 max_rfer;
        __u64 max_excl;
        __u64 rsv_rfer;
        __u64 rsv_excl;
};
</pre>

<pre>struct btrfs_ioctl_dev_info_args {
     __u64 devid;                            /* in/out */
     __u8 uuid[BTRFS_UUID_SIZE];             /* in/out */
     __u64 bytes_used;                       /* out */
     __u64 total_bytes;                      /* out */
     /*
      * Optional, out.
      *
      * Showing the fsid of the device, allowing user space to check if this
      * device is a seeding one.
      *
      * Introduced in v6.3, thus user space still needs to check if kernel
      * changed this value.  Older kernel will not touch the values here.
      */
     __u8 fsid[BTRFS_UUID_SIZE];
     __u64 unused[377];                      /* pad to 4k */
     __u8 path[BTRFS_DEVICE_PATH_NAME_MAX];  /* out */
};
</pre>

<pre>/* Request information about checksum type and size */
#define BTRFS_FS_INFO_FLAG_CSUM_INFO                    (1U &lt;&lt; 0)
/* Request information about filesystem generation */
#define BTRFS_FS_INFO_FLAG_GENERATION                   (1U &lt;&lt; 1)
/* Request information about filesystem metadata UUID */
#define BTRFS_FS_INFO_FLAG_METADATA_UUID                (1U &lt;&lt; 2)
struct btrfs_ioctl_fs_info_args {
        __u64 max_id;                           /* out */
        __u64 num_devices;                      /* out */
        __u8 fsid[BTRFS_FSID_SIZE];             /* out */
        __u32 nodesize;                         /* out */
        __u32 sectorsize;                       /* out */
        __u32 clone_alignment;                  /* out */
        /* See BTRFS_FS_INFO_FLAG_* */
        __u16 csum_type;                        /* out */
        __u16 csum_size;                        /* out */
        __u64 flags;                            /* in/out */
        __u64 generation;                       /* out */
        __u8 metadata_uuid[BTRFS_FSID_SIZE];    /* out */
        __u8 reserved[944];                     /* pad to 1k */
};
</pre>

<pre>#define BTRFS_INO_LOOKUP_PATH_MAX               4080
struct btrfs_ioctl_ino_lookup_args {
        __u64 treeid;
        __u64 objectid;
        char name[BTRFS_INO_LOOKUP_PATH_MAX];
};
</pre>

<pre>/* Specify the subvolid. */
#define BTRFS_SUBVOL_SYNC_WAIT_FOR_ONE         (0)
/* Wait for all currently queued. */
#define BTRFS_SUBVOL_SYNC_WAIT_FOR_QUEUED      (1)
/* Count number of queued subvolumes. */
#define BTRFS_SUBVOL_SYNC_COUNT                (2)
/*
 * Read which is the first in the queue (to be cleaned or being cleaned already),
 * or 0 if the queue is empty.
 */
#define BTRFS_SUBVOL_SYNC_PEEK_FIRST           (3)
/* Read the last subvolid in the queue, or 0 if the queue is empty. */
#define BTRFS_SUBVOL_SYNC_PEEK_LAST            (4)
struct btrfs_ioctl_subvol_wait {
       __u64 subvolid;
       __u32 mode;
       __u32 count;
};
</pre>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant name</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_UUID_SIZE</td> <td>16</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_FSID_SIZE</td> <td>16</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_SUBVOL_NAME_MAX</td> <td>4039</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_PATH_NAME_MAX</td> <td>4087</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_VOL_NAME_MAX</td> <td>255</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BTRFS_LABEL_SIZE</td> <td>256</td> </tr> <tr> <td style="border-right-style: solid;">BTRFS_FIRST_FREE_OBJECTID</td> <td>256</td> </tr>
</table> <h2>DETAILED DESCRIPTION</h2> <h3>BTRFS_IOC_SNAP_CREATE</h3>
<p><b>Note:</b></p> <p>obsoleted by BTRFS_IOC_SNAP_CREATE_V2</p><p><i>(since: 3.0, obsoleted: 4.0)</i> Create a snapshot of a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the parent directory of the new subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>file descriptor of any directory inside the subvolume to snapshot, must be on the same filesystem</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>name of the subvolume, although the buffer can be almost 4KiB, the file size is limited by Linux VFS to 255 characters and must not contain a slash ('/')</td> </tr>
</table> <h3>BTRFS_IOC_SCAN_DEV</h3>
<p>Scan and register a given device in the filesystem module, which can be later used for automatic device and filesystem association at mount time. This operates on the control device, not files from a mounted filesystem. Can be safely called repeatedly with same device path.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the control device <b>/dev/btrfs-control</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>full path of the device</td> </tr>
</table> <h3>BTRFS_IOC_SYNC</h3>
<p>Sync the filesystem data as would <b>sync()</b> syscall do, additionally wake up the internal transaction thread that may trigger actions like subvolume cleaning or queued defragmentation.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file or directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>NULL</td> </tr>
</table> <h3>BTRFS_IOC_ADD_DEV</h3>
<p>Add a given block device to the filesystem. Unlike the command <b>btrfs device add</b> there's are no safety checks (like existence of another filesystem on the device), device preparation (like TRIM or zone reset), so use it with care.</p>
<p>This is a filesystem-exclusive operation and it will fail if there's another one already running, with one exception, when there's a paused balance.</p>
<p>Required permissions: CAP_SYS_ADMIN</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file or directory in the filesystem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>full path of the block device to be added</td> </tr>
</table> <h3>BTRFS_IOC_RM_DEV</h3>
<p>Remove a device from the filesystem specified by it's path, or cancel a running device deletion by special path <b>cancel</b>.</p>
<p>This is a filesystem-exclusive operation and it will fail if there's another one already running.</p>
<p>Required permissions: CAP_SYS_ADMIN</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file or directory in the filesystem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>full path of the block device to be deleted or string <i>&quot;cancel&quot;</i></td> </tr>
</table> <h3>BTRFS_IOC_SUBVOL_CREATE</h3>
<p><b>Note:</b></p> <p>obsoleted by BTRFS_IOC_SUBVOL_CREATE_V2</p><p><i>(since: 3.0, obsoleted: 4.0)</i> Create a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the parent directory of the new subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>name of the subvolume, although the buffer can be almost 4KiB, the file size is limited by Linux VFS to 255 characters and must not contain a slash ('/')</td> </tr>
</table> <h3>BTRFS_IOC_SNAP_DESTROY</h3>
<p><b>Note:</b></p> <p>obsoleted by BTRFS_IOC_SNAP_DESTROY_V2</p><p><i>(since: 2.6.33, obsoleted: 5.7)</i> Delete a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the parent directory of the new subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>name of the subvolume, although the buffer can be almost 4KiB, the file size is limited by Linux VFS to 255 characters and must not contain a slash ('/')</td> </tr>
</table> <h3>BTRFS_IOC_INO_LOOKUP</h3>
<p>Resolve inode number to a path (requires CAP_SYS_ADMIN), or read a containing subvolume id of the given file (unrestricted, special case). The size of the path name buffer is shorter than <i>PATH_MAX</i> (4096), it's possible that the path is trimmed due to that. Also implemented by btrfs inspect-internal rootid &lt;#man-inspect-rootid&gt;.</p>
<p>The general case needs CAP_SYS_ADMIN and can resolve any file to its path. The special case for reading the containing subvolume is not restricted:</p> 
<pre>struct btrfs_ioctl_ino_lookup_args args;
fd = open(&quot;file&quot;, ...);
args.treeid = 0;
args.objectid = BTRFS_FIRST_FREE_OBJECTID;
ioctl(fd, BTRFS_IOC_INO_LOOKUP, &amp;args);
/* args.treeid now contains the subvolume id */
</pre>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the file or directory to lookup the subvolumeid</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_ino_lookup_args</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.treeid</td> <td>subvolume id against which the path should be resolved (needs CAP_SYS_ADMIN), or 0 so the subvolume containing <i>fd</i> will be used</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.objectid</td> <td>inode number to lookup, <i>INODE_REF_KEY</i> with that key.objectid, or BTRFS_FIRST_FREE_OBJECTID as special case to read only the tree id and clear the <i>args.name</i> buffer</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>path relative to the toplevel subvolume, or empty string</td> </tr>
</table> <h3>BTRFS_IOC_DEFAULT_SUBVOL</h3>
<p>Set the given subvolume id as the default one when mounting the filesystem without <i>subvol=path</i> or <i>subvolid=id</i> options.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the directory inside which to create the new snapshot</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>numeric value of subvolume to become default (uint64_t)</td> </tr>
</table> <h3>BTRFS_IOC_SNAP_CREATE_V2</h3>
<p>Create a snapshot of a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the directory inside which to create the new snapshot</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>file descriptor of any directory inside the subvolume to snapshot, must be on the filesystem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.transid</td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.flags</td> <td>any subset of <i>BTRFS_SUBVOL_RDONLY</i> to make the new snapshot read-only, or <i>BTRFS_SUBVOL_QGROUP_INHERIT</i> to apply the <i>qgroup_inherit</i> field</td> </tr> <tr> <td style="border-right-style: solid;">args.name</td> <td>the name, under the ioctl fd, for the new subvolume</td> </tr>
</table> <h3>BTRFS_IOC_SUBVOL_CREATE_V2</h3>
<p><i>(since: 3.6)</i> Create a subvolume, qgroup inheritance and limits can be specified.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the parent directory of the new subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.transid</td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.flags</td> <td>flags to set on the subvolume, <b>BTRFS_SUBVOL_RDONLY</b> for readonly, <b>BTRFS_SUBVOL_QGROUP_INHERIT</b> if the qgroup related fields should be processed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.size</td> <td>number of entries in <b>args.qgroup_inherit</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.qgroup_inherit</td> <td>inherit the given qgroups (struct btrfs_qgroup_inherit) and limits (struct btrfs_qgroup_limit)</td> </tr> <tr> <td style="border-right-style: solid;">name</td> <td>name of the subvolume, although the buffer can be almost 4KiB, the file size is limited by Linux VFS to 255 characters and must not contain a slash ('/')</td> </tr>
</table> <h3>BTRFS_IOC_SUBVOL_GETFLAGS</h3>
<p>Read the flags of a subvolume. The returned flags are either 0 or <i>BTRFS_SUBVOL_RDONLY</i>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to examine</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>uint64_t</td> </tr>
</table> <h3>BTRFS_IOC_SUBVOL_SETFLAGS</h3>
<p>Change the flags of a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to modify</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>uint64_t, either 0 or <i>BTRFS_SUBVOL_RDONLY</i></td> </tr>
</table> <h3>BTRFS_IOC_GET_FSLABEL</h3>
<p>Read the label of the filesystem into a given buffer. Alternatively it can be read from <b>/sys/fs/btrfs/FSID/label</b> though it requires to know the FSID of the filesystem.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file/directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>char buffer[BTRFS_LABEL_SIZE]</td> </tr>
</table> <h3>BTRFS_IOC_SET_FSLABEL</h3>
<p>Set the label of filesystem from given buffer. The maximum length also accounts for terminating NUL character. Alternatively it can be also set by writing to <b>/sys/fs/btrfs/FSID/label</b> though it requires to know the FSID of the filesystem (and an explicit commit before the change is permanent).</p>
<p>Required permissions: CAP_SYS_ADMIN</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file/directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>char buffer[BTRFS_LABEL_SIZE]</td> </tr>
</table> <h3>BTRFS_IOC_DEV_INFO</h3>
<p>Read some basic information about a device, requested by the <i>devid</i> or <i>device UUID</i>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file/directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_dev_info_args</td> </tr>
</table> <h3>BTRFS_IOC_FS_INFO</h3>
<p>Read internal information about the filesystem. The data can be exchanged both ways and part of the structure could be optionally filled. The reserved bytes can be used to get new kind of information in the future, always depending on the flags set.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file/directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_fs_info_args</td> </tr>
</table> <h3>BTRFS_IOC_GET_FEATURES</h3>
<p>Get the actually set feature bits on the filesystem (the bits are stored in the super block). There are three sets related to backward compatibility:</p> <ul> <li>incompat: not backward compatible, mount on older kernel will fail.</li> <li>compat_ro: backward compatible for read-only mount.</li> <li>compat: backward compatible with read-write support, only marked as as individual feature.</li>
</ul><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to examine</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_feature_flags</td> </tr>
</table>
<p>If a bit is set then there may be some data structures on the filesystem of the related feature, but not necessarily.</p>
<p>Some of the features are turned on automatically when used, e.g. compression or when a balance filter converts to yet unused block group profile. In some cases the feature can be turned on or off by <a href="/docs/linux/man/8-btrfstune/">btrfstune</a>(8) &lt;&gt;.</p> <h3>BTRFS_IOC_SET_FEATURES</h3>
<p>Set a feature bit on the filesystem if possible. Some features may require extensive changes, new data structures or conversion (like free-space-tree). Bits representing possible existence of data structures related to the feature can be set without actually creating anything, e.g. ZSTD compressed extents.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to examine</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_feature_flags</td> </tr>
</table> <h3>BTRFS_IOC_GET_SUPPORTED_FEATURES</h3>
<p>Get feature sets supported by the kernel module, in three groups:</p> <ul> <li>supported: (index 0) all supported compat/compat_ro/incompat features</li> <li>safe to set: (index 1) features that can be enabled on a mounted filesystem</li> <li>safe to clear: (index 2) features that can be disabled on a mounted filesystem</li>
</ul><p>The features are also listed in <b>/sys/fs/btrfs/features</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to examine</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_feature_flags[3]</td> </tr>
</table> <h3>BTRFS_IOC_GET_SUBVOL_INFO</h3>
<p>Get information about a subvolume.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of the subvolume to examine</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_get_subvol_info_args</td> </tr>
</table> <h3>BTRFS_IOC_SNAP_DESTROY_V2</h3>
<p>Destroy a subvolume, which may or may not be a snapshot.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>if <i>flags</i> does not include <i>BTRFS_SUBVOL_SPEC_BY_ID</i>, or if executing in a non-root user namespace, file descriptor of the parent directory containing the subvolume to delete; otherwise, file descriptor of any directory on the same filesystem as the subvolume to delete, but not within the same subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_vol_args_v2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.fd</td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.transid</td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.flags</td> <td>0 if the <i>name</i> field identifies the subvolume by name in the specified directory, or <i>BTRFS_SUBVOL_SPEC_BY_ID</i> if the <i>subvolid</i> field specifies the ID of the subvolume</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.name</td> <td>only if <i>flags</i> does not contain <i>BTRFS_SUBVOL_SPEC_BY_ID</i>, the name (within the directory identified by <i>fd</i>) of the subvolume to delete</td> </tr> <tr> <td style="border-right-style: solid;">args.subvolid</td> <td>only if <i>flags</i> contains <i>BTRFS_SUBVOL_SPEC_BY_ID</i>, the subvolume ID of the subvolume to delete</td> </tr>
</table> <h3>BTRFS_IOC_SUBVOL_SYNC_WAIT</h3>
<p><i>(since: 6.13)</i> Wait until a deleted subvolume is cleaned or query the state.</p>
<p>There are several modes of operation, where the most common ones are to wait on a specific subvolume or all currently queued for cleaning. This is utilized e.g. in backup applications that delete subvolumes and wait until they're cleaned to check for remaining space.</p>
<p>The other modes are for flexibility, e.g. for monitoring or checkpoints in the queue of deleted subvolumes, again without the need to use SEARCH_TREE.</p>
<p>Notes:</p> <ul> <li>waiting is interruptible, the timeout is set to 1 second and is not configurable</li> <li>repeated calls to the ioctl see a different state, so this is inherently racy when using e.g. the count or peek next/last</li>
</ul><p>Use cases (definition of constants):</p> <ul> <li>a subvolume A was deleted, wait for cleaning (WAIT_FOR_ONE)</li> <li>a bunch of subvolumes were deleted, wait for all (WAIT_FOR_QUEUED or PEEK_LAST + WAIT_FOR_ONE)</li> <li>count how many are queued (not blocking), for monitoring purposes</li> <li>report progress (PEEK_NEXT), may miss some if cleaning is quick</li> <li>own waiting in user space (PEEK_LAST until it's 0)</li>
</ul><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file or directory in the filesystem</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl args</td> <td>struct btrfs_ioctl_subvol_wait</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.subvolid</td> <td>Depending on the mode, the numeric id of subvolume to wait for, or the one queried by <i>PEEK</i> modes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">args.mode</td> <td>mode of operation described above</td> </tr> <tr> <td style="border-right-style: solid;">args.count</td> <td>if <i>mode</i> is set to <i>COUNT</i> the number of subvolumes queued for cleaning</td> </tr>
</table> <h3>BTRFS_IOC_SHUTDOWN</h3>
<p><i>(since 7.1)</i> Force filesystem IO shutdown and turn it read-only.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ioctl fd</td> <td>file descriptor of any file or directory in the filesystem</td> </tr> <tr> <td style="border-right-style: solid;">ioctl args</td> <td>uint64_t, mode described below</td> </tr>
</table>
<p>The argument is an int with modes affecting flushing of pending writes:</p> <ul> <li><i>BTRFS_SHUTDOWN_FLAGS_DEFAULT</i> (0x0) - choose default (<i>LOGFLUSH</i> mode)</li> <li><i>BTRFS_SHUTDOWN_FLAGS_LOGFLUSH</i> (0x1) - flush everything, the filesystem is frozen, shut down and thawn</li> <li><i>BTRFS_SHUTDOWN_FLAGS_NOLOGFLUSH</i> (0x2) - shut down the filesystem right away</li>
</ul><p>Additionally the <i>fserror</i> reporting facility is used to notify about the event.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) &lt;https://man7.org/linux/man-pages/man2/ioctl.2.html&gt;</p>
