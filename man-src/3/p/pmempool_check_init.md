---
title: "pmempool_check_init(3)"
name: "pmempool_check_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmempool_check_init/"
description: "pmempool_check_init(), pmempool_check(), pmempool_check_end() – checks pmempool health"
---

<p><b>pmempool_check_init</b>(), <b>pmempool_check</b>(), <b>pmempool_check_end</b>() - checks pmempool health</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmempool.h&gt;
PMEMpoolcheck *pmempool_check_init(struct pmempool_check_args *args, 
    size_t args_size);
struct pmempool_check_status *pmempool_check(PMEMpoolcheck *ppc);
enum pmempool_check_result pmempool_check_end(PMEMpoolcheck *ppc);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>To perform the checks provided by <b>libpmempool</b>, a <i>check</i> <i>context</i> must first be initialized using the <b>pmempool_check_init</b>() function described in this section. Once initialized, the <i>check context</i> is represented by an opaque handle of type <i>PMEMpoolcheck*</i>, which is passed to all of the other functions available in <b>libpmempool</b></p>
<p>To execute checks, <b>pmempool_check</b>() must be called iteratively. Each call generates a new check status, represented by a <i>struct</i> <i>pmempool_check_status</i> structure. Status messages are described later below.</p>
<p>When the checks are completed, <b>pmempool_check</b>() returns NULL. The check must be finalized using <b>pmempool_check_end</b>(), which returns an <i>enum pmempool_check_result</i> describing the results of the entire check.</p>
<p><b>pmempool_check_init</b>() initializes the check context. <i>args</i> describes parameters of the check context. <i>args_size</i> should be equal to the size of the <i>struct</i> <i>pmempool_check_args</i>. <i>struct pmempool_check_args</i> is defined as follows:</p>
<dl> 
 
<dd> <pre>struct pmempool_check_args
{
    /* path to the pool to check */
    const char *path;
    /* optional backup path */
    const char *backup_path;
    /* type of the pool */
    enum pmempool_pool_type pool_type;
    /* parameters */
    int flags;
};
    </pre> </dd>
</dl>
<p>The <i>flags</i> argument accepts any combination of the following values (ORed):</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_REPAIR</b> - perform repairs</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_DRY_RUN</b> - emulate repairs, not supported on Device DAX</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_ADVANCED</b> - perform hazardous repairs</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_ALWAYS_YES</b> - do not ask before repairs</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_VERBOSE</b> - generate info statuses</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_FORMAT_STR</b> - generate string format statuses</dd>
</dl>
<p><i>pool_type</i> must match the type of the <i>pool</i> being processed. Pool type detection may be enabled by setting <i>pool_type</i> to <b>PMEMPOOL_POOL_TYPE_DETECT</b>. A pool type detection failure ends the check.</p>
<p><i>backup_path</i> may be:</p>
<dl> 
<dt>•</dt> 
<dd>NULL. No backup will be performed.</dd> 
<dt>•</dt> 
<dd>a non-existent file: <i>backup_path</i> will be created and backup will be performed. <i>path</i> must be a single file <i>pool</i>.</dd> 
<dt>•</dt> 
<dd>an existing <i>pool set</i> file: Backup will be performed as defined by the <i>backup_path</i> pool set. <i>path</i> must be a pool set, and <i>backup_path</i> must have the same structure (the same number of parts with exactly the same size) as the <i>path</i> pool set.</dd>
</dl>
<p>Backup is supported only if the source <i>pool set</i> has no defined replicas.</p>
<p>The <b>pmempool_check</b>() function starts or resumes the check indicated by <i>ppc</i>. When the next status is generated, the check is paused and <b>pmempool_check</b>() returns a pointer to the <i>struct</i> <i>pmempool_check_status</i> structure:</p>
<dl> 
 
<dd> <pre>struct pmempool_check_status
{
    enum pmempool_check_msg_type type; /* type of the status */
    struct
    {
        const char *msg; /* status message string */
        const char *answer; /* answer to message if applicable */
    } str;
};
    </pre> </dd>
