---
title: "gnunet-scalarproduct(1)"
name: "gnunet-scalarproduct"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-scalarproduct/"
description: "gnunet-scalarproduct – compute a vectorproduct"
---

<p><code>gnunet-scalarproduct</code> – compute a vectorproduct</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-scalarproduct</code></td> <td>[<code>-e</code> <var>ELEMENTS</var> | <code>--elements=</code><var>ELEMENTS</var>] [<code>-m</code> <var>MASK</var> | <code>--mask=</code><var>MASK</var>] [<code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var>] [<code>-c</code> <var>FILENAME</var> | <var>-config=</var><var>FILENAME</var>] [<code>-p</code> <var>PEERID</var> | <code>--peer=</code><var>PEERID</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-scalarproduct</code> enables you to compute a vectorproduct across two peers <b>Alice</b> and <b>Bob</b>.</p>
<p>A client can issue one of two messages to its service:</p>
<ol> <li>A request to compute a vectorproduct with another peer (Alice)</li> <li>Elements to support a peer in computing a vectorproduct (Bob)</li>
</ol>
<p>Both requests must share the same SID, which can be an arbitrary string identifying the session. SIDs should be unique, however it is sufficient to guarantee the uniqueness of the tuple element count and session ID.</p>
<p>Alice's client must supply the ASCII encoded peer ID of bob's service, it will internally be checked by the client for validity. Invalid values here result in the client or the service failing the session.</p>
<p>Elements are handed over as signed decimal integers, the element count supplied by Alice and Bob must match. Alice can also supply a mask for these values to her service, which allows partial vector products to be computed across the vector. Elements can be masked by setting their the corresponding mask element to zero, any other value means the element will not be masked. Alice's client will also mask all 0-values to avoid information leakage to Bob.</p>
<p>The protocol by definition relies on Alice and Bob being benign, thus Bob can arbitrarily falsify his information. Both peers collaborate to achieve a correct result.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-e</code> <var>ELEMENTS</var> | <code>--elements=</code><var>ELEMENTS</var></dt> 
<dd>The element-vector the vectorproduct should be computed over in signed decimal form, eg: &quot;42,1,-3,3,7&quot;. Zero value elements will be automatically masked.</dd> 
<dt><code>-m</code> <var>MASK</var> | <code>--mask=</code><var>MASK</var></dt> 
<dd>Elements in the vector can be masked. There must be at least two elements left in the vector to compute a vectorproduct. Non-Zero values indicate an element is not maskes.</dd> 
<dt><code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var></dt> 
<dd>The session key, a shared string of arbitrary length from which the SID will be generated.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-p</code> <var>PEERID</var> | <code>--peer=</code><var>PEERID</var></dt> 
<dd>The remote peer's ASCII-armored gnunet-peer ID as output by gnunet-peerinfo(1). If this option is not given, the peer will take the Bob's role.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-peerinfo(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
