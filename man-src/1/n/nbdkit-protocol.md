---
title: "nbdkit-protocol(1)"
name: "nbdkit-protocol"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-protocol/"
description: "nbdkit-protocol – which parts of the NBD protocol nbdkit supports"
---

<p>nbdkit-protocol – which parts of the NBD protocol nbdkit supports</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit [-n|--newstyle] [--mask-handshake MASK] [--no-mc|--no-meta-contexts]
        [--no-sr|--no-structured-replies] [-o|--oldstyle] [...]</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the level of support in nbdkit for various parts of the NBD protocol.</p> <h2>NEW STYLE VS OLD STYLE PROTOCOL</h2>
<p>The NBD protocol comes in two incompatible forms that we call &quot;oldstyle&quot; and &quot;newstyle&quot;. Unfortunately which protocol you should use depends on the client and cannot be known in advance, nor can it be negotiated from the server side.</p>
<p>nbdkit defaults to the newstyle protocol since nbdkit ≥ 1.3 (the command line flag <i>-n</i> or <i>--newstyle</i> is ignored for backwards compatibility with older versions). The newstyle protocol is better in every respect than the oldstyle protocol and you should prefer it if possible. The newstyle protocol also includes extensions where a client may request structured replies for even more capabilities, such as sparse reads or meta contexts for obtaining block status. By default, nbdkit advertises as many features as it can support (in some cases, this can be limited by what callbacks the plugin handles), even if the client does not negotiate to use all advertised features.</p>
<p>Nbdkit also includes some options that are useful mainly when performing integration tests, for proving whether clients have sane fallback behavior when dealing various older servers permitted by the NBD protocol. The following options intentionally disable optional parts of the NBD protocol, with successively larger impacts:</p>
<dl> 
<dt><b>--no-mc</b></dt> 
 
<dt><b>--no-meta-contexts</b></dt> 
<dd>Force the newstyle protocol to treat all requests for meta context negotiation from the client as unsupported; the client will be unable to query block status. By default, nbdkit gracefully handles all meta context requests, even though it currently supports only the &quot;base:allocation&quot; context (possibly by synthesizing a context that represents an all-data disk when the plugin lacks support for extents); but treating meta contexts as unsupported is useful for emulating nbd-server 3.25.</dd> 
<dt><b>--no-sr</b></dt> 
 
<dt><b>--no-structured-replies</b></dt> 
<dd>Force the newstyle protocol to decline any client request for structured replies; this is stronger than <i>--no-meta-contexts</i> in that it also disables the opportunity for sparse reads. This is useful for emulating nbd-server 3.24.</dd> 
<dt><b>--mask-handshake=</b>MASK</dt> 
<dd>Alter the mask of which particular global features are advertised during new-style handshake (defaulting to all supported bits set). Clearing bit 0 (the low order bit) limits a client to using just &quot;NBD_OPT_EXPORT_NAME&quot; (incompatible with TLS, and includes all effects of <i>--no-sr</i>); clearing bit 1 causes the handshake to send more padding bytes in response to &quot;NBD_OPT_EXPORT_NAME&quot;. Other bits in the mask will only have an effect if the NBD protocol is extended in the future to define other global bits.</dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--oldstyle</b></dt> 
<dd>Force the oldstyle protocol. In this mode, <i>--no-meta-contexts</i>, <i>--no-sr</i> and <i>--mask-handshake</i> have no effect.</dd>
</dl> <h3>Common clients and the protocol they require</h3>
<pre> Client                          Protocol
 ------------------------------------------------------------
 qemu &lt;= 2.5 without exportname  oldstyle
 qemu &lt;= 2.5 with exportname     newstyle
 qemu &gt;= 2.6                     client can talk either protocol
 qemu &gt;= 2.11                    client tries structured replies
 nbd-client &lt; 3.10               client can talk either protocol
 nbd-client &gt;= 3.10              newstyle, no structured replies
 any TLS (encrypted) client      newstyle
 nbdkit nbd plugin               client can talk either protocol
 nbdkit &gt;= 1.13.3                nbd plugin tries structured replies
 libnbd                          either protocol, tries structured replies
</pre> <h3>Errors seen if using the wrong protocol</h3>
<p>If you use qemu ≤ 2.5 without the exportname field against a newstyle server, it will give the error:</p>

<pre> Server requires an export name
</pre>
<p>If you use qemu ≤ 2.5 with the exportname field against an oldstyle server, it will give the error:</p>

<pre> Server does not support export names
</pre>
<p>If you use the oldstyle protocol with nbd-client ≥ 3.10, it will give the error:</p>

