---
title: "gophfilt(1)"
name: "gophfilt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophfilt/"
description: "gophfilt – oneshot connection to gopher document server"
---

<p>gophfilt – oneshot connection to gopher document server</p> <h2>SYNOPSIS</h2>
<pre><code>gophfilt [-t type] [-p path] [-h host] [-s port] [-i item]</code></pre><h2>DESCRIPTION</h2>
<p>The gophfilt program is a oneshot command line driven version of a gopher client, suitable for use in shell- or awk-scripts.</p>
<p>The Internet Gopher is a distributed document delivery service. It allows a neophyte user to access various types of data residing on multiple hosts in a seamless fashion. This is accomplished by presenting the user a hierarchical arrangement of documents and by using a client-server communications model. The Internet Gopher Server accepts simple queries, and responds by sending the client a document.</p>
<p>Gophfilt can operate in either of two modes. The first one is in the spirit of unix filters, in that it accepts requests on stdin and writes results to stdout. The request is in the form of a tab-delimited .cache item. For example:</p>

<p>1Master Gopher at UMN	1/	gopher.tc.umn.edu	70</p>
<p>(Or in string notation)</p>

<p>&quot;1Master Gopher at UMN\t1/\tgopher.tc.umn.edu\t70\n&quot;</p>
<p>This example would result in the retrieval of the root directory from the Master Gopher.</p>
<p>Gophfilt's other mode permits the construction of a gopher request from arguments provided on the command line. In this &quot;manual&quot; mode, at least the path and type items must be provided. The default host and port are taken from the file conf.h at module build time.</p>
<p>-p specifies the path to the requested data. From our &quot;filter&quot; example above, the field &quot;1/&quot; is the path.</p>
<p>-t specifies the type of the requested data. From our example above, the leading &quot;1&quot; character is the type (directory, in this case).</p>
<p>-h specifies the name of the host where the server is to be found. The default host (CLIENT1_HOST from file conf.h) is used if not provided.</p>
<p>-s specifies the service (port) that the server is monitoring. The default port (CLIENT1_PORT from file conf.h) is used if not provided.</p>
<p>-i specifies a search item. This field immediately follows the path field in the transmitted request.</p>
<p>-T specifies a receiver timeout in seconds. This is the maximum time that gophfilt will wait for more data. If the &quot;timeout&quot; return value is noticed by the calling program, any data received to that point should be considered suspect.</p>
<p>To recreate using manual operation the request from our example, one would execute the following command.</p>
<p>gophfilt -t 1 -p 1/ -h gopher.tc.umn.edu -s 70</p> <h2>MORE EXAMPLES</h2>
<p>Here is an example that demonstrates the usefulness of the gophfilt. This specific example only works on the Rutgers campus, but illustrates the point</p>
<p>gophfilt -t 0 -p &quot;webster default SPELL&quot; -i flatulence</p>
<p>-h hangout.rutgers.edu -s 770 | gophfilt</p>
<p>This example requests a selector item from the Webster's Dictionary, and then pipes that item to gophfilt for subsequent retrieval of the actual definition. The result is available on stdout for use.</p> <h2>RETURNS</h2>
<p>Gophfilt returns the following completion codes on exit:</p> <p>0 Successful completion.</p> <p>-1 Error in parsing command line arguments.</p>
<p>-2 Manual operation and insufficient parameters were provided.</p>
<p>-3 Piped operation and unable to read selector from stdin.</p>
<p>-4 Unsupported item type requested.</p>
<p>-5 Unable to connect to specified host and port combination.</p>
<p>-6 Error encountered writing to stdout.</p>
<p>-7 Timeout occurred while waiting for more data.</p>
