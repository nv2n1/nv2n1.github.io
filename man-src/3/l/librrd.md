---

title: "librrd(3)"
name: "librrd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-librrd/"
description: "librrd – RRD library functions"
---

<p>librrd – RRD library functions</p> <h2>DESCRIPTION</h2>
<p><b>librrd</b> contains most of the functionality in <b>RRDtool</b>. The command line utilities and language bindings are often just wrappers around the code contained in <b>librrd</b>.</p>
<p>This manual page documents the <b>librrd</b> API.</p>
<p><b>NOTE:</b> This document is a work in progress, and should be considered incomplete as long as this warning persists. For more information about the <b>librrd</b> functions, always consult the source code.</p> <h2>CORE FUNCTIONS</h2>
<dl> 
<dt><b>rrd_dump_cb_r(char *filename, int opt_header, rrd_output_callback_t cb, void *user)</b></dt> 
<dd>In some situations it is necessary to get the output of &quot;rrd_dump&quot; without writing it to a file or the standard output. In such cases an application can ask <b>rrd_dump_cb_r</b> to call a user-defined function each time there is output to be stored somewhere. This can be used, to e.g. directly feed an XML parser with the dumped output or transfer the resulting string in memory. <p>The arguments for <b>rrd_dump_cb_r</b> are the same as for <b>rrd_dump_opt_r</b> except that the output filename parameter is replaced by the user-defined callback function and an additional parameter for the callback function that is passed untouched, i.e. to store information about the callback state needed for the user-defined callback to function properly.</p> <p>Recent versions of <b>rrd_dump_opt_r</b> internally use this callback mechanism to write their output to the file provided by the user.</p>  <pre>    size_t rrd_dump_opt_cb_fileout(
        const void *data,
        size_t len,
        void *user)
    {
        return fwrite(data, 1, len, (FILE *)user);
    }
    </pre> <p>The associated call for <b>rrd_dump_cb_r</b> looks like</p>  <pre>    res = rrd_dump_cb_r(filename, opt_header,
        rrd_dump_opt_cb_fileout, (void *)out_file);
    </pre> <p>where the last parameter specifies the file handle <b>rrd_dump_opt_cb_fileout</b> should write to. There's no specific condition for the callback to detect when it is called for the first time, nor for the last time. If you require this for initialization and cleanup you should do those tasks before and after calling <b>rrd_dump_cb_r</b> respectively.</p> </dd> 
<dt><b>rrd_fetch_cb_register(rrd_fetch_cb_t c)</b></dt> 
<dd>If your data does not reside in rrd files, but you would like to draw charts using the rrd_graph functionality, you can supply your own rrd_fetch function and register it using the <b>rrd_fetch_cb_register</b> function. <p>The argument signature and api must be the same of the callback function and must be equivalent to the one of <b>rrd_fetch_fn</b> in <i>rrd_fetch.c</i>.</p> <p>To activate the callback function you can use the pseudo filename <i>cb//</i><i>free_form_text</i>.</p> <p>Note that rrdtool graph will not ask the same rrd for data twice. It determines this by building a key out of the values supplied to the fetch function. If the values are the same, the previous answer will be used.</p> </dd>
</dl> <h2>UTILITY FUNCTIONS</h2>
<dl> 
<dt><b>rrd_random()</b></dt> 
<dd>Generates random numbers just like <b>random()</b>. This further ensures that the random number generator is seeded exactly once per process.</dd> 
<dt><b>rrd_strtodbl</b></dt> 
<dd>an rrd aware string to double converter which sets rrd_error in if there is a problem and uses the return code exclusively for conversion status reporting.</dd> 
<dt><b>rrd_strtod</b></dt> 
<dd>works like normal strtod, but it is locale independent (and thread safe)</dd> 
<dt><b>rrd_snprintf</b></dt> 
<dd>works like normal snprintf but it is locale independent (and thread safe)</dd> 
<dt><b>rrd_add_ptr(void ***dest, size_t *dest_size, void *src)</b></dt> 
<dd>Dynamically resize the array pointed to by &quot;dest&quot;. &quot;dest_size&quot; is a pointer to the current size of &quot;dest&quot;. Upon successful <b>realloc()</b>, the &quot;dest_size&quot; is incremented by 1 and the &quot;src&quot; pointer is stored at the end of the new &quot;dest&quot;. Returns 1 on success, 0 on failure.  <pre>    type **arr = NULL;
    type *elem = &quot;whatever&quot;;
    size_t arr_size = 0;
    if (!rrd_add_ptr(&amp;arr, &amp;arr_size, elem))
        handle_failure();
    </pre> </dd> 
