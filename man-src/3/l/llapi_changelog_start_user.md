---
title: "llapi_changelog_start_user(3)"
name: "llapi_changelog_start_user"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_changelog_start_user/"
description: "llapi_changelog_start, llapi_changelog_start_user, llapi_changelog_set_xflags, llapi_changelog_fini – Initialize and clean a read instance for MDT changelogs"
---

<p>llapi_changelog_start, llapi_changelog_start_user, llapi_changelog_set_xflags, llapi_changelog_fini – Initialize and clean a read instance for MDT changelogs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_changelog_start(void **priv, enum changelog_send_flag flags,
                          const char *device, long long startrec);
int llapi_changelog_start_user(void **priv, enum changelog_send_flag flags,
                               const char *device, const char *username,
                               __u64 mask, long long startrec);
int llapi_changelog_set_xflags(void *priv,
                               enum changelog_send_extra_flag extra_flags);
int llapi_changelog_fini(void **priv);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_changelog_start()</b> initializes a new instance <i>priv</i> to read MDT changelogs. It opens the changelog char device corresponding to the MDT's name given by <i>device</i> (e.g: &quot;lustrefs-MDT0000&quot;).</p>
<p>A changelog starting point can be specified with <i>startrec</i> record number. <b>llapi_changelog_recv()</b> will get changelog records with numbers greater or equal than <i>startrec</i>. 0 value means that all records will be read.</p>
<p>Some options can be passed to <b>llapi_changelog_start()</b> with <i>flags</i> mask.</p>
<p><b>enum changelog_send_flag</b> values:</p>
<pre>	CHANGELOG_FLAG_FOLLOW
	CHANGELOG_FLAG_BLOCK
	CHANGELOG_FLAG_JOBID
	CHANGELOG_FLAG_EXTRA_FLAGS
</pre>
<dl> 
<dt>CHANGELOG_FLAG_FOLLOW</dt> 
<dd>Use changelog follow mode: <b>llapi_changelog_recv()</b> will not return when all records have been read. Instead it will block until a new record is available. It avoids restarting an instance and re-scan for newer changelogs.</dd> 
<dt>CHANGELOG_FLAG_BLOCK</dt> 
<dd>Deprecated since Lustre 2.10.</dd> 
<dt>CHANGELOG_FLAG_JOBID</dt> 
<dd>Pack jobid into the changelog records if available.</dd> 
<dt>CHANGELOG_FLAG_EXTRA_FLAG</dt> 
<dd>Pack additional flag bits into the changelog record.</dd>
</dl>
<p>The function <b>llapi_changelog_start_user()</b> , similar to the function <b>llapi_changelog_start()</b> , initializes a new instance <i>priv</i> to read MDT changelogs, but with user-specific filtering, including username and mask.</p>
<p>The <i>username</i> parameter specifies the changelog username or ID, e.g. &quot;cl1&quot;, &quot;cl1-user&quot;, &quot;1&quot;, or &quot;user&quot;.</p>
<p>The <i>mask</i> parameter specifies the filtering mask in numeric form. If <i>mask</i> is 0, the user's registered <i>MASK</i> specified to <b>lctl-changelog_register</b>(8) will be used.</p>
<p>The function <b>llapi_changelog_set_xflags()</b> specifies additional changelog flags with <i>extra_flags</i> mask for the instance <i>priv</i>. To use those extra flags, CHANGELOG_FLAG_EXTRA_FLAG must be set by <b>llapi_changelog_start()</b> on <i>flags</i> parameter.</p>
<p><b>enum changelog_send_extra_flag</b> values:</p>
<pre>	CHANGELOG_EXTRA_FLAG_UIDGID
	CHANGELOG_EXTRA_FLAG_NID
	CHANGELOG_EXTRA_FLAG_OMODE
	CHANGELOG_EXTRA_FLAG_XATTR
</pre>
<dl> 
<dt>CHANGELOG_EXTRA_FLAG_UIDGID</dt> 
<dd>Pack uid/gid into the changelog record</dd> 
<dt>CHANGELOG_EXTRA_FLAG_NID</dt> 
<dd>Pack nid into the changelog record</dd> 
<dt>CHANGELOG_EXTRA_FLAG_OMODE</dt> 
<dd>Pack open mode into the changelog record</dd> 
<dt>CHANGELOG_EXTRA_FLAG_XATTR</dt> 
<dd>Pack xattr name into the changelog record</dd>
</dl>
<p>The function <b>llapi_changelog_fini()</b> closes the MDT's changelog char device and free internal pointers for the instance <i>priv</i>.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><small>-ENOMEM</small></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><small>-EINVAL</small></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><small>-ENOENT</small></dt> 
<dd>MDT's changelog char device not found. Is the Lustre FS mounted?</dd> 
<dt><small>-EACCES</small></dt> 
<dd>Not enough permissions to open the changelog char device. By default, the device is only accessible to the root user.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To register a user to watch file and directory creation and removal:</p>
<pre>        char *mdd = &quot;testfs-MDT0000&quot;;
        long long startrec = 0;
        char *name = &quot;dirwatch&quot;;
        char *mask_str = &quot;rmdir,mkdir,creat,unlnk&quot;;
        __u64 mask = CHANGELOG_DEFMASK;
        void *changelog_priv;
        struct changelog_rec *rec;
        /* convert mask string to numeric value */
        rc = llapi_convert_str2mask(mask_str, changelog_type2str, &amp;mask,
                                CHANGELOG_MINMASK, CHANGELOG_ALLMASK,
                                CHANGELOG_DEFMASK);
        /* register a new Changelog consumer with a name and mask */
        rc = llapi_changelog_start_user(&amp;changelog_priv,
                                CHANGELOG_FLAG_BLOCK | CHANGELOG_FLAG_EXTRA_FLAGS |
                                CHANGELOG_FLAG_NID_BE | CHANGELOG_FLAG_JOBID,
                                mdd, name, mask, startrec);
        rc = llapi_changelog_set_xflags(changelog_priv,
                                        CHANGELOG_EXTRA_FLAG_UIDGID |
                                        CHANGELOG_EXTRA_FLAG_NID |
                                        CHANGELOG_EXTRA_FLAG_OMODE |
                                        CHANGELOG_EXTRA_FLAG_XATTR);
        while ((rc = llapi_changelog_recv(changelog_priv, &amp;rec)) == 0) {
                /* process changelog records */
                llapi_changelog_free(&amp;rec);
        }
        llapi_changelog_fini(&amp;changelog_priv);
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_changelog_start()</b> and <b>llapi_changelog_fini()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.0.0, <b>llapi_changelog_set_xflags()</b> since release 2.11.0, and <b>llapi_changelog_start_user()</b> since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs-changelog</b>(1), <b>llapi_changelog_clear</b>(3), <b>llapi_changelog_get_fd</b>(3), <b>llapi_changelog_in_buf</b>(3), <b>llapi_changelog_recv</b>(3), <b>llapi_changelog_start_user</b>(3), <b>llapi_convert_str2mask</b>(3), <b>lustreapi</b>(7), <b>lctl-changelog_register</b>(8)</p>
