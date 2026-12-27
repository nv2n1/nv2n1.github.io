---
title: "capng_change_id(3)"
name: "capng_change_id"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_change_id/"
description: "capng_change_id – change the credentials retaining capabilities"
---

<p>capng_change_id – change the credentials retaining capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_change_id(int uid, int gid, capng_flags_t flag);</code></pre><h2>DESCRIPTION</h2>
<p>This function will change uid and gid to the ones given while retaining the capabilities previously specified in capng_update. It is also possible to specify -1 for either the uid or gid in which case the function will not change the uid or gid and leave it &quot;as is&quot;. This is useful if you just want the flag options to be applied (assuming the option doesn't require more privileges that you currently have).</p>
<p>It is not necessary and perhaps better if capng_apply has not been called prior to this function so that all necessary privileges are still intact. The caller may be required to have CAP_SETPCAP capability still active before calling this function or capabilities cannot be changed. Do not specify CAP_SETPCAP in the capability sets unless you intended to have it after the uid change. The library will silently add and remove it if it can. But if its specified, it will leave it alone.</p>
<p>This function also takes a flag parameter that helps to tailor the exact actions performed by the function to secure the environment. The option may be or'ed together. The legal values are:</p>
 <dl> 
<dt><b>CAPNG_NO_FLAG</b></dt> 
<dd>Simply change uid and retain specified capabilities and that's all.</dd> 
<dt><b>CAPNG_DROP_SUPP_GRP</b></dt> 
<dd>After changing the primary group ID, remove all supplementary groups. If no new primary group ID is supplied (gid == -1), this flag has no effect.</dd> 
<dt><b>CAPNG_INIT_SUPP_GRP</b></dt> 
<dd>After changing id, initialize any supplemental groups that may come with the new account. If given with <b>CAPNG_DROP_SUPP_GRP</b> it will have no effect.</dd> 
<dt><b>CAPNG_APPLY_STAGED_GROUPS</b></dt> 
<dd>Available in libcap-ng 0.9.3 and later. Apply additional groups previously staged with <b>capng_stage_additional_groups</b>(3). If used by itself, the staged list is applied exactly. If combined with <b>CAPNG_INIT_SUPP_GRP</b> the account's natural supplemental groups are initialized first and the staged gids are then merged in without duplicates. If combined with <b>CAPNG_DROP_SUPP_GRP</b> the call fails. If this flag is set and no staged gids are present, the call fails. Staged gids are intended to be used once and are always cleared before <b>capng_change_id</b> returns, even when the flag is omitted or the call fails.</dd> 
<dt><b>CAPNG_CLEAR_BOUNDING</b></dt> 
<dd>Clear the bounding set regardless to the internal representation already setup prior to changing the uid/gid.</dd> 
<dt><b>CAPNG_APPLY_BOUNDING</b></dt> 
<dd>Available in libcap-ng 0.9.3 and later. Apply the internally prepared bounding set during <b>capng_change_id</b>. This only acts on bounding-set state explicitly prepared with <b>capng_clear</b>(3), <b>capng_fill</b>(3), or <b>capng_update</b>(3) using <b>CAPNG_BOUNDING_SET</b>. If no prepared bounding-set state exists, this flag is a no-op. If combined with <b>CAPNG_CLEAR_BOUNDING</b> the call fails.</dd> 
<dt><b>CAPNG_CLEAR_AMBIENT</b></dt> 
<dd>Clear ambient capabilities regardless of the internal representation already setup prior to changing the uid/gid.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>This returns 0 on success and a negative number on failure.</p> <dl> 
<dt>-1 means capng has not been initted properly</dt> 
 
<dt>-2 means a failure requesting to keep capabilities across the uid change</dt> 
 
<dt>-3 means that applying the intermediate capabilities failed</dt> 
 
<dt>-4 means changing gid failed</dt> 
 
<dt>-5 means initializing supplemental groups failed</dt> 
 
<dt>-6 means changing the uid failed</dt> 
 
<dt>-7 means dropping the ability to retain caps across a uid change failed</dt> 
 
<dt>-8 means clearing the bounding set failed</dt> 
 
<dt>-9 means dropping CAP_SETPCAP or ambient capabilities failed</dt> 
 
<dt>-10 means resolving the target account for supplemental groups failed</dt> 
 
<dt>-11 means dropping supplemental groups failed</dt> 
 
<dt>-12 means CAPNG_DROP_SUPP_GRP and CAPNG_APPLY_STAGED_GROUPS were both set</dt> 
 
<dt>-13 means CAPNG_APPLY_STAGED_GROUPS was requested with no staged gids</dt> 
 
<dt>-14 means applying staged additional groups failed</dt> 
 
<dt>-15 means looking up a group account in additional groups failed</dt> 
 
<dt>-16 means merging initialized and staged additional groups failed</dt> 
 
<dt>-17 means CAPNG_APPLY_BOUNDING and CAPNG_CLEAR_BOUNDING were both set</dt> 

</dl> <p>Applications that need to support libcap-ng releases older than 0.9.3 should detect the availability of <b>CAPNG_APPLY_BOUNDING</b> and <b>CAPNG_APPLY_STAGED_SUPP_GRP</b> and <b>capng_stage_additional_groups</b>(3) before using this flow. Callers that need the prepared bounding-set behavior must request it explicitly with <b>CAPNG_APPLY_BOUNDING</b> so older callers continue to see the historical <b>capng_change_id</b> behavior.</p>
<p>Note: the only safe action to do upon failure of this function is to probably exit. This is because you are likely in a situation with partial permissions and not what you intended.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_update</b>(3), <b>capng_apply</b>(3), <b>capng_stage_additional_groups</b>(3), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