<dt><b>rrd_add_ptr_chunk(void ***dest, size_t *dest_size, void *src, size_t *alloc, size_t chunk)</b></dt> 
<dd>Like &quot;rrd_add_ptr&quot;, except the destination is allocated in chunks of &quot;chunk&quot;. &quot;alloc&quot; points to the number of entries allocated, whereas &quot;dest_size&quot; points to the number of valid pointers. If more pointers are needed, &quot;chunk&quot; pointers are allocated and &quot;alloc&quot; is increased accordingly. &quot;alloc&quot; must be &gt;= &quot;dest_size&quot;. <p>This method improves performance on hosts with expensive realloc().</p> </dd> 
<dt><b>rrd_add_strdup(char ***dest, size_t *dest_size, char *src)</b></dt> 
<dd>Like &quot;rrd_add_ptr&quot;, except adds a &quot;strdup&quot; of the source string.  <pre>    char **arr = NULL;
    size_t arr_size = NULL;
    char *str  = &quot;example text&quot;;
    if (!rrd_add_strdup(&amp;arr, &amp;arr_size, str))
        handle_failure();
    </pre> </dd> 
<dt><b>rrd_add_strdup_chunk(char ***dest, size_t *dest_size, char *src, size_t *alloc, size_t chunk)</b></dt> 
<dd>Like &quot;rrd_add_strdup&quot;, except the destination is allocated in chunks of &quot;chunk&quot;. &quot;alloc&quot; points to the number of entries allocated, whereas &quot;dest_size&quot; points to the number of valid pointers. If more pointers are needed, &quot;chunk&quot; pointers are allocated and &quot;alloc&quot; is increased accordingly. &quot;alloc&quot; must be &gt;= &quot;dest_size&quot;.</dd> 
<dt><b>rrd_free_ptrs(void ***src, size_t *cnt)</b></dt> 
<dd>Free an array of pointers allocated by &quot;rrd_add_ptr&quot; or &quot;rrd_add_strdup&quot;. Also frees the array pointer itself. On return, the source pointer will be NULL and the count will be zero.  <pre>    /* created as above */
    rrd_free_ptrs(&amp;arr, &amp;arr_size);
    /* here, arr == NULL &amp;&amp; arr_size == 0 */
    </pre> </dd> 
<dt><b>rrd_mkdir_p(const char *pathname, mode_t mode)</b></dt> 
<dd>Create the directory named &quot;pathname&quot; including all of its parent directories (similar to &quot;mkdir -p&quot; on the command line - see <b><a href="/docs/linux/man/1-mkdir/">mkdir</a></b>(1) for more information). The argument &quot;mode&quot; specifies the permissions to use. It is modified by the process's &quot;umask&quot;. See <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2) for more details. <p>The function returns 0 on success, a negative value else. In case of an error, &quot;errno&quot; is set accordingly. Aside from the errors documented in <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), the function may fail with the following errors:</p> </dd>
</dl> <dl> 
<dt><b>EINVAL</b></dt> 
<dd>&quot;pathname&quot; is &quot;NULL&quot; or the empty string.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available.</dd> 
<dt><b>any error returned by <a href="/docs/linux/man/2-stat/">stat</a>(2)</b></dt> 