<pre> Error: It looks like you're trying to connect to an oldstyle server.
</pre> <h3>NBD protocol and port number</h3>
<p>Port 10809/tcp is reserved by IANA for the NBD protocol, but you can use nbdkit on any port or on Unix domain sockets.</p>
<p>The NBD protocol specification claims that you should always use newstyle when using port 10809, and use oldstyle on all other ports, but this claim is not based on the reality of what NBD servers do, and nbdkit does not require or encourage this.</p> <h2>NBD PROTOCOL FEATURES SUPPORTED BY NBDKIT</h2>
<dl> 
<dt>newstyle protocol</dt> 
<dd>Supported in nbdkit ≥ 1.1.12, and the default in nbdkit ≥ 1.3.</dd> 
<dt>export names</dt> 
<dd>Partially supported in nbdkit ≥ 1.1.12. Support for plugins to read the client export name added in nbdkit ≥ 1.15.2. <p>Versions of nbdkit before 1.16 could advertise a single export name to clients, via a now deprecated side effect of the <i>-e</i> option. In nbdkit 1.15.2, plugins could read the client requested export name using <b>nbdkit_export_name</b>(3) and serve different content. In nbdkit 1.21.22, plugins could implement &quot;.list_exports&quot; to answer &quot;NBD_OPT_LIST&quot; queries.</p> </dd> 
<dt>&quot;NBD_FLAG_NO_ZEROES&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.1.13. <p>This protocol optimization avoids sending a useless block of zero bytes during protocol negotiation.</p> </dd> 
<dt>&quot;NBD_CMD_WRITE_ZEROES&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.1.13.</dd> 
<dt>TLS with X.509 certificates</dt> 
<dd>Supported in nbdkit ≥ 1.1.15.</dd> 
<dt>TLS with Pre-Shared Keys (PSK)</dt> 
<dd>Supported in nbdkit ≥ 1.4.0.</dd> 
<dt>&quot;NBD_OPT_GO&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.5.3. <p>This protocol enhancement allows the server to return errors when negotiating the export name.</p> </dd> 
<dt>&quot;NBD_OPT_INFO&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.9.3. <p>This protocol enhancement allows a client to inspect details about the export without actually connecting.</p> </dd> 
<dt>&quot;NBD_FLAG_CAN_MULTI_CONN&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.9.9.</dd> 
<dt>Structured Replies</dt> 
<dd>Supported in nbdkit ≥ 1.11.8. <p>However we don’t expose the capability to send structured replies to plugins yet, nor do we send human-readable error messages using this facility.</p> <p>In nbdkit ≥ 1.13.9, the command-line option <i>--no-sr</i> can be used to disable server support for structured replies, for testing client fallbacks; disabling structured replies also disables features like block status queries that depend on structured replies.</p> </dd> 
<dt>Metadata Querying</dt> 
<dd>Supported in nbdkit ≥ 1.11.8. <p>In nbdkit ≥ 1.37.9, the command-line option <i>--no-meta-contexts</i> can be used to disable server support for meta contexts, for testing client fallbacks.</p> </dd> 
<dt>Block Status</dt> 
<dd>Supported in nbdkit ≥ 1.11.10. <p>Only &quot;base:allocation&quot; (ie. querying which parts of an image are sparse) is supported.</p> <p>Sparse reads (using &quot;NBD_REPLY_TYPE_OFFSET_HOLE&quot; are not directly supported, but a client can use block status to infer which portions of the export do not need to be read.</p> </dd> 
<dt>&quot;NBD_FLAG_DF&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.11.11. <p>This protocol extension allows a client to force an all-or-none read when structured replies are in effect. However, the flag is a no-op until we extend the plugin API to allow a fragmented read in the first place.</p> </dd> 
<dt>&quot;NBD_CMD_CACHE&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.13.4. <p>This protocol extension allows a client to inform the server about intent to access a portion of the export, to allow the server an opportunity to cache things appropriately.</p> </dd> 
<dt>&quot;NBD_CMD_FLAG_FAST_ZERO&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.15.0. <p>This protocol extension allows a server to advertise that it can rank all zero requests as fast or slow, at which point the client can make fast zero requests which fail immediately with &quot;ENOTSUP&quot; if the request is no faster than a counterpart write would be, while normal zero requests still benefit from compressed network traffic regardless of the time taken.</p> </dd> 
<dt>&quot;NBD_INFO_NAME&quot;, &quot;NBD_INFO_DESCRIPTION&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.23.6. <p>These protocol extensions allow a client to learn more information about an export during &quot;NBD_OPT_GO&quot;. The &quot;.default_export&quot; callback can inform a client of a canonical non-empty name in place of the default export &quot;&quot;, and the &quot;.export_description&quot; callback can give a client more details about the export.</p> </dd> 
<dt>&quot;NBD_INFO_BLOCK_SIZE&quot;</dt> 
<dd>Supported in nbdkit ≥ 1.30.</dd> 
<dt>Resize Extension</dt> 
<dd><i>Not supported</i>.</dd> 
<dt>Extended Headers Extension</dt> 
<dd><i>Not supported</i>.</dd>
</dl> <h2>EXPORT-SAFE FILTERS</h2>
<p>When a plugin supports NBD export names, it may serve different content (eg. different disk images) on each export. Some nbdkit filters do not work properly in this case.</p>

<pre> Filter                  Export safe?
   blocksize               Yes
   blocksize-policy        Yes
   bzip2                   No
   cache                   No
   checkwrite              Yes
   count                   Yes
   cow                     Yes, since 1.44
   delay                   Yes
   error                   Yes
   evil                    Yes
   exitlast                Yes
   exitwhen                Yes
   exportname              Yes
   ext2                    No
   extentlist              Not useful with exports
   fua                     Yes
   gzip                    No
   ip                      Yes
   limit                   Yes
   log                     Yes
   luks                    No
   lzip                    No
   multi-conn              Yes
   nocache                 Yes
   noextents               Yes
   nofilter                Yes
   noparallel              Yes
   nozero                  Yes
   offset                  Yes, but unlikely to be useful
   openonce                Yes
   partition               No
   pause                   Yes
   protect                 Yes, but unlikely to be useful
   qcow2dec                No
   rate                    Yes
   readahead               Yes, since 1.32
   readonly                Yes
   retry                   Yes
   retry-request           Yes
   rotational              Yes
   scan                    Yes
   spinning                Yes
   stats                   Yes
   swab                    Yes
   tar                     No
   time-limit              Yes
   tls-fallback            Yes
   truncate                Yes, but unlikely to be useful
   xor                     Yes
   xz                      No
</pre> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md, https://nbd.sourceforge.io/.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
