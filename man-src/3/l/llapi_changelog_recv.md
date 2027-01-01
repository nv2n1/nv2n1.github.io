---
title: "llapi_changelog_recv(3)"
name: "llapi_changelog_recv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_changelog_recv/"
description: "llapi_changelog_recv, llapi_changelog_free – Read and free a changelog records"
---

<p>llapi_changelog_recv, llapi_changelog_free – Read and free a changelog records</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_changelog_recv(void *priv, struct changelog_rec **rech);
int llapi_changelog_free(struct changelog_rec **rech);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_changelog_recv()</b> allocates and reads the next changelog record <i>rech</i> from the changelog reader instance <i>priv</i>.</p>
<p>The function <b>llapi_changelog_free()</b> releases the allocated record <i>rech</i>.</p> <h2>NOTES</h2>
<p>If <b>llapi_changelog_start()</b> initializes <i>priv</i> with CHANGELOG_FLAG_FOLLOW flag, <b>llapi_changelog_recv()</b> can block waiting for new records.</p> <h3>Changelog record format</h3>
<p><b>llapi_changelog_recv()</b> allocates a <b>struct changelog_rec</b> structure and fills it with the next changelog record. The minimal changelog record struct has the following fields:</p>

<pre>struct changelog_rec {
        __u16             cr_namelen;     /* entry name length in bytes */
        __u16             cr_flags;       /* enum changelog_rec_flags */
        __u32             cr_type;        /* enum changelog_rec_type */
        __u64             cr_index;       /* changelog record number */
        __u64             cr_prev;        /* last cr_index used by cr_tfid */
        __u64             cr_time;
        union {
            struct lu_fid cr_tfid;        /* target FID */
            __u32         cr_markerflags; /* CL_MARK flags */
        };
        struct lu_fid     cr_pfid;        /* parent FID */
} __attribute__ ((packed));
</pre>
<p>The changelog record name length <b>cr_namelen</b> is the length of the directory entry name of the target file or directory. The name is stored in the record after the fixed-size fields.</p>
<p>The changelog record index <b>cr_index</b> is always unique and monotonically increasing. However, a changelog consumer may not necessarily process all records, so may see gaps in the index sequence.</p>
<p>The changelog record timestamp <b>cr_time</b> is a 64-bit value representing the time of the changelog record in nanoseconds since the Epoch. The top 34 bits represent the seconds since the Epoch, and the bottom 30 bits represent the nanoseconds.</p>
<p>The changelog target FID <b>cr_tfid</b> is the FID of the file or directory that is the subject of the record. The parent FID <b>cr_pfid</b> is the FID of the parent directory of the target FID, if applicable. The changelog record name is relative to the parent FID.</p> <h3>Changelog record flags</h3>
<p>The high 4 bits of <b>cr_flags</b> field can have the following values:</p>
<pre>enum changelog_rec_flags {
    CLF_VERSION,     /* initial version record */
    CLF_RENAME,      /* rename in cr_sfid, cr_spfid */
    CLF_JOBID,       /* jobid in cr_jobid */
    CLF_EXTRA_FLAGS, /* extra flags in cr_extra_flags */
    CLF_FLAGMASK,    /* mask off per-record flags */
    CLF_VERMASK,
};
</pre>
<p>The low 12 bits of <b>cr_flags</b> can be used for per-record flags. Currently defined per-record flags for <b>CL_UNLINK</b> are:</p>
<pre>    CLF_UNLINK_LAST,        /* Unlink of last hardlink */
    CLF_UNLINK_HSM_EXISTS,  /* File has something in HSM */
</pre>
<p>Currently defined per-record flags for <b>CL_RENAME</b> are:</p>
<pre>    CLF_RENAME_LAST,        /* rename unlink last link of target */
    CLF_RENAME_LAST_EXISTS, /* unlink last link of HSM target */
