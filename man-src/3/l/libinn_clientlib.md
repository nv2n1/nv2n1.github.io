---
title: "libinn_clientlib(3)"
name: "libinn_clientlib"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinn_clientlib/"
description: "clientlib – NNTP clientlib part of InterNetNews library"
---

<p>clientlib – NNTP clientlib part of InterNetNews library</p> <h2>SYNOPSIS</h2>
<pre><code>    #include &lt;inn/libinn.h&gt;
    extern FILE *ser_rd_fp;
    extern FILE *ser_wr_fp;
    extern char ser_line[];
    extern char *getserverbyfile(char *file UNUSED);
    extern int server_init(char *host, int port);
    extern int handle_server_response(int response, char *host);
    extern void put_server(const char *text);
    extern int get_server(char *buff, int buffsize);
    extern void close_server(void);</code></pre><h2>DESCRIPTION</h2>
<p>The routines described in this manual page are part of the InterNetNews library, <a href="/docs/linux/man/3-libinn/">libinn</a>(3). They are replacements for the <i>clientlib</i> part of the NNTP distribution, and are intended to be used in building news clients.</p>
<p>The <b>getserverbyfile</b> function retrieves the value of the <i>server</i> parameter in <i>inn.conf</i> (or the value of the &quot;NNTPSERVER&quot; environment variable if set) as the name of the local NNTP server. It returns a pointer to static space. The <i>file</i> parameter is ignored (<i>inn.conf</i> is forced).</p>
<p>The <b>server_init</b> function opens a connection to the NNTP server at the specified <i>host</i>, in reader mode. It returns the server's response code or &quot;-1&quot; on error. If a connection was made, then <i>ser_rd_fp</i> and <i>ser_wr_fp</i> can be used to read from and write to the server, respectively, and <i>ser_line</i> will contain the server's response (though you should use the more convenient <b>put_server</b> and <b>get_server</b> functions instead).</p>
<p>The <b>handle_server_response</b> function decodes the <i>response</i> code, which comes from the server on <i>host</i>. If the client is authorized, it returns &quot;0&quot;. A client that is only allowed to read is authorized, but <b>handle_server_response</b> will print a message on the standard output. If the client is not authorized to talk to the server, then a message is printed and the routine returns &quot;-1&quot;.</p>
<p>The <b>put_server</b> function sends <i>text</i> to the server, adding the necessary NNTP line terminators, and flushing the I/O buffer.</p>
<p>The <b>get_server</b> function reads a line of text from the server into <i>buff</i>, reading at most <i>buffsize</i> characters. Any trailing &quot;\r\n&quot; terminators are stripped off. <b>get_server</b> returns &quot;-1&quot; on error, &quot;0&quot; on success.</p>
<p>The <b>close_server</b> function sends a &quot;QUIT&quot; command to the server and closes the connection.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libinn/">libinn</a>(3).</p>
