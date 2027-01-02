---
title: "YAHC(3)"
name: "yahc"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yahc/"
description: "YAHC – Yet another HTTP client"
---

<p>YAHC – Yet another HTTP client</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAHC qw/yahc_reinit_conn/;
    my @hosts = ('www.booking.com', 'www.google.com:80');
    my ($yahc, $yahc_storage) = YAHC-&gt;new({ host =&gt; \@hosts });
    $yahc-&gt;request({ path =&gt; '/', host =&gt; 'www.reddit.com' });
    $yahc-&gt;request({ path =&gt; '/', host =&gt; sub { 'www.reddit.com' } });
    $yahc-&gt;request({ path =&gt; '/', host =&gt; \@hosts });
    $yahc-&gt;request({ path =&gt; '/', callback =&gt; sub { ... } });
    $yahc-&gt;request({ path =&gt; '/' });
    $yahc-&gt;request({
        path =&gt; '/',
        callback =&gt; sub {
            yahc_reinit_conn($_[0], { host =&gt; 'www.newtarget.com' })
                if $_[0]-&gt;{response}{status} == 301;
        }
    });
    $yahc-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>YAHC is fast &amp; minimal low-level asynchronous HTTP client intended to be used where you control both the client and the server. Is especially suits cases where set of requests need to be executed against group of machines.</p>
<p>It is <b>NOT</b> a general HTTP user agent, it doesn't support redirects, proxies and any number of other advanced HTTP features like (in roughly descending order of feature completeness) LWP::UserAgent, WWW::Curl, HTTP::Tiny, HTTP::Lite or Furl. This library is basically one step above manually talking HTTP over sockets.</p>
<p>YAHC supports SSL and socket reuse (latter is in experimental mode).</p> <h2>STATE MACHINE</h2>
<p>Each YAHC connection goes through following list of states in its lifetime:</p>

<pre>                  +-----------------+
              +&lt;&lt;-|   INITIALIZED   &lt;-&lt;&lt;+
              v   +-----------------+   ^
              v           |             ^
              v   +-------v---------+   ^
              +&lt;&lt;-+   RESOLVE DNS   +-&gt;&gt;+
              v   +-----------------+   ^
              v           |             ^
              v   +-------v---------+   ^
              +&lt;&lt;-+    CONNECTING   +-&gt;&gt;+
              v   +-----------------+   ^
              v           |             ^
     Path in  v   +-------v---------+   ^  Retry
     case of  +&lt;&lt;-+    CONNECTED    +-&gt;&gt;+  logic
     failure  v   +-----------------+   ^  path
              v           |             ^
              v   +-------v---------+   ^
              +&lt;&lt;-+     WRITING     +-&gt;&gt;+
              v   +-----------------+   ^
              v           |             ^
              v   +-------v---------+   ^
              +&lt;&lt;-+     READING     +-&gt;&gt;+
              v   +-----------------+   ^
              v           |             ^
              v   +-------v---------+   ^
              +&gt;&gt;-&gt;   USER ACTION   +-&gt;&gt;+
                  +-----------------+
                          |
                  +-------v---------+
                  |    COMPLETED    |
                  +-----------------+
</pre>
<p>There are three paths of workflow:</p>
<dl> 
<dt>1) Normal execution (central line).</dt> 
<dd>In normal situation a connection after being initialized goes through state: <p>- RESOLVE DNS (not implemented)</p> <p>- CONNECTING - wait finishing of handshake</p> <p>- CONNECTED</p> <p>- WRITING - sending request body</p> <p>- READING - awaiting and reading response</p> <p>- USER ACTION - see below</p> <p>- COMPLETED - all done, this is terminal state</p> <p>SSL connection has extra state SSL_HANDSHAKE after CONNECTED state. State 'RESOLVE DNS' is not implemented yet.</p> </dd> 
<dt>2) Retry path (right line).</dt> 
<dd>In case of IO error during normal execution YAHC retries connection &quot;retries&quot; times. In practice this means that connection goes back to INITIALIZED state.</dd> 
<dt>3) Failure path (left line).</dt> 
<dd>If all retry attempts did not succeeded a connection goes to state 'USER ACTION' (see below).</dd>
</dl> <h3>State 'USER ACTION'</h3>
<p>'USER ACTION' state is called right before connection if going to enter 'COMPLETED' state (with either failed or successful results) and is meant to give a chance to user to interrupt the workflow.</p>
<p>'USER ACTION' state is entered in these circumstances:</p>
<ul> <li>HTTP response received. Note that non-200 responses are NOT treated as error.</li> <li>unsupported HTTP response is received (such as response without Content-Length header)</li> <li>retries limit reached</li> <li>lifetime timeout has expired</li> <li>provided callback has thrown exception</li> <li>internal error has occurred</li>
</ul>
<p>When a connection enters this state &quot;callback&quot; CodeRef is called:</p>