</dl>
<p>This structure can describe three types of statuses:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_MSG_TYPE_INFO</b> - detailed information about the check. Generated only if a <b>PMEMPOOL_CHECK_VERBOSE</b> flag was set.</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_MSG_TYPE_ERROR</b> - An error was encountered.</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_MSG_TYPE_QUESTION</b> - question. Generated only if an <b>PMEMPOOL_CHECK_ALWAYS_YES</b> flag was not set. It requires <i>answer</i> to be set to “yes” or “no” before continuing.</dd>
</dl>
<p>After calling <b>pmempool_check</b>() again, the previously provided <i>struct pmempool_check_status</i> pointer must be considered invalid.</p>
<p>The <b>pmempool_check_end</b>() function finalizes the check and releases all related resources. <i>ppc</i> is invalid after calling <b>pmempool_check_end</b>().</p> <h2>RETURN VALUE</h2>
<p><b>pmempool_check_init</b>() returns an opaque handle of type <i>PMEMpoolcheck*</i>. If the provided parameters are invalid or the initialization process fails, <b>pmempool_check_init</b>() returns NULL and sets <i>errno</i> appropriately.</p>
<p>Each call to <b>pmempool_check</b>() returns a pointer to a <i>struct pmempool_check_status</i> structure when a status is generated. When the check completes, <b>pmempool_check</b>() returns NULL.</p>
<p>The <b>pmempool_check_end</b>() function returns an <i>enum</i> <i>pmempool_check_result</i> summarizing the results of the finalized check. <b>pmempool_check_end</b>() can return one of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_CONSISTENT</b> - the <i>pool</i> is consistent</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_NOT_CONSISTENT</b> - the <i>pool</i> is not consistent</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_REPAIRED</b> - the <i>pool</i> has issues but all repair steps completed successfully</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_CANNOT_REPAIR</b> - the <i>pool</i> has issues which can not be repaired</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_ERROR</b> - the <i>pool</i> has errors or the check encountered an issue</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_CHECK_RESULT_SYNC_REQ</b> - the <i>pool</i> has single healthy replica. To fix remaining issues use <b>pmempool_sync</b>(3).</dd>
</dl> <h2>EXAMPLE</h2>
<p>This is an example of a <i>check context</i> initialization:</p>
<dl> 
 
<dd> <pre>struct pmempool_check_args args =
{
    .path = &quot;/path/to/blk.pool&quot;,
    .backup_path = NULL,
    .pool_type = PMEMPOOL_POOL_TYPE_BLK,
    .flags = PMEMPOOL_CHECK_REPAIR | PMEMPOOL_CHECK_DRY_RUN |
        PMEMPOOL_CHECK_VERBOSE | PMEMPOOL_CHECK_FORMAT_STR
};
    </pre> </dd> 
 
<dd> <pre>PMEMpoolcheck *ppc = pmempool_check_init(&amp;args, sizeof(args));
    </pre> </dd>
</dl>
<p>The check will process a <i>pool</i> of type <b>PMEMPOOL_POOL_TYPE_BLK</b> located in the path <i>/path/to/blk.pool</i>. Before the check it will not create a backup of the <i>pool</i> (<i>backup_path == NULL</i>). If the check finds any issues it will try to perform repair steps (<b>PMEMPOOL_CHECK_REPAIR</b>), but it will not make any changes to the <i>pool</i> (<b>PMEMPOOL_CHECK_DRY_RUN</b>) and it will not perform any dangerous repair steps (no <b>PMEMPOOL_CHECK_ADVANCED</b>). The check will ask before performing any repair steps (no <b>PMEMPOOL_CHECK_ALWAYS_YES</b>). It will also generate detailed information about the check (<b>PMEMPOOL_CHECK_VERBOSE</b>). The <b>PMEMPOOL_CHECK_FORMAT_STR</b> flag indicates string format statuses (<i>struct pmempool_check_status</i>). Currently this is the only supported status format so this flag is required.</p> <h2>NOTES</h2>
<p>Currently, checking the consistency of a <i>pmemobj</i> pool is <b>not</b> supported.</p> <h2>SEE ALSO</h2>
<p><b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
