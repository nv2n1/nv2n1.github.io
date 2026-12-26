---
title: "varnish-counters(7)"
name: "varnish-counters"
section: "7"
letter: "v"
url: "/docs/linux/man/7-varnish-counters/"
description: "varnish-counters – Varnish counter field definitions"
---

<p>varnish-counters - Varnish counter field definitions</p> <h2>LCK – Lock Counters</h2> <p>Counters which track the activity in the different classes of mutex-locks.</p><p>The counts may be slightly wrong if there are more than one lock instantiated in each class (ie: .creat &gt; 1)</p>
<p><b>creat</b> – <i>counter</i> - debug</p> <p>Created locks</p><p><b>destroy</b> – <i>counter</i> - debug</p> <p>Destroyed locks</p><p><b>locks</b> – <i>counter</i> - debug</p> <p>Lock Operations</p><p><b>dbg_busy</b> – <i>counter</i> - debug</p> <p>Contended lock operations</p><p>If the <b>lck</b> debug bit is set: Lock operations which returned EBUSY on the first locking attempt.</p>
<p>If the <b>lck</b> debug bit is unset, this counter will never be incremented even if lock operations are contended.</p>
<p><b>dbg_try_fail</b> – <i>counter</i> - debug</p> <p>Contended trylock operations</p><p>If the <b>lck</b> debug bit is set: Trylock operations which returned EBUSY.</p>
<p>If the <b>lck</b> debug bit is unset, this counter will never be incremented even if lock operations are contended.</p>
<h2>MAIN – Main counters</h2>
<p><b>summs</b> – <i>counter</i> - debug</p> <p>stat summ operations</p><p>Number of times per-thread statistics were summed into the global counters.</p>
<p><b>uptime</b> – <i>counter</i> - info</p> <p>Child process uptime</p><p>How long the child process has been running.</p>
<p><b>sess_conn</b> – <i>counter</i> - info</p> <p>Sessions accepted</p><p>Count of sessions successfully accepted</p>
<p><b>sess_fail</b> – <i>counter</i> - info</p> <p>Session accept failures</p><p>Count of failures to accept TCP connection.</p>
<p>This counter is the sum of the sess_fail_* counters, which give more detailed information.</p>
<p><b>sess_fail_econnaborted</b> – <i>counter</i> - info</p> <p>Session accept failures: connection aborted</p><p>Detailed reason for sess_fail: Connection aborted by the client, usually harmless.</p>
<p><b>sess_fail_eintr</b> – <i>counter</i> - info</p> <p>Session accept failures: interrupted system call</p><p>Detailed reason for sess_fail: The accept() call was interrupted, usually harmless</p>
<p><b>sess_fail_emfile</b> – <i>counter</i> - info</p> <p>Session accept failures: too many open files</p><p>Detailed reason for sess_fail: No file descriptor was available. Consider raising RLIMIT_NOFILE (see ulimit -n).</p>
<p><b>sess_fail_ebadf</b> – <i>counter</i> - info</p> <p>Session accept failures: bad file descriptor</p><p>Detailed reason for sess_fail: The listen socket file descriptor was invalid. Should never happen.</p>
<p><b>sess_fail_enomem</b> – <i>counter</i> - info</p> <p>Session accept failures: not enough memory</p><p>Detailed reason for sess_fail: Most likely insufficient socket buffer memory. Should never happen</p>
<p><b>sess_fail_other</b> – <i>counter</i> - info</p> <p>Session accept failures: other</p><p>Detailed reason for sess_fail: neither of the above, see SessError log (varnishlog -g raw -i SessError).</p>
<p><b>client_req_400</b> – <i>counter</i> - info</p> <p>Client requests received, subject to 400 errors</p><p>400 means we couldn't make sense of the request, it was malformed in some drastic way.</p>
<p><b>client_req_417</b> – <i>counter</i> - info</p> <p>Client requests received, subject to 417 errors</p><p>417 means that something went wrong with an Expect: header.</p>
<p><b>client_req</b> – <i>counter</i> - info</p> <p>Good client requests received</p><p>The count of parseable client requests seen.</p>
<p><b>esi_req</b> – <i>counter</i> - info</p> <p>ESI subrequests</p><p>Number of ESI subrequests made.</p>
<p><b>cache_hit</b> – <i>counter</i> - info</p> <p>Cache hits</p><p>Count of cache hits. A cache hit indicates that an object has been delivered to a client without fetching it from a backend server.</p>
<p><b>cache_hit_grace</b> – <i>counter</i> - info</p> <p>Cache grace hits</p><p>Count of cache hits with grace. A cache hit with grace is a cache hit where the object is expired. Note that such hits are also included in the cache_hit counter.</p>
<p><b>cache_hitpass</b> – <i>counter</i> - info</p> <p>Cache hits for pass.</p><p>Count of hits for pass. A cache hit for pass indicates that Varnish is going to pass the request to the backend and this decision has been cached in it self. This counts how many times the cached decision is being used.</p>
<p><b>cache_hitmiss</b> – <i>counter</i> - info</p> <p>Cache hits for miss.</p><p>Count of hits for miss. A cache hit for miss indicates that Varnish is going to proceed as for a cache miss without request coalescing, and this decision has been cached. This counts how many times the cached decision is being used.</p>
<p><b>cache_miss</b> – <i>counter</i> - info</p> <p>Cache misses</p><p>Count of misses. A cache miss indicates the object was fetched from the backend before delivering it to the client.</p>
<p><b>beresp_uncacheable</b> – <i>counter</i> - info</p> <p>Uncacheable backend responses</p><p>Count of backend responses considered uncacheable.</p>
<p><b>beresp_shortlived</b> – <i>counter</i> - info</p> <p>Shortlived objects</p><p>Count of objects created with ttl+grace+keep shorter than the 'shortlived' runtime parameter.</p>
<p><b>backend_conn</b> – <i>counter</i> - info</p> <p>Backend conn. success</p><p>How many backend connections have successfully been established.</p>
<p><b>backend_unhealthy</b> – <i>counter</i> - info</p> <p>Backend conn. not attempted</p><p><b>backend_busy</b> – <i>counter</i> - info</p> <p>Backend conn. too many</p><p><b>backend_fail</b> – <i>counter</i> - info</p> <p>Backend conn. failures</p><p><b>backend_reuse</b> – <i>counter</i> - info</p> <p>Backend conn. reuses</p><p>Count of backend connection reuses. This counter is increased whenever we reuse a recycled connection.</p>
<p><b>backend_recycle</b> – <i>counter</i> - info</p> <p>Backend conn. recycles</p><p>Count of backend connection recycles. This counter is increased whenever we have a keep-alive connection that is put back into the pool of connections. It has not yet been used, but it might be, unless the backend closes it.</p>
<p><b>backend_retry</b> – <i>counter</i> - info</p> <p>Backend conn. retry</p><p><b>backend_wait</b> – <i>counter</i> - info</p> <p>Backend conn. waited in queue for a connection</p><p>Count of backend requests that waited in a backend_wait queue for a connection to become available. The size of a backend wait queue is defined by the backend wait_limit property. The wait queue is only used when max_connections to the backend are in use.</p>
<p><b>backend_wait_fail</b> – <i>counter</i> - info</p> <p>Backend conn. waited in queue and did not get a connection</p><p>Count of backend requests that waited in a backend_wait queue for a connection to become available and did not get one (timed out). The maximum time to wait in the queue is defined by the backend wait_timeout property.</p>
<p><b>fetch_head</b> – <i>counter</i> - info</p> <p>Fetch no body (HEAD)</p><p>beresp with no body because the request is HEAD.</p>
<p><b>fetch_length</b> – <i>counter</i> - info</p> <p>Fetch with Length</p><p>beresp.body with Content-Length.</p>
<p><b>fetch_chunked</b> – <i>counter</i> - info</p> <p>Fetch chunked</p><p>beresp.body with Chunked.</p>
<p><b>fetch_eof</b> – <i>counter</i> - info</p> <p>Fetch EOF</p><p>beresp.body with EOF.</p>
<p><b>fetch_bad</b> – <i>counter</i> - info</p> <p>Fetch bad T-E</p><p>beresp.body length/fetch could not be determined.</p>
<p><b>fetch_none</b> – <i>counter</i> - info</p> <p>Fetch no body</p><p>beresp.body empty</p>
<p><b>fetch_1xx</b> – <i>counter</i> - info</p> <p>Fetch no body (1xx)</p><p>beresp with no body because of 1XX response.</p>
<p><b>fetch_204</b> – <i>counter</i> - info</p> <p>Fetch no body (204)</p><p>beresp with no body because of 204 response.</p>
<p><b>fetch_304</b> – <i>counter</i> - info</p> <p>Fetch no body (304)</p><p>beresp with no body because of 304 response.</p>
<p><b>fetch_failed</b> – <i>counter</i> - info</p> <p>Fetch failed (all causes)</p><p>beresp fetch failed.</p>
<p><b>bgfetch_no_thread</b> – <i>counter</i> - info</p> <p>Background fetch failed (no thread)</p><p>A bgfetch triggered by a grace hit failed, no thread available.</p>
<p><b>pools</b> – <i>gauge</i> - info</p> <p>Number of thread pools</p><p>Number of thread pools. See also parameter thread_pools. NB: Presently pools cannot be removed once created.</p>
<p><b>threads</b> – <i>gauge</i> - info</p> <p>Total number of threads</p><p>Number of threads in all pools. See also parameters thread_pools, thread_pool_min and thread_pool_max.</p>
<p><b>threads_limited</b> – <i>counter</i> - info</p> <p>Threads hit max</p><p>Number of times more threads were needed, but limit was reached in a thread pool. See also parameter thread_pool_max.</p>
<p><b>threads_created</b> – <i>counter</i> - info</p> <p>Threads created</p><p>Total number of threads created in all pools.</p>
<p><b>threads_destroyed</b> – <i>counter</i> - info</p> <p>Threads destroyed</p><p>Total number of threads destroyed in all pools.</p>
<p><b>threads_failed</b> – <i>counter</i> - info</p> <p>Thread creation failed</p><p>Number of times creating a thread failed. See VSL::Debug for diagnostics. See also parameter thread_fail_delay.</p>
<p><b>thread_queue_len</b> – <i>gauge</i> - info</p> <p>Length of session queue</p><p>Length of session queue waiting for threads. NB: Only updates once per second. See also parameter thread_queue_limit.</p>
<p><b>busy_sleep</b> – <i>counter</i> - info</p> <p>Number of requests sent to sleep on busy objhdr</p><p>Number of requests sent to sleep without a worker thread because they found a busy object.</p>
<p><b>busy_wakeup</b> – <i>counter</i> - info</p> <p>Number of requests woken after sleep on busy objhdr</p><p>Number of requests taken off the busy object sleep list and rescheduled.</p>
<p><b>busy_killed</b> – <i>counter</i> - info</p> <p>Number of requests killed after sleep on busy objhdr</p><p>Number of requests killed from the busy object sleep list due to lack of resources.</p>
<p><b>sess_queued</b> – <i>counter</i> - info</p> <p>Sessions queued for thread</p><p>Number of times session was queued waiting for a thread. See also parameter thread_queue_limit.</p>
<p><b>sess_dropped</b> – <i>counter</i> - info</p> <p>Sessions dropped for thread</p><p>Number of times an HTTP/1 session was dropped because the queue was too long already. See also parameter thread_queue_limit.</p>
<p><b>req_dropped</b> – <i>counter</i> - info</p> <p>Requests dropped</p><p>Number of times an HTTP/2 stream was refused because the queue was too long already. See also parameter thread_queue_limit.</p>
<p><b>req_reset</b> – <i>counter</i> - info</p> <p>Requests reset</p><p>Number of times a client left before the VCL processing of its requests completed. For HTTP/2 sessions, either the stream was reset by an RST_STREAM frame from the client, or a stream or connection error occurred.</p>
<p><b>n_object</b> – <i>gauge</i> - info</p> <p>object structs made</p><p>Approximate number of HTTP objects (headers + body, if present) in the cache.</p>
<p><b>n_vampireobject</b> – <i>gauge</i> - diag</p> <p>unresurrected objects</p><p>Number of unresurrected objects</p>
<p><b>n_objectcore</b> – <i>gauge</i> - info</p> <p>objectcore structs made</p><p>Approximate number of object metadata elements in the cache. Each object needs an objectcore, extra objectcores are for hit-for-miss, hit-for-pass and busy objects.</p>
<p><b>n_objecthead</b> – <i>gauge</i> - info</p> <p>objecthead structs made</p><p>Approximate number of different hash entries in the cache.</p>
<p><b>n_backend</b> – <i>gauge</i> - info</p> <p>Number of backends</p><p>Number of backends known to us.</p>
<p><b>n_expired</b> – <i>counter</i> - info</p> <p>Number of expired objects</p><p>Number of objects that expired from cache because of old age.</p>
<p><b>n_superseded</b> – <i>counter</i> - diag</p> <p>Number of superseded objects</p><p>Number of times an object was superseded by a new one.</p>
<p><b>n_lru_nuked</b> – <i>counter</i> - info</p> <p>Number of LRU nuked objects</p><p>How many objects have been forcefully evicted from storage to make room for a new object.</p>
<p><b>n_lru_moved</b> – <i>counter</i> - diag</p> <p>Number of LRU moved objects</p><p>Number of move operations done on the LRU list.</p>
<p><b>n_lru_limited</b> – <i>counter</i> - info</p> <p>Reached nuke_limit</p><p>Number of times more storage space were needed, but limit was reached in a nuke_limit. See also parameter nuke_limit.</p>
<p><b>losthdr</b> – <i>counter</i> - info</p> <p>HTTP header overflows</p><p><b>s_sess</b> – <i>counter</i> - info</p> <p>Total sessions seen</p><p><b>n_pipe</b> – <i>gauge</i> - info</p> <p>Number of ongoing pipe sessions</p><p><b>pipe_limited</b> – <i>counter</i> - info</p> <p>Pipes hit pipe_sess_max</p><p>Number of times more pipes were needed, but the limit was reached. See also parameter pipe_sess_max.</p>
<p><b>s_pipe</b> – <i>counter</i> - info</p> <p>Total pipe sessions seen</p><p><b>s_pass</b> – <i>counter</i> - info</p> <p>Total pass-ed requests seen</p><p><b>s_fetch</b> – <i>counter</i> - info</p> <p>Total backend fetches initiated</p><p>Total backend fetches initiated, including background fetches.</p>
<p><b>s_bgfetch</b> – <i>counter</i> - info</p> <p>Total backend background fetches initiated</p><p><b>s_synth</b> – <i>counter</i> - info</p> <p>Total synthetic responses made</p><p><b>s_req_hdrbytes</b> – <i>counter</i> - info</p> <p>Request header bytes</p><p>Total request header bytes received</p>
<p><b>s_req_bodybytes</b> – <i>counter</i> - info</p> <p>Request body bytes</p><p>Total request body bytes received</p>
<p><b>s_resp_hdrbytes</b> – <i>counter</i> - info</p> <p>Response header bytes</p><p>Total response header bytes transmitted</p>
<p><b>s_resp_bodybytes</b> – <i>counter</i> - info</p> <p>Response body bytes</p><p>Total response body bytes transmitted</p>
<p><b>s_pipe_hdrbytes</b> – <i>counter</i> - info</p> <p>Pipe request header bytes</p><p>Total request bytes received for piped sessions</p>
<p><b>s_pipe_in</b> – <i>counter</i> - info</p> <p>Piped bytes from client</p><p>Total number of bytes forwarded from clients in pipe sessions</p>
<p><b>s_pipe_out</b> – <i>counter</i> - info</p> <p>Piped bytes to client</p><p>Total number of bytes forwarded to clients in pipe sessions</p>
<p><b>sess_closed</b> – <i>counter</i> - info</p> <p>Session Closed</p><p><b>sess_closed_err</b> – <i>counter</i> - info</p> <p>Session Closed with error</p><p>Total number of sessions closed with errors. See sc_* diag counters for detailed breakdown</p>
<p><b>sess_readahead</b> – <i>counter</i> - info</p> <p>Session Read Ahead</p><p><b>sess_herd</b> – <i>counter</i> - diag</p> <p>Session herd</p><p>Number of times the timeout_linger triggered</p>
<p><b>sc_rem_close</b> – <i>counter</i> - diag</p> <p>Session OK REM_CLOSE</p><p>Number of session closes with REM_CLOSE (Client Closed)</p>
<p><b>sc_req_close</b> – <i>counter</i> - diag</p> <p>Session OK REQ_CLOSE</p><p>Number of session closes with REQ_CLOSE (Client requested close)</p>
<p><b>sc_req_http10</b> – <i>counter</i> - diag</p> <p>Session Err REQ_HTTP10</p><p>Number of session closes with Error REQ_HTTP10 (Proto &lt; HTTP/1.1)</p>
<p><b>sc_rx_bad</b> – <i>counter</i> - diag</p> <p>Session Err RX_BAD</p><p>Number of session closes with Error RX_BAD (Received bad req/resp)</p>
<p><b>sc_rx_body</b> – <i>counter</i> - diag</p> <p>Session Err RX_BODY</p><p>Number of session closes with Error RX_BODY (Failure receiving req.body)</p>
<p><b>sc_rx_junk</b> – <i>counter</i> - diag</p> <p>Session Err RX_JUNK</p><p>Number of session closes with Error RX_JUNK (Received junk data)</p>
<p><b>sc_rx_overflow</b> – <i>counter</i> - diag</p> <p>Session Err RX_OVERFLOW</p><p>Number of session closes with Error RX_OVERFLOW (Received buffer overflow)</p>
<p><b>sc_rx_timeout</b> – <i>counter</i> - diag</p> <p>Session Err RX_TIMEOUT</p><p>Number of session closes with Error RX_TIMEOUT (Receive timeout)</p>
<p><b>sc_rx_close_idle</b> – <i>counter</i> - diag</p> <p>Session Err RX_CLOSE_IDLE</p><p>Number of session closes with Error RX_CLOSE_IDLE: timeout_idle has been exceeded while waiting for a client request.</p>
<p><b>sc_tx_pipe</b> – <i>counter</i> - diag</p> <p>Session OK TX_PIPE</p><p>Number of session closes with TX_PIPE (Piped transaction)</p>
<p><b>sc_tx_error</b> – <i>counter</i> - diag</p> <p>Session Err TX_ERROR</p><p>Number of session closes with Error TX_ERROR (Error transaction)</p>
<p><b>sc_tx_eof</b> – <i>counter</i> - diag</p> <p>Session OK TX_EOF</p><p>Number of session closes with TX_EOF (EOF transmission)</p>
<p><b>sc_resp_close</b> – <i>counter</i> - diag</p> <p>Session OK RESP_CLOSE</p><p>Number of session closes with RESP_CLOSE (Backend/VCL requested close)</p>
<p><b>sc_overload</b> – <i>counter</i> - diag</p> <p>Session Err OVERLOAD</p><p>Number of session closes with Error OVERLOAD (Out of some resource)</p>
<p><b>sc_pipe_overflow</b> – <i>counter</i> - diag</p> <p>Session Err PIPE_OVERFLOW</p><p>Number of session closes with Error PIPE_OVERFLOW (Session pipe overflow)</p>
<p><b>sc_range_short</b> – <i>counter</i> - diag</p> <p>Session Err RANGE_SHORT</p><p>Number of session closes with Error RANGE_SHORT (Insufficient data for range)</p>
<p><b>sc_req_http20</b> – <i>counter</i> - diag</p> <p>Session Err REQ_HTTP20</p><p>Number of session closes with Error REQ_HTTP20 (HTTP2 not accepted)</p>
<p><b>sc_vcl_failure</b> – <i>counter</i> - diag</p> <p>Session Err VCL_FAILURE</p><p>Number of session closes with Error VCL_FAILURE (VCL failure)</p>
<p><b>sc_rapid_reset</b> – <i>counter</i> - diag</p> <p>Session Err RAPID_RESET</p><p>Number of times we failed an http/2 session because it hit its configured limits for the number of permitted rapid stream resets.</p>
<p><b>sc_bankrupt</b> – <i>counter</i> - diag</p> <p>Session Err BANKRUPT</p><p>Number of times we failed an http/2 session because all the streams were waiting for their windows to be credited when h2_window_timeout triggered.</p>
<p><b>client_resp_500</b> – <i>counter</i> - diag</p> <p>Delivery failed due to insufficient workspace.</p><p>Number of times we failed a response due to running out of workspace memory during delivery.</p>
<p><b>ws_backend_overflow</b> – <i>counter</i> - diag</p> <p>workspace_backend overflows</p><p>Number of times we ran out of space in workspace_backend.</p>
<p><b>ws_client_overflow</b> – <i>counter</i> - diag</p> <p>workspace_client overflows</p><p>Number of times we ran out of space in workspace_client.</p>
<p><b>ws_thread_overflow</b> – <i>counter</i> - diag</p> <p>workspace_thread overflows</p><p>Number of times we ran out of space in workspace_thread.</p>
<p><b>ws_session_overflow</b> – <i>counter</i> - diag</p> <p>workspace_session overflows</p><p>Number of times we ran out of space in workspace_session.</p>
<p><b>shm_records</b> – <i>counter</i> - diag</p> <p>SHM records</p><p>Number of log records written to the shared memory log.</p>
<p><b>shm_writes</b> – <i>counter</i> - diag</p> <p>SHM writes</p><p>Number of individual writes to the shared memory log. A single write may batch multiple records for buffered tasks.</p>
<p><b>shm_flushes</b> – <i>counter</i> - diag</p> <p>SHM flushes due to overflow</p><p>Number of writes performed before the end of a buffered task because adding a record to a batch would exceed vsl_buffer.</p>
<p><b>shm_cont</b> – <i>counter</i> - diag</p> <p>SHM lock contention</p><p>Number of times a write had to wait for the lock.</p>
<p><b>shm_cycles</b> – <i>counter</i> - diag</p> <p>SHM cycles through VSL space</p><p>Number of times a write of log records would reach past the end of the shared memory log, cycling back to the beginning.</p>
<p><b>shm_bytes</b> – <i>counter</i> - diag</p> <p>SHM bytes</p><p>Number of bytes written to the shared memory log.</p>
<p><b>backend_req</b> – <i>counter</i> - info</p> <p>Backend requests made</p><p><b>n_vcl</b> – <i>gauge</i> - info</p> <p>Number of loaded VCLs in total</p><p><b>n_vcl_avail</b> – <i>gauge</i> - diag</p> <p>Number of VCLs available</p><p><b>n_vcl_discard</b> – <i>gauge</i> - diag</p> <p>Number of discarded VCLs</p><p><b>vcl_fail</b> – <i>counter</i> - info</p> <p>VCL failures</p><p>Count of failures which prevented VCL from completing.</p>
<p><b>bans</b> – <i>gauge</i> - info</p> <p>Count of bans</p><p>Number of all bans in system, including bans superseded by newer bans and bans already checked by the ban-lurker.</p>
<p><b>bans_completed</b> – <i>gauge</i> - diag</p> <p>Number of bans marked 'completed'</p><p>Number of bans which are no longer active, either because they got checked by the ban-lurker or superseded by newer identical bans.</p>
<p><b>bans_obj</b> – <i>gauge</i> - diag</p> <p>Number of bans using obj.*</p><p>Number of bans which use obj.* variables. These bans can possibly be washed by the ban-lurker.</p>
<p><b>bans_req</b> – <i>gauge</i> - diag</p> <p>Number of bans using req.*</p><p>Number of bans which use req.* variables. These bans cannot be washed by the ban-lurker.</p>
<p><b>bans_added</b> – <i>counter</i> - diag</p> <p>Bans added</p><p>Counter of bans added to ban list.</p>
<p><b>bans_deleted</b> – <i>counter</i> - diag</p> <p>Bans deleted</p><p>Counter of bans deleted from ban list.</p>
<p><b>bans_tested</b> – <i>counter</i> - diag</p> <p>Bans tested against objects (lookup)</p><p>Count of how many bans and objects have been tested against each other during hash lookup.</p>
<p><b>bans_obj_killed</b> – <i>counter</i> - diag</p> <p>Objects killed by bans (lookup)</p><p>Number of objects killed by bans during object lookup.</p>
<p><b>bans_lurker_tested</b> – <i>counter</i> - diag</p> <p>Bans tested against objects (lurker)</p><p>Count of how many bans and objects have been tested against each other by the ban-lurker.</p>
<p><b>bans_tests_tested</b> – <i>counter</i> - diag</p> <p>Ban tests tested against objects (lookup)</p><p>Count of how many tests and objects have been tested against each other during lookup. 'ban req.url == foo &amp;&amp; req.http.host == bar' counts as one in 'bans_tested' and as two in 'bans_tests_tested'</p>
<p><b>bans_lurker_tests_tested</b> – <i>counter</i> - diag</p> <p>Ban tests tested against objects (lurker)</p><p>Count of how many tests and objects have been tested against each other by the ban-lurker. 'ban req.url == foo &amp;&amp; req.http.host == bar' counts as one in 'bans_tested' and as two in 'bans_tests_tested'</p>
<p><b>bans_lurker_obj_killed</b> – <i>counter</i> - diag</p> <p>Objects killed by bans (lurker)</p><p>Number of objects killed by the ban-lurker.</p>
<p><b>bans_lurker_obj_killed_cutoff</b> – <i>counter</i> - diag</p> <p>Objects killed by bans for cutoff (lurker)</p><p>Number of objects killed by the ban-lurker to keep the number of bans below ban_cutoff.</p>
<p><b>bans_dups</b> – <i>counter</i> - diag</p> <p>Bans superseded by other bans</p><p>Count of bans replaced by later identical bans.</p>
<p><b>bans_lurker_contention</b> – <i>counter</i> - diag</p> <p>Lurker gave way for lookup</p><p>Number of times the ban-lurker had to wait for lookups.</p>
<p><b>bans_persisted_bytes</b> – <i>gauge</i> - diag</p> <p>Bytes used by the persisted ban lists</p><p>Number of bytes used by the persisted ban lists.</p>
<p><b>bans_persisted_fragmentation</b> – <i>gauge</i> - diag</p> <p>Extra bytes in persisted ban lists due to fragmentation</p><p>Number of extra bytes accumulated through dropped and completed bans in the persistent ban lists.</p>
<p><b>n_purges</b> – <i>counter</i> - info</p> <p>Number of purge operations executed</p><p><b>n_obj_purged</b> – <i>counter</i> - info</p> <p>Number of purged objects</p><p><b>exp_mailed</b> – <i>counter</i> - diag</p> <p>Number of objects mailed to expiry thread</p><p>Number of objects mailed to expiry thread for handling.</p>
<p><b>exp_received</b> – <i>counter</i> - diag</p> <p>Number of objects received by expiry thread</p><p>Number of objects received by expiry thread for handling.</p>
<p><b>hcb_nolock</b> – <i>counter</i> - debug</p> <p>HCB Lookups without lock</p><p><b>hcb_lock</b> – <i>counter</i> - debug</p> <p>HCB Lookups with lock</p><p><b>hcb_insert</b> – <i>counter</i> - debug</p> <p>HCB Inserts</p><p><b>esi_errors</b> – <i>counter</i> - diag</p> <p>ESI parse errors (unlock)</p><p><b>esi_warnings</b> – <i>counter</i> - diag</p> <p>ESI parse warnings (unlock)</p><p><b>vmods</b> – <i>gauge</i> - info</p> <p>Loaded VMODs</p><p><b>n_gzip</b> – <i>counter</i> - info</p> <p>Gzip operations</p><p><b>n_gunzip</b> – <i>counter</i> - info</p> <p>Gunzip operations</p><p><b>n_test_gunzip</b> – <i>counter</i> - info</p> <p>Test gunzip operations</p><p>Those operations occur when Varnish receives a compressed object from a backend. They are done to verify the gzip stream while it's inserted in storage.</p>
<p><b>http1_iovs_flush</b> – <i>counter</i> - info</p> <p>Premature iovec flushes</p><p>Number of additional writes performed on HTTP1 connections because the number of IO vectors was too small to submit all possible IO in one go. This number is configured through the <b>http1_iovs</b> parameter for client connections and implicitly defined by the amount of free workspace for backend connections.</p>
<h2>MEMPOOL – Memory Pool Counters</h2>
<p><b>live</b> – <i>gauge</i> - debug</p> <p>In use</p><p><b>pool</b> – <i>gauge</i> - debug</p> <p>In Pool</p><p><b>sz_wanted</b> – <i>gauge</i> - debug</p> <p>Size requested</p><p><b>sz_actual</b> – <i>gauge</i> - debug</p> <p>Size allocated</p><p><b>allocs</b> – <i>counter</i> - debug</p> <p>Allocations</p><p><b>frees</b> – <i>counter</i> - debug</p> <p>Frees</p><p><b>recycle</b> – <i>counter</i> - debug</p> <p>Recycled from pool</p><p><b>timeout</b> – <i>counter</i> - debug</p> <p>Timed out from pool</p><p><b>toosmall</b> – <i>counter</i> - debug</p> <p>Too small to recycle</p><p><b>surplus</b> – <i>counter</i> - debug</p> <p>Too many for pool</p><p><b>randry</b> – <i>counter</i> - debug</p> <p>Pool ran dry</p><h2>MGT – Management Process Counters</h2>
<p><b>uptime</b> – <i>counter</i> - info</p> <p>Management process uptime</p><p>Uptime in seconds of the management process</p>
<p><b>child_start</b> – <i>counter</i> - diag</p> <p>Child process started</p><p>Number of times the child process has been started</p>
<p><b>child_exit</b> – <i>counter</i> - diag</p> <p>Child process normal exit</p><p>Number of times the child process has been cleanly stopped</p>
<p><b>child_stop</b> – <i>counter</i> - diag</p> <p>Child process unexpected exit</p><p>Number of times the child process has exited with an unexpected return code</p>
<p><b>child_died</b> – <i>counter</i> - diag</p> <p>Child process died (signal)</p><p>Number of times the child process has died due to signals</p>
<p><b>child_dump</b> – <i>counter</i> - diag</p> <p>Child process core dumped</p><p>Number of times the child process has produced core dumps</p>
<p><b>child_panic</b> – <i>counter</i> - diag</p> <p>Child process panic</p><p>Number of times the management process has caught a child panic</p>
<h2>SMA – Malloc Stevedore Counters</h2>
<p><b>c_req</b> – <i>counter</i> - info</p> <p>Allocator requests</p><p>Number of times the storage has been asked to provide a storage segment.</p>
<p><b>c_fail</b> – <i>counter</i> - info</p> <p>Allocator failures</p><p>Number of times the storage has failed to provide a storage segment.</p>
<p><b>c_bytes</b> – <i>counter</i> - info</p> <p>Bytes allocated</p><p>Number of total bytes allocated by this storage.</p>
<p><b>c_freed</b> – <i>counter</i> - info</p> <p>Bytes freed</p><p>Number of total bytes returned to this storage.</p>
<p><b>g_alloc</b> – <i>gauge</i> - info</p> <p>Allocations outstanding</p><p>Number of storage allocations outstanding.</p>
<p><b>g_bytes</b> – <i>gauge</i> - info</p> <p>Bytes outstanding</p><p>Number of bytes allocated from the storage.</p>
<p><b>g_space</b> – <i>gauge</i> - info</p> <p>Bytes available</p><p>Number of bytes left in the storage.</p>
<h2>SMF – File Stevedore Counters</h2>
<p><b>c_req</b> – <i>counter</i> - info</p> <p>Allocator requests</p><p>Number of times the storage has been asked to provide a storage segment.</p>
<p><b>c_fail</b> – <i>counter</i> - info</p> <p>Allocator failures</p><p>Number of times the storage has failed to provide a storage segment.</p>
<p><b>c_bytes</b> – <i>counter</i> - info</p> <p>Bytes allocated</p><p>Number of total bytes allocated by this storage.</p>
<p><b>c_freed</b> – <i>counter</i> - info</p> <p>Bytes freed</p><p>Number of total bytes returned to this storage.</p>
<p><b>g_alloc</b> – <i>gauge</i> - info</p> <p>Allocations outstanding</p><p>Number of storage allocations outstanding.</p>
<p><b>g_bytes</b> – <i>gauge</i> - info</p> <p>Bytes outstanding</p><p>Number of bytes allocated from the storage.</p>
<p><b>g_space</b> – <i>gauge</i> - info</p> <p>Bytes available</p><p>Number of bytes left in the storage.</p>
<p><b>g_smf</b> – <i>gauge</i> - info</p> <p>N struct smf</p><p><b>g_smf_frag</b> – <i>gauge</i> - info</p> <p>N small free smf</p><p><b>g_smf_large</b> – <i>gauge</i> - info</p> <p>N large free smf</p><h2>SMU – Umem Stevedore Counters</h2>
<p><b>c_req</b> – <i>counter</i> - info</p> <p>Allocator requests</p><p>Number of times the storage has been asked to provide a storage segment.</p>
<p><b>c_fail</b> – <i>counter</i> - info</p> <p>Allocator failures</p><p>Number of times the storage has failed to provide a storage segment.</p>
<p><b>c_bytes</b> – <i>counter</i> - info</p> <p>Bytes allocated</p><p>Number of total bytes allocated by this storage.</p>
<p><b>c_freed</b> – <i>counter</i> - info</p> <p>Bytes freed</p><p>Number of total bytes returned to this storage.</p>
<p><b>g_alloc</b> – <i>gauge</i> - info</p> <p>Allocations outstanding</p><p>Number of storage allocations outstanding.</p>
<p><b>g_bytes</b> – <i>gauge</i> - info</p> <p>Bytes outstanding</p><p>Number of bytes allocated from the storage.</p>
<p><b>g_space</b> – <i>gauge</i> - info</p> <p>Bytes available</p><p>Number of bytes left in the storage.</p>
<h2>VBE – Backend Counters</h2>
<p><b>happy</b> – <i>bitmap</i> - info</p> <p>Happy health probes</p><p>Represents the last probe results as a bitmap. Happy probes are bits set to 1, and the unhappy ones are set to 0. The highest bits represent the oldest probes.</p>
<p><b>bereq_hdrbytes</b> – <i>counter</i> - info</p> <p>Request header bytes</p><p>Total backend request header bytes sent</p>
<p><b>bereq_bodybytes</b> – <i>counter</i> - info</p> <p>Request body bytes</p><p>Total backend request body bytes sent</p>
<p><b>beresp_hdrbytes</b> – <i>counter</i> - info</p> <p>Response header bytes</p><p>Total backend response header bytes received</p>
<p><b>beresp_bodybytes</b> – <i>counter</i> - info</p> <p>Response body bytes</p><p>Total backend response body bytes received</p>
<p><b>pipe_hdrbytes</b> – <i>counter</i> - info</p> <p>Pipe request header bytes</p><p>Total request bytes sent for piped sessions</p>
<p><b>pipe_out</b> – <i>counter</i> - info</p> <p>Piped bytes to backend</p><p>Total number of bytes forwarded to backend in pipe sessions</p>
<p><b>pipe_in</b> – <i>counter</i> - info</p> <p>Piped bytes from backend</p><p>Total number of bytes forwarded from backend in pipe sessions</p>
<p><b>conn</b> – <i>gauge</i> - info</p> <p>Concurrent connections used</p><p>The number of currently used connections to the backend. This number is always less or equal to the number of connections to the backend (as, for example shown as ESTABLISHED for TCP connections in netstat) due to connection pooling.</p>
<p><b>req</b> – <i>counter</i> - info</p> <p>Backend requests sent</p><p><b>unhealthy</b> – <i>counter</i> - info</p> <p>Fetches not attempted due to backend being unhealthy</p><p><b>busy</b> – <i>counter</i> - info</p> <p>Fetches not attempted due to backend being busy</p><p>Number of times the max_connections limit was reached</p>
<p><b>fail</b> – <i>counter</i> - info</p> <p>Connections failed</p><p>Counter of failed opens. Detailed reasons are given in the fail_* counters (DIAG level) and in the log under the FetchError tag.</p>
<p>This counter is the sum of all detailed fail_* counters.</p>
<p>All fail_* counters may be slightly inaccurate for efficiency.</p>
<p><b>fail_eacces</b> – <i>counter</i> - diag</p> <p>Connections failed with EACCES or EPERM</p><p><b>fail_eaddrnotavail</b> – <i>counter</i> - diag</p> <p>Connections failed with EADDRNOTAVAIL</p><p><b>fail_econnrefused</b> – <i>counter</i> - diag</p> <p>Connections failed with ECONNREFUSED</p><p><b>fail_enetunreach</b> – <i>counter</i> - diag</p> <p>Connections failed with ENETUNREACH</p><p><b>fail_etimedout</b> – <i>counter</i> - diag</p> <p>Connections failed ETIMEDOUT</p><p><b>fail_other</b> – <i>counter</i> - diag</p> <p>Connections failed for other reason</p><p><b>helddown</b> – <i>counter</i> - diag</p> <p>Connection opens not attempted</p><p>Connections not attempted during the backend_local_error_holddown or backend_remote_error_holddown interval after a fundamental connection issue.</p>
<h2>WAITER – Waiter counters</h2>
<p><b>conns</b> – <i>gauge</i> - debug</p> <p>Number of idle connections</p><p>Number of idle connections being waited over.</p>
<p><b>remclose</b> – <i>counter</i> - debug</p> <p>Number of idle connections closed by peer</p><p>Number of idle connections that experienced closure by peer while being waited for.</p>
<p><b>timeout</b> – <i>counter</i> - debug</p> <p>Number of idle connections timeout</p><p>Number of idle connections that experienced a timeout event while being waited for.</p>
<p><b>action</b> – <i>counter</i> - debug</p> <p>Number of idle connections read events</p><p>Number of idle connections that experienced a read event while being waited for.</p>
<h2>AUTHORS</h2>
<p>This man page was written by Lasse Karstensen, using content from vsc2rst written by Tollef Fog Heen.</p>