</dl> <p>In contrast to <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), the function does <b>not</b> fail if &quot;pathname&quot; already exists and is a directory.</p> <dl> 
<dt><b>rrd_scaled_duration (const char * token, unsigned long divisor, unsigned long * valuep)</b></dt> 
<dd>Parse a token in a context where it contains a count (of seconds or PDP instances), or a duration that can be converted to a count by representing the duration in seconds and dividing by some scaling factor. For example, if a user would natively express a 3 day archive of samples collected every 2 minutes, the sample interval can be represented by &quot;2m&quot; instead of 120, and the archive duration by &quot;3d&quot; (to be divided by 120) instead of 2160 (3*24*60*60 / 120). See more examples in &quot;STEP, HEARTBEAT, and Rows As Durations&quot; in rrdcreate. <p>&quot;token&quot; must be a number with an optional single-character suffix encoding the scaling factor:</p> </dd>
</dl> <dl> 
<dt>&quot;s&quot;</dt> 
<dd>indicates seconds</dd> 
<dt>&quot;m&quot;</dt> 
<dd>indicates minutes. The value is multiplied by 60.</dd> 
<dt>&quot;h&quot;</dt> 
<dd>indicates hours. The value is multiplied by 3600 (or &quot;60m&quot;).</dd> 
<dt>&quot;d&quot;</dt> 
<dd>indicates days. The value is multiplied by 86400 (or &quot;24h&quot;).</dd> 
<dt>&quot;w&quot;</dt> 
<dd>indicates weeks. The value is multiplied by 604800 (or &quot;7d&quot;).</dd> 
<dt>&quot;M&quot;</dt> 
<dd>indicates months. The value is multiplied by 2678400 (or &quot;31d&quot;). (Note this factor accommodates the maximum number of days in a month.)</dd> 
<dt>&quot;y&quot;</dt> 
<dd>indicates years. The value is multiplied by 31622400 (or &quot;366d&quot;). (Note this factor accommodates leap years.)</dd>
</dl> <p>&quot;divisor&quot; is a positive value representing the duration in seconds of an interval that the desired result counts.</p>
<p>&quot;valuep&quot; is a pointer to where the decoded value will be stored if the conversion is successful.</p>
<p>The initial characters of &quot;token&quot; must be the base-10 representation of a positive integer, or the conversion fails.</p>
<p>If the remainder &quot;token&quot; is empty (no suffix), it is a count and no scaling is performed.</p>
<p>If &quot;token&quot; has one of the suffixes above, the count is multiplied to convert it to a duration in seconds. The resulting number of seconds is divided by &quot;divisor&quot; to produce a count of intervals each of duration &quot;divisor&quot; seconds. If division would produce a remainder (e.g., &quot;5m&quot; (300 seconds) divided by &quot;90s&quot;), the conversion is invalid.</p>
<p>If &quot;token&quot; has unrecognized trailing characters the conversion fails.</p>
<p>The function returns a null pointer if the conversion was successful and &quot;valuep&quot; has been updated to the scaled value. On failure, it returns a text diagnostic suitable for use in user error messages.</p> <h2>CLIENT FUNCTIONS</h2>
<p>The following functions are used to connected to an rrdcached instance, either via a unix or inet address, and create, update, or gather statistics about a specified RRD database file.</p>
<p>There are two different interfaces: The <b>rrd_client_</b> family of functions operate on a user-provided client object (<b>rrd_client_t</b>) and support multiple concurrent connections to rrdcache instances. The simpler <b>rrdc_</b> family of functions handles connections transparently but can only be used for one connection at a time.</p>
<p>All of the following functions and data types are specified in the &quot;rrd_client.h&quot; header file.</p>
<dl> 
<dt><b>rrd_client_new(const char *daemon_addr)</b></dt> 
<dd>Create a new client connection object. If specified, connect to the daemon at &quot;daemon_addr&quot;. The connection can later be changed by calling <b>rrd_client_connect</b>.</dd> 
<dt><b>rrd_client_destroy(rrd_client_t *client)</b></dt> 
<dd>Close a client connection and destroy the object by freeing all dynamically allocated memory. After calling this function, &quot;client&quot; can no longer be used.</dd> 
<dt><b>rrd_client_connect(rrd_client_t *client, const char *daemon_addr)</b></dt> 
 
<dt><b>rrdc_connect(const char *daemon_addr)</b></dt> 
<dd>Connect to a running rrdcached instance, specified via &quot;daemon_addr&quot;. Any previous connection will be closed. If &quot;daemon_addr&quot; is &quot;NULL&quot;, it defaults to the value of the &quot;ENV_RRDCACHED_ADDRESS&quot; environment address.</dd> 
<dt><b>rrd_client_is_connected(rrd_client_t *client)</b></dt> 
<dd>Return a boolean int if the client is connected to the server.</dd> 
<dt><b>rrd_client_address(rrd_client_t *client)</b></dt> 
<dd>Returns the server address belonging to the current connection.</dd> 
<dt><b>rrdc_is_connected(const char *daemon_addr)</b></dt> 
<dd>Return a boolean int to determine if the client is connected to the rrdcache daemon specified by the &quot;daemon_addr&quot; parameter.</dd> 
<dt><b>rrd_client_ping(rrd_client_t *client)</b></dt> 
 
