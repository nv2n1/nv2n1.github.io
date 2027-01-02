---
title: "gnunet-did(1)"
name: "gnunet-did"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-did/"
description: "gnunet-did – command line tool to create and manage gnunet identity DIDs."
---

<p><code>gnunet-did</code> – command line tool to create and manage gnunet identity DIDs.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-did</code></td> <td>[<code>-A</code> | <code>--show-all</code>] [<code>-C</code> | <code>--create</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> <var>DID</var> | <code>--did=</code><var>DID</var>] [<code>-D</code> <var>DID_DOCUMENT</var> | <code>--did-document=</code><var>DID_DOCUMENT</var>] [<code>-e</code> <var>EGO</var> | <code>--ego=</code><var>EGO</var>] [<code>-g</code> | <code>--get</code>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-r</code> | <code>--remove</code>] [<code>-R</code> | <code>--replace</code>] [<code>-s</code> | <code>--show</code>] [<code>-t</code> <var>TIME</var> | <code>--expiration-time=</code><var>TIME</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-did</code> is a command line tool to create and manage gnunet identity DIDs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-A</code> | <code>--show-all</code></dt> 
<dd>List all DIDs for all egos.</dd> 
<dt><code>-C</code> | <code>--create</code></dt> 
<dd>Create a DID Document and display the DID.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the specified configuration file <var>FILENAME</var>.</dd> 
<dt><code>-d</code> <var>DID</var> | <code>--did=</code><var>DID</var></dt> 
<dd>The to use for the operation is <var>DID</var>.</dd> 
<dt><code>-D</code> <var>DID_DOCUMENT</var> | <code>--did-document=</code><var>DID_DOCUMENT</var></dt> 
<dd>The DID Document to use is <var>DID_DOCUMENT</var>.</dd> 
<dt><code>-e</code> <var>EGO</var> | <code>--ego=</code><var>EGO</var></dt> 
<dd>The ego to use is <var>EGO</var>.</dd> 
<dt><code>-g</code> | <code>--get</code></dt> 
<dd>Get the DID Document associated with the DID given in <var>DID</var>.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to <var>LOGFILE</var>.</dd> 
<dt><code>-r</code> | <code>--remove</code></dt> 
<dd>Remove the DID given in --did.</dd> 
<dt><code>-R</code> | <code>--replace</code></dt> 
<dd>Replace the DID Docuemnt given in --did-document for the DID given in <var>DID</var>.</dd> 
<dt><code>-s</code> | <code>--show</code></dt> 
<dd>Show the DID for the ego given in --ego.</dd> 
<dt><code>-t</code> | <code>--expiration-time</code></dt> 
<dd>The expiration time to use in the GNS record for the DID Document given in Ar. DID_DOCUMENT .</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook.</p>
 <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