<pre>    $yahc-&gt;request({
        ...
        callback =&gt; sub {
            my (
                $conn,          # connection 'object'
                $error,         # one of YAHC::Error::* constants
                $strerror       # string representation of error
            ) = @_;
            # Note that fields in $conn-&gt;{response} are not reliable
            # if $error != YAHC::Error::NO_ERROR()
            # HTTP response is stored in $conn-&gt;{response}.
            # It can be also accessed via yahc_conn_response().
            my $response = $conn-&gt;{response};
            my $status = $response-&gt;{status};
            my $body = $response-&gt;{body};
        }
    });
</pre>
<p>If there was no IO error &quot;yahc_conn_response&quot; return &quot;HashRef&quot; representing response. It contains the following key-value pairs.</p>

<pre>    proto         =&gt; :Str
    status        =&gt; :StatusCode
    body          =&gt; :Str
    head          =&gt; :HashRef
</pre>
<p>In case of a error or non-200 HTTP response &quot;yahc_retry_conn&quot; or &quot;yahc_reinit_conn&quot; may be called to give the request more chances to complete successfully (for example by following redirects or providing new target hosts). Also, note that in case of a error data returned by &quot;yahc_conn_response&quot; cannot be trusted. For example, if an IO error happened during receiving HTTP body headers would state 200 response code.</p>
<p>YAHC lowercases headers names returned in &quot;head&quot;. This is done to comply with RFC which identify HTTP headers as case-insensitive.</p>
<p>In some cases connection cannot be retried anymore and callback is called for information purposes only. This case can be distinguished by $error having <b>YAHC::Error::TERMINAL_ERROR()</b> bit set. One can use &quot;yahc_terminal_error&quot; helper to detect such case.</p>
<p>Note that &quot;callback&quot; should NOT throw exception. If so the connection will be immediately closed.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This method creates YAHC object and accompanying storage object:</p>

<pre>    my ($yahc, $yahc_storage) = YAHC-&gt;new();
</pre>
<p>This is a radical way of solving all possible memleak because of cyclic references in callbacks. Since all references of callbacks are kept in $yahc_storage object it's fine to use YAHC object inside request callback:</p>

<pre>    my $yahc-&gt;request({
        callback =&gt; sub {
            $yahc-&gt;stop; # this is fine!!!
        },
    });
</pre>
<p>However, user has to guarantee that both $yahc and $yahc_storage objects are kept in the same scope. So, they will be destroyed at the same time.</p>
<p>&quot;new&quot; can be passed with all parameters supported by &quot;request&quot;. They will be inherited by all requests.</p>
<p>Additionally, &quot;new&quot; supports three parameters: &quot;socket_cache&quot;, &quot;account_for_signals&quot;, and &quot;loop&quot;.</p>
<p><i>socket_cache</i></p>
<p>&quot;socket_cache&quot; option controls socket reuse logic. By default socket cache is disabled. If user wants YAHC reuse sockets he should set &quot;socket_cache&quot; to a HashRef.</p>

