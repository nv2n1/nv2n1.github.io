---
title: "pgproto(1)"
name: "pgproto"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgproto/"
description: "pgproto – tests PostgreSQL or any other servers that understand the frontend/backend protocol."
---

<p>pgproto – tests PostgreSQL or any other servers that understand the frontend/backend protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>pgproto [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pgproto</b> tests PostgreSQL or any other servers that understand the frontend/backend protocol.</p> <h2>OPTIONS</h2>
<p><b>-h </b><b></b><i>hostname</i> <br/> <b>--hostname=</b><b></b><i>hostname</i></p>
<p>The host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix-domain socket (default: Unix-domain socket).</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>The port number (default:5432).</p>
<p><b>-u </b><b></b><i>username</i> <br/> <b>--user=</b><b></b><i>username</i></p>
<p>The user name (default: OS user name).</p>
<p><b>-d </b><b></b><i>databasename</i> <br/> <b>--database=</b><b></b><i>databasename</i></p>
<p>The database name (default: same as user).</p>
<p><b>-f </b><b></b><i>filename</i> <br/> <b>--proto-data-file=</b><b></b><i>filename</i></p>
<p>Text file describing message data to be sent to PostgreSQL (default: pgproto.data).</p>
<p><b>-r </b><b></b><i>naptime</i> <br/> <b>--read-nap=</b><b></b><i>naptime</i></p>
<p>The nap time in micro seconds (default:0). Greater than 0 will let pgproto sleep between each data reading from socket. This is useful to simulate slow clients.</p>
<p><b>-D</b> <br/> <b>--debug</b></p>
<p>Enable debug message.</p>
<p><b>-v</b> <br/> <b>--version</b></p>
<p>Print the command version, then exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Shows help for the command line arguments, then exit.</p> <h2>EXAMPLE</h2>
<p>In the example below, the first character in the file (i.e. 'Q') indicates the message kind specified in the PostgreSQL frontend/backend protocol.</p>
<p>Exceptions are 'Y' , 'y' and 'z'. 'Y' reads messages from backend until 'Ready for query' is received. 'y' reads messages from backend while messages are coming from backend then stops if messages are not available for 1 second. 'Y' is used for waiting for reply of 'Q' (simple query) or after 'S' (sync) in extended queries. 'y' can be used for receiving messages after 'H' (flush). 'z' reads 1 messages from backend. If no message arrives within 1 second, 'z' stops. If you want to read multiple messages, you can use repeat 'z' for the message count. 'z' can be useful for 'H' message test when you already know how many reply messages will come.</p>
<p>If you want to include a &quot; (double quotation) in a string data type, for example &quot;SELECT * FROM &quot;aaa&quot;&quot;, you can qualify it by using \ (back slash) like &quot;&quot;SELECT * FROM &quot;aaa&quot;&quot; A command line spread over multiple lines can be created using \ as well.</p>
 <pre>    'Q' &quot;SELECT * FROM aaa \
    WHERE a = 1&quot;
   </pre> <p>You can insert a new line by using &quot;\n&quot; if you want to use some commands like COPY. Below is an example.</p>
 <pre>    'Q'	&quot;COPY t1 FROM STDIN&quot;
    'd'	&quot;1\n&quot;
    'd'	&quot;2\n&quot;
    'c'
    'Y'
   </pre> <p>Here is an example input file:</p>
 <pre>    #
    # Test data example
    #
    'Q'	&quot;SELECT * FROM aaa&quot;
    'Y'
    'P'	&quot;S1&quot;	&quot;BEGIN&quot;	0
    'B'	&quot;&quot;	&quot;S1&quot;	0	0	0
    'E'	&quot;&quot;	0
    'C'	'S'	&quot;S1&quot;
    'P'	&quot;foo&quot;	&quot;SELECT 1&quot;	0
    'B'	&quot;myportal&quot;	&quot;foo&quot;	0	0	0
    'E'	&quot;myportal&quot;	0
    'P'	&quot;S2&quot;	&quot;COMMIT&quot;	0
    'B'	&quot;&quot;	&quot;S2&quot;	0	0	0
    'E'	&quot;&quot;	0
    'C'	'S'	&quot;S2&quot;
    'S'
    'Y'
    'X'
   </pre> <p>Here is an example output:</p>
 <pre>    $ pgproto -p 11000 -d test -f sample.data
    FE=&gt; Query (query=&quot;SELECT * FROM aaa&quot;)
    &lt;= BE RowDescription
    &lt;= BE CommandComplete(SELECT 0)
    &lt;= BE ReadyForQuery(I)
    FE=&gt; Parse(stmt=&quot;S1&quot;, query=&quot;BEGIN&quot;)
    FE=&gt; Bind(stmt=&quot;S1&quot;, portal=&quot;&quot;)
    FE=&gt; Execute(portal=&quot;&quot;)
    FE=&gt; Close(stmt=&quot;S1&quot;)
    FE=&gt; Parse(stmt=&quot;foo&quot;, query=&quot;SELECT 1&quot;)
    FE=&gt; Bind(stmt=&quot;foo&quot;, portal=&quot;myportal&quot;)
    FE=&gt; Execute(portal=&quot;myportal&quot;)
    FE=&gt; Parse(stmt=&quot;S2&quot;, query=&quot;COMMIT&quot;)
    FE=&gt; Bind(stmt=&quot;S2&quot;, portal=&quot;&quot;)
    FE=&gt; Execute(portal=&quot;&quot;)
    FE=&gt; Close(stmt=&quot;S2&quot;)
    FE=&gt; Sync
    &lt;= BE ParseComplete
    &lt;= BE BindComplete
    &lt;= BE CommandComplete(BEGIN)
    &lt;= BE CloseComplete
    &lt;= BE ParseComplete
    &lt;= BE BindComplete
    &lt;= BE DataRow
    &lt;= BE CommandComplete(SELECT 1)
    &lt;= BE ParseComplete
    &lt;= BE BindComplete
    &lt;= BE CommandComplete(COMMIT)
    &lt;= BE CloseComplete
    &lt;= BE ReadyForQuery(I)
    FE=&gt; Terminate
   </pre> <p>Other example data files:</p>
<p>Copy</p>
 <pre>    #
    # Test data example
    #
    # CopyIn
    #
    'Q'	&quot;COPY t1 FROM STDIN&quot;
    # CopyData
    'd'	&quot;abc\n&quot;
    # CopyDone
    'c'
    'Y'
    # CopyOut
    #
    'Q'	&quot;COPY t1 TO STDOUT&quot;
    'Y'
    #
    # Copy fail case
    #
    'Q'	&quot;COPY t1 FROM STDIN&quot;
    # CopyData
    'd'	&quot;abc\n&quot;
    # CopyFail
    'f'	&quot;pgproto copy fail test&quot;
    'Y'
    'X'
   </pre> <p>Function Call</p>
 <pre>    #
    # Test data example
    #
    # Function call (lo_creat)
    # from PostgreSQL's src/include/catalog/pg_proc.data
    # { oid =&gt; '957', descr =&gt; 'large object create',
    #  proname =&gt; 'lo_creat', provolatile =&gt; 'v', proparallel =&gt; 'u',
    #  prorettype =&gt; 'oid', proargtypes =&gt; 'int4', prosrc =&gt; 'be_lo_creat' },
    'F'	957	1	0	1	1	&quot;0&quot;	0
    'Y'
    'X'
   </pre>
