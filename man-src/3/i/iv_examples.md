---

title: "iv_examples(3)"
name: "iv_examples"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_examples/"
description: "iv_examples – ivykis examples"
---

<p>iv_examples – ivykis examples</p> <h2>EXAMPLE</h2>
<p>ivykis is initialised by calling <b><a href="/docs/linux/man/3-iv_init/">iv_init</a></b>(3). This function is the first function to call when dealing with ivykis -- it has to be called before registering file descriptors or timers.</p>
<p>The ivykis main event loop is started by calling <b><a href="/docs/linux/man/3-iv_main/">iv_main</a></b>(3). This function generally does not return, except when <b><a href="/docs/linux/man/3-iv_quit/">iv_quit</a></b>(3) is called somewhere during execution of the program.</p>
<p>An application asks ivykis to monitor a certain file descriptor by filling out a structure of type 'struct iv_fd' with a file descriptor number and a callback function, and calling the function iv_fd_register.</p>
<p>The first example program waits for data from standard input, and writes a message to standard out whenever something is received:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;iv.h&gt;
struct iv_fd fd_stdin;
static void callback(void *dummy)
{
        char buf[1024];
        int len;
        len = read(fd_stdin.fd, buf, sizeof(buf));
        if (len &lt;= 0) {
                if (len &lt; 0) {
                        if (errno == EAGAIN)
                                return;
                        perror(&quot;read&quot;);
                }
                exit(1);
        }
        printf(&quot;read %d bytes of data from stdin\n&quot;, len);
}
int main()
{
        iv_init();
        IV_FD_INIT(&amp;fd_stdin);
        fd_stdin.fd = 0;
        fd_stdin.handler_in = callback;
        iv_fd_register(&amp;fd_stdin);
        iv_main();
        iv_deinit();
        return 0;
}</pre>
<p>The application is responsible for memory management of 'struct iv_fd's passed to ivykis. For example, it should not free memory that contains such structures that are still registered with ivykis (i.e. haven't had iv_fd_unregister called on them).</p>
<p>iv_fd_register transparently sets the passed file descriptor to nonblocking mode, in anticipation of its future usage.</p>
<p>File descriptor callbacks are called in a level-triggered fashion. Therefore, the way of dealing with fd_stdin in the example callback function is safe. In case there arrives data between read and detecting EAGAIN, ivykis will re-call the callback function after it returns. Also, if there are more than 1024 bytes waiting in the input buffer, ivykis will re-call the callback function until all data from stdin have been drained.</p> <h2>EXAMPLE 2</h2>
<p>The second example accepts connections on TCP port 6667, and waits on each of the connections for data. When data is received on any connection, a message is printed to standard out.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;iv.h&gt;
#include &lt;netinet/in.h&gt;
struct connection
{
        struct iv_fd            fd;
        /* other per-connection data goes here */
};
struct listening_socket
{
        struct iv_fd            fd;
        /* other per-listening socket data goes here */
};
static void connection_handler(void *_conn)
{
        struct connection *conn = (struct connection *)_conn;
        char buf[1024];
        int len;
        len = read(conn-&gt;fd.fd, buf, sizeof(buf));
        if (len &lt;= 0) {
                if (len &lt; 0 &amp;&amp; errno == EAGAIN)
                        return;
                iv_fd_unregister(&amp;conn-&gt;fd);
                close(conn-&gt;fd.fd);
                free(conn);
                return;
        }
        printf(&quot;got %d bytes of data from %p\n&quot;, len, conn);
}
static void listening_socket_handler(void *_sock)
{
        struct listening_socket *sock = (struct listening_socket *)_sock;
        struct sockaddr_in addr;
        socklen_t addrlen;
        struct connection *conn;
        int fd;
        addrlen = sizeof(addr);
        fd = accept(sock-&gt;fd.fd, (struct sockaddr *)&amp;addr, &amp;addrlen);
        if (fd &lt; 0) {
                if (errno == EAGAIN)
                        return;
                perror(&quot;accept&quot;);
                exit(1);
        }
        conn = malloc(sizeof(*conn));
        if (conn == NULL) {
                fprintf(stderr, &quot;listening_socket_handler: memory allocation error, dropping connection&quot;);
                close(fd);
                return;
        }
        IV_FD_INIT(&amp;conn-&gt;fd);
        conn-&gt;fd.fd = fd;
        conn-&gt;fd.cookie = (void *)conn;
        conn-&gt;fd.handler_in = connection_handler;
        iv_fd_register(&amp;conn-&gt;fd);
}
int main()
{
        struct listening_socket s;
        struct sockaddr_in addr;
        int fd;
        fd = socket(AF_INET, SOCK_STREAM, 0);
        if (fd &lt; 0) {
                perror(&quot;socket&quot;);
                exit(1);
        }
        addr.sin_family = AF_INET;
        addr.sin_addr.s_addr = htonl(INADDR_ANY);
        addr.sin_port = htons(6667);
        if (bind(fd, (struct sockaddr *)&amp;addr, sizeof(addr)) &lt; 0) {
                perror(&quot;bind&quot;);
                exit(1);
        }
        if (listen(fd, 4) &lt; 0) {
                perror(&quot;listen&quot;);
                exit(1);
        }
        iv_init();
        IV_FD_INIT(&amp;s.fd);
        s.fd.fd = fd;
        s.fd.cookie = (void *)&amp;s;
        s.fd.handler_in = listening_socket_handler;
        iv_fd_register(&amp;s.fd);
        iv_main();
        iv_deinit();
        return 0;
}</pre>
<p>As illustrated, it is possible to pass cookies into callback functions. This is useful for conveying information on which higher-level entity (such as 'connection' or 'listening socket') generated the event for which the callback was called.</p>
<p>Note how it is possible to unregister and even free a 'struct iv_fd' in its own callback function. There is logic in ivykis to deal with this case.</p> <h2>EXAMPLE 3</h2>
<p>This example extends the previous example by a per-connection timer that disconnects the client after too long a period of inactivity. Lines not present in example 2 or different than in example 2 are indicated by '//XXXX' in the right-hand margin.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;iv.h&gt;
#include &lt;netinet/in.h&gt;
#define CONNECTION_TIMEOUT      (10)
struct connection
{
        struct iv_fd            fd;
        struct iv_timer         disconnect_timeout;              //XXXX
        /* other per-connection data goes here */
};
struct listening_socket
{
        struct iv_fd            fd;
        /* other per-listening socket data goes here */
};
static void connection_handler(void *_conn)
{
        struct connection *conn = (struct connection *)_conn;
        char buf[1024];
        int len;
        len = read(conn-&gt;fd.fd, buf, sizeof(buf));
        if (len &lt;= 0) {
                if (len &lt; 0 &amp;&amp; errno == EAGAIN)
                        return;
                iv_timer_unregister(&amp;conn-&gt;disconnect_timeout);  //XXXX
                iv_fd_unregister(&amp;conn-&gt;fd);
                close(conn-&gt;fd.fd);
                free(conn);
                return;
        }
        printf(&quot;got %d bytes of data from %p\n&quot;, len, conn);
        iv_timer_unregister(&amp;conn-&gt;disconnect_timeout);          //XXXX
        iv_validate_now();                                       //XXXX
        conn-&gt;disconnect_timeout.expires = iv_now;               //XXXX
        conn-&gt;disconnect_timeout.expires.tv_sec += CONNECTION_TIMEOUT;//XXXX
        iv_timer_register(&amp;conn-&gt;disconnect_timeout);            //XXXX
}
static void disconnect_timeout_expired(void *_conn)              //XXXX
{                                                                //XXXX
        struct connection *conn = (struct connection *)_conn;    //XXXX
        iv_fd_unregister(&amp;conn-&gt;fd);                             //XXXX
        close(conn-&gt;fd.fd);                                      //XXXX
        free(conn);                                              //XXXX
}                                                                //XXXX
static void listening_socket_handler(void *_sock)
{
        struct listening_socket *sock = (struct listening_socket *)_sock;
        struct sockaddr_in addr;
        socklen_t addrlen;
        struct connection *conn;
        int fd;
        addrlen = sizeof(addr);
        fd = accept(sock-&gt;fd.fd, (struct sockaddr *)&amp;addr, &amp;addrlen);
        if (fd &lt; 0) {
                if (errno == EAGAIN)
                        return;
                perror(&quot;accept&quot;);
                exit(1);
        }
        conn = malloc(sizeof(*conn));
        if (conn == NULL) {
                fprintf(stderr, &quot;listening_socket_handler: memory allocation error, dropping connection&quot;);
                close(fd);
                return;
        }
        IV_FD_INIT(&amp;conn-&gt;fd);
        conn-&gt;fd.fd = fd;
        conn-&gt;fd.cookie = (void *)conn;
        conn-&gt;fd.handler_in = connection_handler;
        iv_fd_register(&amp;conn-&gt;fd);
        IV_TIMER_INIT(&amp;conn-&gt;disconnect_timeout);                //XXXX
        iv_validate_now();                                       //XXXX
        conn-&gt;disconnect_timeout.cookie = (void *)conn;          //XXXX
        conn-&gt;disconnect_timeout.handler = disconnect_timeout_expired;//XXXX
        conn-&gt;disconnect_timeout.expires = iv_now;               //XXXX
        conn-&gt;disconnect_timeout.expires.tv_sec += CONNECTION_TIMEOUT;//XXXX
        iv_timer_register(&amp;conn-&gt;disconnect_timeout);            //XXXX
}
int main()
{
        struct listening_socket s;
        struct sockaddr_in addr;
        int fd;
        fd = socket(AF_INET, SOCK_STREAM, 0);
        if (fd &lt; 0) {
                perror(&quot;socket&quot;);
                exit(1);
        }
        addr.sin_family = AF_INET;
        addr.sin_addr.s_addr = htonl(INADDR_ANY);
        addr.sin_port = htons(6667);
        if (bind(fd, (struct sockaddr *)&amp;addr, sizeof(addr)) &lt; 0) {
                perror(&quot;bind&quot;);
                exit(1);
        }
        if (listen(fd, 4) &lt; 0) {
                perror(&quot;listen&quot;);
                exit(1);
        }
        iv_init();
        IV_FD_INIT(&amp;s.fd);
        s.fd.fd = fd;
        s.fd.cookie = (void *)&amp;s;
        s.fd.handler_in = listening_socket_handler;
        iv_fd_register(&amp;s.fd);
        iv_main();
        iv_deinit();
        return 0;
}</pre>
<p>The global variable 'iv_now' represents a monotonic timer. However, it is updated lazily, and its contents might be stale at any given time. Before using it, <b><a href="/docs/linux/man/3-iv_validate_now/">iv_validate_now</a></b>(3) must be called.</p> <h2>EXAMPLE 4</h2>
<p>The fourth example demonstrates how to use a custom fatal error handler that does not write the message to syslog.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;iv.h&gt;
static void fatal_error(const char *msg)
{
        fprintf(stderr, &quot;ivykis: FATAL ERROR: %s\n&quot;, msg);
}
int main()
{
        iv_init();
        iv_set_fatal_msg_handler(fatal_error);
        iv_fatal(&quot;Programmatically triggered fatal error %d.&quot;, 42);
        printf(&quot;This code is never reached.\n&quot;);
        iv_deinit();
        return 0;
}</pre>
<p>This program will abort immediately, with the error message printed to the standard error stream.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_fatal/">iv_fatal</a></b>(3), <b><a href="/docs/linux/man/3-iv_fd/">iv_fd</a></b>(3), <b><a href="/docs/linux/man/3-iv_timer/">iv_timer</a></b>(3), <b><a href="/docs/linux/man/3-iv_task/">iv_task</a></b>(3), <b><a href="/docs/linux/man/3-iv_init/">iv_init</a></b>(3), <b><a href="/docs/linux/man/3-iv_time/">iv_time</a></b>(3)</p>