<pre>    my ($yahc, $yahc_storage) = YAHC-&gt;new({ socket_cache =&gt; {} });
</pre>
<p>In this case YAHC maintains unused sockets keyed on &quot;join($;, $$, $host, $port, $scheme)&quot;. We use $; so we can use the &quot;$socket_cache-&gt;{$$, $host, $port, $scheme}&quot; idiom to access the cache.</p>
<p>It's up to user to control the cache. It's also up to user to set necessary request headers for keep-alive. YAHC does not cache socket in cases of an error, HTTP/1.0 and when server explicitly instructs to close connection (i.e. header 'Connection' = 'close').</p>
<p><i>loop</i></p>
<p>By default, each YAHC object will use its own EV eventloop. This is normally preferred since it allows for more accurate timing metrics.</p>
<p>However, if the process is already using an eventloop, having an inner loop means the outer one stays waiting until the inner one is done.</p>
<p>To get around this, one can specify the eventloop that YAHC will use:</p>

<pre>    my ($yahc, $storage) = YAHC-&gt;new({
        loop =&gt; EV::default_loop(), # use the default EV eventloop
    });
</pre>
<p>Using the above, YAHC will be sharing the same eventloop as everyone else, so some operations are now riskier and should be avoided; For example, in most scenarios &quot;account_for_signals&quot; should not be used alongside &quot;loop&quot;, as only whatever is entering the eventloop should set the signal handlers.</p>
<p><i>account_for_signals</i></p>
<p>Another parameter &quot;account_for_signals&quot; requires special attention! Here is why:</p>

<p>excerpt from EV documentation &lt;http://search.cpan.org/~mlehmann/EV-4.22/EV.pm#PERL_SIGNALS&gt;</p><p>While Perl signal handling (%SIG) is not affected by EV, the behaviour with EV is as the same as any other C library: Perl-signals will only be handled when Perl runs, which means your signal handler might be invoked only the next time an event callback is invoked.</p> <p>In practise this means that none of set %SIG handlers will be called until EV calls one of perl callbacks. Which, in some cases, may take a long time. By setting &quot;account_for_signals&quot; YAHC adds &quot;EV::check&quot; watcher with empty callback effectively making EV calling the callback on every iteration. The trickery comes at some performance cost. This is what EV documentation says about it:</p>

<p>... you can also force a watcher to be called on every event loop iteration by installing a EV::check watcher. This ensures that perl gets into control for a short time to handle any pending signals, and also ensures (slightly) slower overall operation.</p>
<p>So, if your code or the codes surrounding your code use %SIG handlers it's wise to set &quot;account_for_signals&quot;.</p> <h3>request</h3>
<pre>    protocol               =&gt; &quot;HTTP/1.1&quot;, # (or &quot;HTTP/1.0&quot;)
    scheme                 =&gt; &quot;http&quot; or &quot;https&quot;
    host                   =&gt; see below,
    port                   =&gt; ...,
    method                 =&gt; &quot;GET&quot;,
    path                   =&gt; &quot;/&quot;,
    query_string           =&gt; &quot;&quot;,
    head                   =&gt; [],
    body                   =&gt; &quot;&quot;,
    # timeouts
    connect_timeout        =&gt; undef,
    request_timeout        =&gt; undef,
    drain_timeout          =&gt; undef,
    lifetime_timeout       =&gt; undef,
    # burst control
    backoff_delay          =&gt; undef,
    # callbacks
    init_callback          =&gt; undef,
    connecting_callback    =&gt; undef,
    connected_callback     =&gt; undef,
    writing_callback       =&gt; undef,
    reading_callback       =&gt; undef,
    callback               =&gt; undef,
    # SSL options
    ssl_options            =&gt; {},
</pre>
<p>Notice how YAHC does not take a full URI string as input, you have to specify the individual parts of the URL. Users who need to parse an existing URI string to produce a request should use the URI module to do so.</p>
<p>For example, to send a request to &quot;http://example.com/flower?color=red&quot;, pass the following parameters:</p>

<pre>    $yach-&gt;request({
        host         =&gt; &quot;example.com&quot;,
        port         =&gt; &quot;80&quot;,
        path         =&gt; &quot;/flower&quot;,
        query_string =&gt; &quot;color=red&quot;
    });