</pre> <h3>Changelog record types</h3>
<p>The changelog record <b>cr_type</b> field describes the operation event type and can have the following values:</p>
<pre>enum changelog_rec_type {
    CL_NONE,       /* no event */
    CL_MARK,       /* internal marker with initial version */
    CL_CREATE,     /* new file created */
    CL_MKDIR,      /* new directory created */
    CL_HARDLINK,   /* new hard link created */
    CL_SOFTLINK,   /* new symbolic link created */
    CL_MKNOD,      /* new device node created */
    CL_UNLINK,     /* file unlinked */
    CL_RMDIR,      /* directory removed */
    CL_RENAME,     /* file or directory renamed */
    CL_EXT,        /* namespace extended record (2nd half of rename) */
    CL_OPEN,       /* file opened */
    CL_CLOSE,      /* file closed */
    CL_LAYOUT,     /* file layout/striping modified */
    CL_TRUNC,      /* file truncated */
    CL_SETATTR,    /* file attributes changed, precedence over xTIME */
    CL_SETXATTR,   /* file extended attributes changed */
    CL_HSM,        /* HSM specific events, see flags */
    CL_MTIME,      /* mtime changed, precendence over CTIME, ATIME */
    CL_CTIME,      /* ctime changed, precendence over ATIME */
    CL_ATIME,      /* atime changed, but no other attributes */
    CL_MIGRATE,    /* file layout migrated */
    CL_FLRW,       /* FLR: file was firstly written */
    CL_RESYNC,     /* FLR: file was resync-ed */
    CL_GETXATTR,   /* file extended attributes read */
    CL_DN_OPEN,    /* file open denied */
};
</pre> <h3>Changelog extended records</h3>
<p><b>struct changelog_rec</b> can be extended with the following fields if corresponding flags are set:</p>
<pre>        /* extension for RENME, when cr_flags &amp; CLF_RENAME. */
        struct changelog_ext_rename {
                struct lu_fid    cr_sfid;   /* source fid, or zero */
                struct lu_fid    cr_spfid;  /* source parent fid, or zero */
        };
        /* extension for JOBID, when cr_flags &amp; CLF_JOBID. */
        struct changelog_ext_jobid {
                char  cr_jobid[LUSTRE_JOBID_SIZE]; /* NUL-terminated string */
        };
        /* extension for additional flags, when cr_flags &amp; CLF_EXTRA_FLAGS. */
        struct changelog_ext_extra_flags {
                __u64 cr_extra_flags; /* Additional CLFE_* flags */
        };
</pre> <h3>Changelog extra extensions</h3>
<p><b>struct changelog_rec</b> can be extended with the following extra fields if corresponding flags are set in <b>struct changelog_ext_extra_flags</b>. <b>cr_extra_flags</b> field can have the following values:</p>
<pre>        CLFE_UIDGID,   /* changelog_ext_uidgid */
        CLFE_NID,      /* changelog_ext_nid */
        CLFE_OPEN,     /* changelog_ext_openmode */
        CLFE_XATTR,    /* changelog_ext_xattr */
        CLFE_NID_BE,   /* changelog_ext_nid is struct lnet_nid */
</pre>
<pre>        /* extra extension for UID/GID, when cr_extra_flags &amp; CLFE_UIDGID. */
        struct changelog_ext_uidgid {
                __u64     cr_uid;
                __u64     cr_gid;
        };
        /* extra extension for NID, when cr_extra_flags &amp; CLFE_NID. */
        struct changelog_ext_nid {
                /* If CLFE_NID_BE is not set cr_nid is of the lnet_nid_t type.
                 * If CLFE_NID_BE is set then this is struct lnet_nid.
                 */
                __u64     cr_nid;
                __u64     extra;
                __u32     padding;
        };
        /* extra extension for low 32 bits of MDS_OPEN_* flags. */
        struct changelog_ext_openmode {
                __u32 cr_openflags; /* enum mds_open_flags */
        };
        /* extra extension to include xattr name */
        struct changelog_ext_xattr {
                char cr_xattr[XATTR_NAME_MAX + 1]; /* NUL-terminated string */
        };
</pre> <h2>RETURN VALUES</h2>
<dl> 
<dt><small>0</small></dt> 
<dd>On success</dd> 
<dt><small>1</small></dt> 
<dd>End of records</dd> 
<dt><small>-errno</small></dt> 
<dd>On failure.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>-ENOMEM</small></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><small>-EINVAL</small></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><small>-EIO</small></dt> 
<dd>Failed to read the changelog record on the MDT.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To process a sequence of changelog records:</p>
<pre>        void *changelog_priv;
        struct changelog_rec *rec;
        char *mdtname = &quot;testfs-MDT0000&quot;;
        char *consumer = &quot;dirwatch&quot;;
        __u64 mask = 0; /* use mask registered for this user */
        long long startrec = 12345678;
        rc = llapi_changelog_start_user(&amp;changelog_priv,
                        CHANGELOG_FLAG_BLOCK | CHANGELOG_FLAG_EXTRA_FLAGS |
                        CHANGELOG_FLAG_NID_BE | CHANGELOG_FLAG_JOBID |
                        CHANGELOG_FLAG_FOLLOW,
                        mdtname, consumer, mask, startrec);
        while ((rc = llapi_changelog_recv(changelog_priv, &amp;rec)) == 0) {
                /* process 'rec' */
                llapi_changelog_free(&amp;rec);
        }
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_changelog_recv()</b> and <b>llapi_changelog_free()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.0.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs-changelog</b>(1), <b>llapi_changelog_clear</b>(3), <b>llapi_changelog_get_fd</b>(3), <b>llapi_changelog_in_buf</b>(3), <b>llapi_changelog_start</b>(3), <b>llapi_changelog_start_user</b>(3), <b>lustreapi</b>(7)</p>