<dt><b>rrdc_ping</b></dt> 
<dd>Check the client connection by pinging the remote side.</dd> 
<dt><b>rrdc_is_any_connected</b></dt> 
<dd>Return a boolean int if any daemon connections are connected.</dd> 
<dt><b>rrd_client_disconnect(rrd_client_t *client)</b></dt> 
 
<dt><b>rrdc_disconnect</b></dt> 
<dd>Disconnect gracefully from the present daemon connection.</dd> 
<dt><b>rrd_client_update(rrd_client_t *client, const char *filename, int values_num, const char * const *values)</b></dt> 
 
<dt><b>rrdc_update(const char *filename, int values_num, const char * const *values)</b></dt> 
<dd>Update the RRD &quot;filename&quot; via the rrdcached. Where &quot;values_num&quot; is the number of values to update and &quot;values&quot; are the new values to add.</dd> 
<dt><b>rrd_client_info(rrd_client_t *client, const char *filename)</b></dt> 
 
<dt><b>rrdc_info(const char *filename)</b></dt> 
<dd>Grab rrd info of the RRD &quot;filename&quot; from the connected cache daemon. This function returns an rrd_info_t structure of the following format:  <pre>    typedef struct rrd_blob_t {
        unsigned long size; /* size of the blob */
        unsigned char *ptr; /* pointer */
    } rrd_blob_t;
    typedef enum rrd_info_type { RD_I_VAL = 0,
        RD_I_CNT,
        RD_I_STR,
        RD_I_INT,
        RD_I_BLO
    } rrd_info_type_t;
    typedef union rrd_infoval {
        unsigned long u_cnt;
        rrd_value_t u_val;
        char     *u_str;
        int       u_int;
        rrd_blob_t u_blo;
    } rrd_infoval_t;
    typedef struct rrd_info_t {
        char     *key;
        rrd_info_type_t type;
        rrd_infoval_t value;
        struct rrd_info_t *next;
    } rrd_info_t;
    </pre> </dd> 
<dt><b>rrd_client_last(rrd_client_t *client, const char *filename)</b></dt> 
 
<dt><b>rrdc_last(const char *filename)</b></dt> 
<dd>Grab the unix epoch of the last time RRD &quot;filename&quot; was updated.</dd> 
<dt><b>rrd_client_first(rrd_client_t *client, const char *filename, int rraindex)</b></dt> 
 
<dt><b>rrdc_first(const char *filename, int rraindex)</b></dt> 
<dd>Get the first value of the first sample of the RRD &quot;filename&quot;, of the &quot;rraindex&quot; RRA (Round Robin Archive) index number. The RRA index number can be determined by pulling the rrd_info_t off the RRD.</dd> 
<dt><b>rrd_client_create(rrd_client_t *client, const char *filename, unsigned long pdp_step, time_t last_up, int no_overwrite, int argc, const char **argv)</b></dt> 
 
<dt><b>rrdc_create(const char *filename, unsigned long pdp_step, time_t last_up, int no_overwrite, int argc, const char **argv)</b></dt> 
<dd>Create RRD database of path &quot;filename&quot;. The RRD will have a step size of &quot;pfp_step&quot;, the unix epoch timestamp to start collecting data from. The number of data sources and RRAs &quot;argc&quot; and the definitions of the data sources and RRAs &quot;argv&quot;. Lastly whether or not to overwrite an existing RRD if one is found with the same filename; &quot;no_overwrite&quot;.</dd> 
<dt><b>rrdc_create_r2(rrd_client_t *client, const char *filename, unsigned long pdp_step, time_t last_up, int no_overwrite, const char **sources, const char *template, int argc, const char **argv)</b></dt> 
 