</pre>
<p><i>request building</i></p>
<p>YAHC doesn't escape any values for you, it just passes them through as-is. You can easily produce invalid requests if e.g. any of these strings contain a newline, or aren't otherwise properly escaped.</p>
<p>Notice that you do not need to put the leading &quot;?&quot; character in the &quot;query_string&quot;. You do, however, need to properly &quot;uri_escape&quot; the content of &quot;query_string&quot;.</p>
<p>The value of &quot;head&quot; is an &quot;ArrayRef&quot; of key-value pairs instead of a &quot;HashRef&quot;, this way you can decide in which order the headers are sent, and you can send the same header name multiple times. For example:</p>

<pre>    head =&gt; [
        &quot;Content-Type&quot; =&gt; &quot;application/json&quot;,
        &quot;X-Requested-With&quot; =&gt; &quot;YAHC&quot;,
    ]
</pre>
<p>Will produce these request headers:</p>

<pre>    Content-Type: application/json
    X-Requested-With: YAHC
</pre>
<p><i>host</i></p>
<p>&quot;host&quot; parameter can accept one of following values:</p>

<pre>    1) string - represents target host. String may have following formats:
    hostname:port, ip:port.
    2) ArrayRef of strings - YAHC will cycle through items selecting new host
    for each attempt.
    3) CodeRef. The subroutine is invoked for each attempt and should at least
    return a string (hostname or IP address). It can also return array
    containing: ($host, $ip, $port, $scheme). This option effectively give a
    user control over host selection for retries. The CodeRef is passed with
    connection &quot;object&quot; which can be fed to yahc_conn_* family of functions.
</pre>
<p><i>timeouts</i></p>
<p>The value of &quot;connect_timeout&quot;, &quot;request_timeout&quot; and &quot;drain_timeout&quot; is in floating point seconds, and is used as the time limit for connecting to the host (reaching CONNECTED state), full request time (reaching COMPLETED state) and sending request to remote site (reaching READING state) respectively.</p>
<p>&quot;lifetime_timeout&quot; has special purpose. Its task is to provide upper bound timeout for a request lifetime. In other words, if a request comes with multiple retries &quot;connect_timeout&quot;, &quot;request_timeout&quot; and &quot;drain_timeout&quot; are per attempt. &quot;lifetime_timeout&quot; covers all attempts. If by the time &quot;lifetime_timeout&quot; expires a connection is not in COMPLETED state a error is generated. Note that after this error the connection cannot be retried anymore. So, it's forced to go to COMPLETED state.</p>
<p>The default value for all is &quot;undef&quot;, meaning no timeout limit.</p>
<p><i>backoff_delay</i></p>
<p>&quot;backoff_delay&quot; can be used to introduce delay between retries. This is a great way to avoid load spikes on server side. Following example creates new request which would be retried twice doing three attempts in total. Second and third attempts will be delay by one second each.</p>

<pre>    $yach-&gt;request({
        host          =&gt; &quot;example.com&quot;,
        retries       =&gt; 2,
        backoff_delay =&gt; 1,
    });
</pre>
<p>&quot;backoff_delay&quot; can be set in two ways:</p>

<pre>    1) floating point seconds - define constant delay between retires.
    2) CodeRef. The subroutine is invoked on each retry and should return
    floating point seconds. This option is useful for having exponentially
    growing delay or, for instance, jitted delays.
</pre>
<p>The default value is &quot;undef&quot;, meaning no delay.</p>
<p><i>callbacks</i></p>
<p>The value of &quot;init_callback&quot;, &quot;connecting_callback&quot;, &quot;connected_callback&quot;, &quot;writing_callback&quot;, &quot;reading_callback&quot; is a reference to a subroutine which is called upon reaching corresponding state. Any exception thrown in the subroutine will be ignored.</p>
<p>The value of &quot;callback&quot; defines main request callback which is called when a connection enters 'USER ACTION' state (see 'USER ACTION' state above).</p>
<p>Also see LIMITATIONS</p>
<p><i>ssl_options</i></p>
<p>Performing HTTPS requires the value of &quot;ssl_options&quot; extended by two parameters set to current hostname:</p>

<pre>        SSL_verifycn_name =&gt; $hostname,
        IO::Socket::SSL-&gt;can_client_sni ? ( SSL_hostname =&gt; $hostname ) : (),
