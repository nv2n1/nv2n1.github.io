---

title: "libiperf(3)"
name: "libiperf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libiperf/"
description: "libiperf – API for iperf3 network throughput tester"
---

<p>libiperf – API for iperf3 network throughput tester</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iperf_api.h&gt;
-liperf</code></pre><h2>DESCRIPTION</h2>
<p>Libiperf gives you access to all the functionality of the iperf3 network testing tool. You can build it directly into your own program, instead of having to run it as a shell command.</p>
 <h2>CALLS</h2>
<p>Initialization / termination:</p>
<pre>    struct iperf_test *iperf_new_test();
    int iperf_defaults(struct iperf_test *t);
    void iperf_free_test(struct iperf_test *t);</pre>
<p>Setting test parameters:</p>
<pre>    void iperf_set_test_role( struct iperf_test *pt, char role );
    void iperf_set_test_bind_address( struct iperf_test *t, char *bind_address );
    void iperf_set_test_bind_dev( struct iperf_test *t, char *bind_dev );
    void iperf_set_test_server_hostname( struct iperf_test *t, char *server_host );
    void iperf_set_test_server_port( struct iperf_test *t, int server_port );
    void iperf_set_test_duration( struct iperf_test *t, int duration );
    void iperf_set_test_blksize( struct iperf_test *t, int blksize );
    void iperf_set_test_num_streams( struct iperf_test *t, int num_streams );
    void iperf_set_test_json_output( struct iperf_test *t, int json_output );
    void iperf_set_test_json_stream( struct iperf_test *t, int json_stream );
    int iperf_has_zerocopy( void );
    void iperf_set_test_zerocopy( struct iperf_test* t, int zerocopy );
    void iperf_set_test_tos( struct iperf_test* t, int tos );</pre>
<p>Authentication functions:</p>
<pre>    void iperf_set_test_client_username(struct iperf_test *ipt, char *client_username)
    void iperf_set_test_client_password(struct iperf_test *ipt, char *client_password)
    void iperf_set_test_client_rsa_pubkey(struct iperf_test *ipt, char *client_rsa_pubkey_base64)</pre>
<p>Running a test:</p>
<pre>    int iperf_run_client(struct iperf_test *);
    int iperf_run_server(struct iperf_test *);
    void iperf_reset_test(struct iperf_test *);</pre>
<p>Output:</p>
<pre>    FILE *iperf_get_test_outfile(struct iperf_test *);
    char* iperf_get_test_json_output_string(struct iperf_test *);</pre>
<p>Error reporting:</p>
<pre>    void iperf_err(struct iperf_test *t, const char *format, ...);
    char *iperf_strerror(int);
    extern int i_errno;</pre>
<p>This is not a complete list of the available calls. See the include file for more.</p>
 <h2>EXAMPLES</h2>
<p>Here's some sample code that runs an iperf client:</p>
<pre>    struct iperf_test *test;
    test = iperf_new_test();
    if ( test == NULL ) {
        fprintf( stderr, &quot;%s: failed to create test0, argv0 );
        exit( EXIT_FAILURE );
    }
    iperf_defaults( test );
    iperf_set_test_role( test, 'c' );
    iperf_set_test_server_hostname( test, host );
    iperf_set_test_server_port( test, port );
    if ( iperf_run_client( test ) &lt; 0 ) {
        fprintf( stderr, &quot;%s: error - %s0, argv0, iperf_strerror( i_errno ) );
        exit( EXIT_FAILURE );
    }
    iperf_free_test( test );</pre>
<p>And here's a server:</p>
<pre>    struct iperf_test *test;
    test = iperf_new_test();
    if ( test == NULL ) {
        fprintf( stderr, &quot;%s: failed to create test0, argv0 );
        exit( EXIT_FAILURE );
    }
    iperf_defaults( test );
    iperf_set_test_role( test, 's' );
    iperf_set_test_server_port( test, port );
    for (;;) {
        if ( iperf_run_server( test ) &lt; 0 )
            fprintf( stderr, &quot;%s: error - %s0, argv0, iperf_strerror( i_errn
o ) );
        iperf_reset_test( test );
    }
    iperf_free_test( test );</pre>
<p>These are not complete programs, just excerpts. The full runnable source code can be found in the examples subdirectory of the iperf3 source tree.</p>
 <h2>AUTHORS</h2>
<p>A list of the contributors to iperf3 can be found within the documentation located at <b>https://software.es.net/iperf/dev.html#authors</b>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iperf3/">iperf3</a>(1), https://software.es.net/iperf/</p>
