---
title: "llapi_hsm_action_progress(3)"
name: "llapi_hsm_action_progress"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_hsm_action_progress/"
description: "llapi_hsm_action_begin, llapi_hsm_action_end, llapi_hsm_action_progress, llapi_hsm_action_get_dfid, llapi_hsm_action_get_fd – Lustre API copytool management"
---

<p>llapi_hsm_action_begin, llapi_hsm_action_end, llapi_hsm_action_progress, llapi_hsm_action_get_dfid, llapi_hsm_action_get_fd – Lustre API copytool management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_hsm_action_begin(struct hsm_copyaction_private **phcp,
                           const struct hsm_copytool_private *ct,
                           const struct hsm_action_item *hai,
                           int restore_mdt_index,
                           int restore_open_flags, bool is_error);
int llapi_hsm_action_end(struct hsm_copyaction_private **phcp,
                         const struct hsm_extent *he, int hp_flags,
                         int errval);
int llapi_hsm_action_progress(struct hsm_copyaction_private *hcp,
                              const struct hsm_extent *he,
                              __u64 total, int hp_flags);
int llapi_hsm_action_get_dfid(const struct hsm_copyaction_private *hcp,
                              lustre_fid  *fid);
int llapi_hsm_action_get_fd(const struct hsm_copyaction_private *hcp);</code></pre><h2>DESCRIPTION</h2>
<p>When a copytool is ready to process an HSM action received through <b>llapi_hsm_copytool_recv()</b>, it must first call <b>llapi_hsm_action_begin()</b> to initialize the internal action state, stored in <i>phcp</i>. <i>ct</i> is the opaque copytools handle previously returned by <b>llapi_hsm_copytool_register()</b>. <i>hai</i> is the request. <i>restore_mdt_index</i> and <i>restore_open_flags</i> are only used for an <b>HSMA_RESTORE</b> type of request. <i>restore_mdt_index</i> is the MDT index on which to create the restored file, or -1 for default. If the copytool does not intend to process the request, it should set <i>is_error</i> to <b>true</b>, and then call <b>llapi_hsm_action_end()</b>.</p>
<p>While performing a copy (i.e. the HSM request is either <b>HSMA_ARCHIVE</b> or <b>HSMA_RESTORE</b>), the copytool can inform Lustre of the progress of the operation with <b>llapi_hsm_action_progress()</b>. <i>he</i> is the interval (<i>offset</i>, <i>length</i>) of the data copied. Each interval must be unique; i.e. there must not be any overlap. <i>length</i> is the total length that is expected to be transfered. <i>hp_flags</i> should be 0. The progress can be checked on any Lustre client by calling <b>llapi_hsm_current_action()</b>,<b>or</b>by<b>using</b> <b>lfs</b>hsm_action<b>.</b></p>
<p>Once the HSM request has been performed, the destination file must be closed, and <b>llapi_hsm_action_end()</b> must be called to free-up the allocated resources and signal Lustre that the file is now available to consumers. <i>errval</i> is set to 0 on success. On error, it must be an errno, and hp_flags can be set to <b>HP_FLAG_RETRY</b> if the request is retryable, 0 otherwise. <i>he</i> is the interval <i>(</i>offset<i>, </i>length<i>)</i> of the data copied. It can be the <i>hai_extent</i> of the HSM request.</p>
<p>For a restore operation, a volatile file, invisible to ls, is created. <b>llapi_hsm_action_get_fd()</b> will return a file descriptor to it. It is the responsibility of the copytool to close the returned file descriptor when the data transfer is done. <b>llapi_hsm_action_get_dfid()</b> will return the FID of the volatile file, which can then be used with <b>llapi_open_by_fid()</b> to open the file in a different process, or on a different node.</p>
<p><b>llapi_hsm_action_get_fd()</b> and <b>llapi_hsm_action_get_dfid()</b> can be called for an archive operation too. The returned file descriptor and the FID are from the file to be archived.</p> <h2>RETURN VALUE</h2>
<p><b>llapi_hsm_action_get_fd()</b> returns a file descriptor on success. The other functions return 0 on success. All functions return a negative errno on failure.</p> <h2>ERRORS</h2>
<p>The negative errno can be, but is not limited to:</p>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid value was passed, the copytool is not registered, ...</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Not enough memory to allocate a resource.</dd>
</dl> <h2>AUTHORS</h2>
<p>Frank Zago</p> <h2>AVAILABILITY</h2>
<p><b>llapi_hsm_action_begin(),</b> <b>llapi_hsm_action_end(),</b> <b>llapi_hsm_action_progress(),</b> <b>llapi_hsm_action_get_dfid()</b> and <b>llapi_hsm_action_get_fd()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>llapi_hsm_copytool_recv</b>(3), <b>llapi_hsm_copytool_register</b>(3), <b>lustreapi</b>(7)</p>
<p>See <i>lhsmtool_posix.c</i> in the Lustre sources for a use case of this API.</p>