</pre>
<p>Apart of this changes, the value is directly passed to &quot;IO::Socket::SSL::start_SSL()&quot;. For more details refer to IO::Socket::SSL documentation &lt;https://metacpan.org/pod/IO::Socket::SSL&gt;.</p> <h3>drop</h3>
<p>Given connection HashRef or conn_id move connection to COMPLETED state (avoiding 'USER ACTION' state) and drop it from internal pool. The function takes two parameters: first is either a connection id or connection HashRef. Second one is a boolean flag indicating whether connection's socket should closed or it might be reused.</p> <h3>run</h3>
<p>Start YAHC's loop. The loop stops when all connection complete.</p>
<p>Note that &quot;run&quot; can accept two extra parameters: until_state and list of connections. These two parameters tell YAHC to break the loop once specified connections reach desired state.</p>
<p>For example:</p>

<pre>    $yahc-&gt;run(YAHC::State::READING(), $conn_id);
</pre>
<p>Will loop until connection '$conn_id' move to state READING meaning that the data has been sent to remote side. In order to gather response one should later call:</p>

<pre>    $yahc-&gt;run(YAHC::State::COMPLETED(), $conn_id);
</pre>
<p>or simply:</p>

<pre>    $yahc-&gt;run();
</pre>
<p>Leaving list of connection empty makes YAHC waiting for all connection reaching needed until_state.</p>
<p>Note that waiting one particular connection to finish doesn't mean that others are not executed. Instead, all active connections are looped at the same time, but YAHC breaks the loop once waited connection reaches needed state.</p> <h3>run_once</h3>
<p>Same as run but with EV::RUN_ONCE set. For more details check &lt;https://metacpan.org/pod/EV&gt;</p> <h3>run_tick</h3>
<p>Same as run but with EV::RUN_NOWAIT set. For more details check &lt;https://metacpan.org/pod/EV&gt;</p> <h3>is_running</h3>
<p>Return true if YAHC is running, false otherwise.</p> <h3>loop</h3>
<p>Return underlying EV loop object.</p> <h3>break</h3>
<p>Break running EV loop if any.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>yahc_reinit_conn</h3>
<p>&quot;yahc_reinit_conn&quot; reinitialize given connection. The attempt counter is reset to 0. The function accepts HashRef as second argument. By passing it one can change host, port, scheme, body, head and others parameters. The format and meaning of these parameters is same as in &quot;request&quot; method.</p>
<p>One of use cases of &quot;yahc_reinit_conn&quot;, for example, is to handle redirects:</p>

<pre>    use YAHC qw/yahc_reinit_conn/;
    my ($yahc, $yahc_storage) = YAHC-&gt;new();
    $yahc-&gt;request({
        host =&gt; 'domain_which_returns_301.com',
        callback =&gt; sub {
            ...
            my $conn = $_[0];
            yahc_reinit_conn($conn, { host =&gt; 'www.newtarget.com' })
                if $_[0]-&gt;{response}{status} == 301;
            ...
        }
    });
    $yahc-&gt;run;
</pre>
<p>&quot;yahc_reinit_conn&quot; is meant to be called inside &quot;callback&quot; i.e. when connection is in 'USER ACTION' state.</p> <h3>yahc_retry_conn</h3>
<p>Retries given connection. &quot;yahc_retry_conn&quot; should be called only if &quot;yahc_conn_attempts_left&quot; returns positive value. Otherwise, it exits silently. The function accepts HashRef as second argument. By passing it one can change &quot;backoff_delay&quot; parameter. See docs for &quot;request&quot; for more details about &quot;backoff_delay&quot;.</p>
<p>Intended usage is to retry transient failures or to try different host:</p>

<pre>    use YAHC qw/
        yahc_retry_conn
        yahc_conn_attempts_left
    /;
    my ($yahc, $yahc_storage) = YAHC-&gt;new();
    $yahc-&gt;request({
        retries =&gt; 2,
        host =&gt; [ 'host1', 'host2' ],
        callback =&gt; sub {
            ...
            my $conn = $_[0];
            if ($_[0]-&gt;{response}{status} == 503 &amp;&amp; yahc_conn_attempts_left($conn)) {
                yahc_retry_conn($conn);
                return;
            }
            ...
        }
    });
    $yahc-&gt;run;