<dt><b>rrdc_create_r2(const char *filename, unsigned long pdp_step, time_t last_up, int no_overwrite, const char **sources, const char *template, int argc, const char **argv)</b></dt> 
<dd>Create an RRD database in the daemon. <b>rrdc_create_r2</b> has the same parameters as <b>rrdc_create</b> with two added parameters of; &quot;sources&quot; and &quot;template&quot;. <p>where &quot;template&quot; is the file path to a RRD file template, with, the form defined in <b><a href="/docs/linux/man/1-rrdcreate/">rrdcreate</a></b>(1),</p> <p>The &quot;sources&quot; parameter defines series of file paths with data defined, to prefill the RRD with. See <b><a href="/docs/linux/man/1-rrdcreate/">rrdcreate</a></b>(1) for more details.</p> </dd> 
<dt><b>rrd_client_flush(rrd_client_t *client, const char *filename)</b></dt> 
 
<dt><b>rrdc_flush(const char *filename)</b></dt> 
<dd>flush the currently RRD cached in the daemon specified via &quot;filename&quot;.</dd> 
<dt><b>rrd_client_forget(rrd_client_t *client, const char *filename)</b></dt> 
 
<dt><b>rrdc_forget(const char *filename)</b></dt> 
<dd>Drop the cached data for the RRD file specified via &quot;filename&quot;.</dd> 
<dt><b>rrdc_flush_if_daemon(const char *daemon_addr, const char *filename)</b></dt> 
<dd>Flush the specified RRD given by &quot;filename&quot; only if the daemon &quot;daemon_addr&quot; is up and connected.</dd> 
<dt><b>rrd_client_fetch(rrd_client_t *client, const char *filename, const char *cf, time_t *ret_start, time_t *ret_end, unsigned long *ret_step, unsigned long *ret_ds_num, char ***ret_ds_names, rrd_value_t **ret_data)</b></dt> 
 
<dt><b>rrdc_fetch(const char *filename, const char *cf, time_t *ret_start, time_t *ret_end, unsigned long *ret_step, unsigned long *ret_ds_num, char ***ret_ds_names, rrd_value_t **ret_data)</b></dt> 
<dd>Perform a fetch operation on the specified RRD Database given be &quot;filename&quot;, where &quot;cf&quot; is the consolidation function, &quot;ret_start&quot; is the start time given by unix epoch, &quot;ret_end&quot; is the endtime. &quot;ret_step&quot; is the step size in seconds, &quot;ret_ds_num&quot; the number of data sources in the RRD, &quot;ret_ds_names&quot; the names of the data sources, and a pointer to an rrd_value_t object to shlep the data.</dd> 
<dt><b>rrdc_stats_get(rrd_client_t *client, rrdc_stats_t **ret_stats)</b></dt> 
 
<dt><b>rrdc_stats_get(rrdc_stats_t **ret_stats)</b></dt> 
<dd>Get stats from the connected daemon, via a linked list of the following structure:  <pre>    struct rrdc_stats_s {
        const char *name;
        uint16_t type;
        #define RRDC_STATS_TYPE_GAUGE   0x0001
        #define RRDC_STATS_TYPE_COUNTER 0x0002
        uint16_t flags;
        union {
            uint64_t counter;
            double   gauge;
        } value;
        struct rrdc_stats_s *next;
    };
    typedef struct rrdc_stats_s rrdc_stats_t;
    </pre> </dd> 
<dt><b>rrdc_stats_free(rrdc_stats_t *ret_stats)</b></dt> 
<dd>Free the stats struct allocated via <b>rrdc_stats_get</b>.</dd>
</dl> <h3>SEE ALSO</h3>
<p><b>rrcached</b>(1) <b><a href="/docs/linux/man/1-rrdfetch/">rrdfetch</a></b>(1) <b><a href="/docs/linux/man/1-rrdinfo/">rrdinfo</a></b>(1) <b><a href="/docs/linux/man/1-rrdlast/">rrdlast</a></b>(1) <b><a href="/docs/linux/man/1-rrdcreate/">rrdcreate</a></b>(1) <b><a href="/docs/linux/man/1-rrdupdate/">rrdupdate</a></b>(1) <b><a href="/docs/linux/man/1-rrdlast/">rrdlast</a></b>(1)</p> <h2>AUTHOR</h2>
<p>RRD Contributors &lt;rrd-developers@lists.oetiker.ch&gt;</p>