</pre>
<p>&quot;yahc_retry_conn&quot; is meant to be called inside &quot;callback&quot; similarly to &quot;yahc_reinit_conn&quot;.</p> <h3>yahc_conn_id</h3>
<p>Return id of given connection.</p> <h3>yahc_conn_state</h3>
<p>Return state of given connection.</p> <h3>yahc_conn_target</h3>
<p>Return selected host and port for current attempt for given connection. Format &quot;host:port&quot;. Default port values are omitted.</p> <h3>yahc_conn_url</h3>
<p>Same as &quot;yahc_conn_target&quot; but return full URL</p> <h3>yahc_conn_user_data</h3>
<p>Let user associate arbitrary data with a connection. Be aware of not creating cyclic reference!</p> <h3>yahc_conn_errors</h3>
<p>Return errors appeared in given connection. Note that the function returns all errors, not only ones happened during current attempt. Returned value is ArrayRef of ArrayRefs. Later one represents a error and contains following items:</p>

<pre>    error number (see YAHC::Error constants)
    error string
    ArrayRef of host, ip, port, scheme
    time when the error happened
    attempt when the error happened
</pre> <h3>yahc_conn_register_error</h3>
<p>&quot;yahc_conn_register_error&quot; adds new record in connection's error list. This functions is used internally for keeping track of all low-level errors during connection's lifetime. It can be also used by users for high-level errors such as 50x responses. The function takes $conn, $error which is one of &quot;YAHC::Error&quot; constants and error description. Error description can be passed in sprintf manner. For example:</p>

<pre>    $yahc-&gt;request({
        ...
        callback =&gt; sub {
            ...
            my $conn = $_[0];
            my $status = $conn-&gt;{response}{status} || 0;
            if ($status == 503 || $status == 504) {
                yahc_conn_register_error(
                    $conn,
                    YAHC::Error::RESPONSE_ERROR(),
                    &quot;server returned %d&quot;,
                    $status
                );
                yahc_retry_conn($conn);
                return;
            }
            ...
        }
    });
</pre> <h3>yahc_conn_last_error</h3>
<p>Return last error appeared in connection. See &quot;yahc_conn_errors&quot;.</p> <h3>yahc_terminal_error</h3>
<p>Given a error return 1 if the error has <b>YAHC::Error::TERMINAL_ERROR()</b> bit set. Otherwise return 0.</p> <h3>yahc_conn_timeline</h3>
<p>Return timeline of given connection. See more about timeline in description of &quot;new&quot; method.</p> <h3>yahc_conn_request</h3>
<p>Return request of given connection. See &quot;request&quot;.</p> <h3>yahc_conn_response</h3>
<p>Return response of given connection. See &quot;request&quot;.</p> <h3>yahc_conn_attempt</h3>
<p>Return current attempt starting from 1. The function can also return 0 if no attempts were made yet.</p> <h3>yahc_conn_attempts_left</h3>
<p>Return number of attempts left.</p> <h3>yahc_conn_socket_cache_id</h3>
<p>Return socket_cache id for given connection. Should be used to generate key for &quot;socket_cache&quot;. If connection is not initialized yet &quot;undef&quot; is returned.</p> <h2>ERRORS</h2>
<p>YAHC provides set of constants for errors. Each constant returns bitmask which can be used to detect presence of a particular error, for example, in &quot;callback&quot;. There is one exception: <b>YAHC::Error::NO_ERROR()</b> return 0 indicating no error during request execution.</p>
<p>Error handling code can look like following:</p>

<pre>    $yahc-&gt;request({
        ...
        callback =&gt; sub {
            my (
                $conn,          # connection 'object'
                $error,         # one of YAHC::Error::* constants
                $strerror       # string representation of error
            ) = @_;
            if ($error &amp; YAHC::Error::TIMEOUT()) {
                # A timeout has happened. Use one of YAHC::Error::*_TIMEOUT()
                # constants for more clarification
            } elsif ($error &amp; YAHC::Error::SSL_ERROR()) {
                # We had some issues with SSL. $error might have
                # YAHC::Error::READ_ERROR() or YAHC::Error::WRITE_ERROR()
                # indicating whether is was read or write error.
            } elsif (...) { # etc
            }
        }
    });
</pre>
<p>The list of error constants. The names are self-explanatory in many cases:</p>
<dl> 
<dt>&quot;YAHC::Error::NO_ERROR()&quot;</dt> 
<dd>Return value 0 (not a bitmask)&gt; meaning no error</dd> 
<dt>&quot;YAHC::Error::REQUEST_TIMEOUT()&quot;</dt> 
 
<dt>&quot;YAHC::Error::CONNECT_TIMEOUT()&quot;</dt> 
 
<dt>&quot;YAHC::Error::DRAIN_TIMEOUT()&quot;</dt> 
 
<dt>&quot;YAHC::Error::LIFETIME_TIMEOUT()&quot;</dt> 
 
<dt>&quot;YAHC::Error::TIMEOUT()&quot;</dt> 
 
<dt>&quot;YAHC::Error::RETRY_LIMIT()&quot;</dt> 
<dd>The connection has exhausted all available retries. This error is usually returned to &quot;callback&quot;. Check connection's errors via &quot;yahc_conn_errors&quot; to inspect the reasons of failures for each individual attempt.</dd> 
<dt>&quot;YAHC::Error::CONNECT_ERROR()&quot;</dt> 
 
<dt>&quot;YAHC::Error::READ_ERROR()&quot;</dt> 
 
<dt>&quot;YAHC::Error::WRITE_ERROR()&quot;</dt> 
 
<dt>&quot;YAHC::Error::SSL_ERROR()&quot;</dt> 
 
<dt>&quot;YAHC::Error::REQUEST_ERROR()&quot;</dt> 
<dd>not used</dd> 
<dt>&quot;YAHC::Error::RESPONSE_ERROR()&quot;</dt> 
<dd>Server returned unparsable response</dd> 
<dt>&quot;YAHC::Error::CALLBACK_ERROR()&quot;</dt> 
<dd>Usually represents exception in one of the callbacks</dd> 
<dt>&quot;YAHC::Error::TERMINAL_ERROR()&quot;</dt> 
<dd>This bit is set when connection cannot be retried anymore and is forced to complete</dd> 
<dt>&quot;YAHC::Error::INTERNAL_ERROR()&quot;</dt> 

</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/ikruglov/YAHC&gt;</p> <h2>NOTES</h2> <h3>UTF8 flag</h3>
<p>Note that YAHC has astonishing reduction in performance if any parameters participating in building HTTP message has UTF8 flag set. Those fields are &quot;protocol&quot;, &quot;host&quot;, &quot;port&quot;, &quot;method&quot;, &quot;path&quot;, &quot;query_string&quot;, &quot;head&quot;, &quot;body&quot; and maybe others.</p>
<p>Just one example (check scripts/utf8_test.pl for code). Simple HTTP request with 10MB of payload:</p>

<pre>    elapsed without utf8 flag: 0.039s
    elapsed with utf8 flag: 0.540s
</pre>
<p>Because of this YAHC warns if detected UTF8-flagged payload. The user needs to make sure that *all* data passed to YAHC is unflagged binary strings.</p> <h3>LIMITATIONS</h3>
<dl> 
<dt>•</dt> 
<dd>State 'RESOLVE DNS' is not implemented yet.</dd>
</dl> <h2>AUTHORS</h2>
<p>Ivan Kruglov &lt;ivan.kruglov@yahoo.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013-2017 Ivan Kruglov &quot;&lt;ivan.kruglov@yahoo.com&gt;&quot;.</p> <h2>ACKNOWLEDGMENT</h2>
<p>This module derived lots of ideas, code and docs from Hijk &lt;https://github.com/gugod/Hijk&gt;. This module was originally developed for Booking.com.</p> <h2>LICENCE</h2>
<p>The MIT License</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
