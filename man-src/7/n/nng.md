---
title: "nng(7)"
name: "nng"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng/"
description: "nng – nanomsg next generation"
---

<p>nng – nanomsg next generation</p> <h2>SYNOPSIS</h2>
<pre><code>cc ['flags'] 'files' -lnng ['libraries']</code></pre><h2>DESCRIPTION</h2>
<p><i>NNG</i> provides a common messaging framework intended to solve common communication problems in distributed applications. It offers a number of <i>protocols</i>, and also a number of <i>transports</i>.</p>
<p>The <i>protocols</i> implement the semantics associated with particular communications scenarios, such as RPC style services, service discovery, publish/subscribe, and so forth.</p>
<p>The <i>transports</i> provide support for underlying transport methods, such as TCP, IPC, websockets, and so forth.</p>
<p><i>NNG</i> is designed to permit easy creation of new <i>transports</i> and, to a lesser extent, new <i>protocols</i>.</p>
<p><i>NNG</i> is wire compatible with the SP protocols described in the nanomsg project; projects using <i></i><i>libnanomsg</i><i></i><i> &lt;https://github.com/nanomsg/nanomsg&gt;</i> <i>can inter-operate with</i> <i>nng as well as other conforming implementations. (One such implementation</i> <i>is </i><i></i><i></i><i>mangos</i><i></i><i> &lt;https://github.com/go-mangos/mangos&gt;.)</i> <i>Applications using </i><i>NNG</i><i></i> <i>which wish to communicate with other libraries must ensure that they only</i> <i>use protocols or transports offered by the other library.</i></p>
<p><i>NNG</i> also offers a compatible API, permitting legacy code to be recompiled or relinked against <i>NNG</i>. When doing this, support for certain enhancements or features will likely be absent, requiring the application developer to use the new-style API.</p>
<p><i>NNG</i> is implemented in pure C; if you need bindings for other languages please check the <i>website</i> &lt;http://nanomsg.org/&gt;.</p> <h3>Protocols</h3>
<p>nng_bus(7)</p>
<p>Bus protocol</p>
<p>nng_pair(7)</p>
<p>Pair protocol</p>
<p>nng_pub(7)</p>
<p>Publisher side of publish/subscribe protocol</p>
<p>nng_pull(7)</p>
<p>Pull side of pipeline protocol</p>
<p>nng_push(7)</p>
<p>Push side of pipeline protocol</p>
<p>nng_sub(7)</p>
<p>Subscriber side of publish/subscribe protocol</p>
<p>nng_rep(7)</p>
<p>Reply side of request/reply protocol</p>
<p>nng_req(7)</p>
<p>Request side of request/reply protocol</p>
<p>nng_respondent(7)</p>
<p>Respondent side of survey protocol</p>
<p>nng_surveyor(7)</p>
<p>Surveyor side of survey protocol</p> <h3>Transports</h3>
<p>nng_inproc(7)</p>
<p>Intra-process transport</p>
<p>nng_ipc(7)</p>
<p>Inter-process transport</p>
<p>nng_socket(7)</p>
<p>BSD socket transport</p>
<p>nng_tls(7)</p>
<p>TLSv1.2 over TCP transport</p>
<p>nng_tcp(7)</p>
<p>TCP (and TCPv6) transport</p>
<p>nng_ws(7)</p>
<p>WebSocket transport</p>
<p>nng_zerotier(7)</p>
<p>ZeroTier transport</p> <h3>Conceptual Overview</h3>
<p><i>NNG</i> presents a <i>socket</i> view of networking. The sockets are constructed using protocol-specific functions, as a given socket implements precisely one protocol.</p>
<p>Each socket can be used to send and receive messages (if the protocol) supports it, and implements the appropriate protocol semantics. For example, <i>sub</i> sockets automatically filter incoming messages to discard those for topics that have not been subscribed.</p>
<p><i>NNG</i> sockets are message oriented, so that messages are either delivered wholly, or not at all. Partial delivery is not possible. Furthermore, <i>NNG</i> does not provide any other delivery or ordering guarantees; messages may be dropped or reordered (Some protocols, such as <i>req</i> may offer stronger guarantees by performing their own retry and validation schemes.)</p>
<p>Each socket can have zero, one, or many endpoints, which are either <i>listeners</i> or <i>dialers</i>. (A given socket may freely choose whether it uses listeners, dialers, or both.) These endpoints provide access to underlying transports, such as TCP, etc.</p>
<p>Each endpoint is associated with a URL, which is a service address. For dialers, this will be the service address that will be contacted, whereas for listeners this is where the listener will accept new connections.</p>
<p>Endpoints do not themselves transport data. They are instead responsible for the creation of <i>pipes</i>, which can be thought of as message-oriented connected streams. Pipes frequently correspond to a single underlying byte stream. For example both IPC and TCP transports implement their pipes using a 1:1 relationship with a connected operating system socket.</p>
<p>Endpoints create pipes as needed. Listeners will create them when a new client connection request arrives, and dialers will generally create one, then wait for it to disconnect before reconnecting.</p>
<p>Most applications should not have to worry about endpoints or pipes at all; the socket abstraction should provide all the functionality needed other than in a few specific circumstances.</p> <h3>Raw Mode</h3>
<p>Most applications will use sockets in normal, or <i>cooked</i>, mode. This mode provides the full semantics of the protocol. For example, <i>req</i> sockets will automatically match a reply to a request, and resend requests periodically if no reply was received.</p>
<p>There are situations, such as with proxies, where it is desirable to bypass these semantics and simply pass messages to and from the socket with no extra semantic handling. This is possible using <i>raw</i> mode sockets.</p>
<p>Raw mode sockets are generally constructed with a different function, such as nng_req0_open_raw(). Using these sockets, the application can simply send and receive messages, and is responsible for supplying any additional socket semantics. Typically this means that the application will need to inspect message headers on incoming messages, and supply them on outgoing messages.</p>

<p><br/>
<b>Tip</b></p><p>The nng_device() function only works with raw mode <br/> sockets, but as it only forwards the messages, no additional application processing is needed.</p>
 <h3>URLs</h3>
<p><i>NNG</i> uses universal resource locators (URLs) following the format specified in <i>RFC 3986</i> &lt;https://tools.ietf.org/html/rfc3986&gt;, including some schemes that are unique to SP.</p>
<p>The URLs used in <i>NNG</i> are canonicalized as follows, mostly in accordance with <i>RFC 3986 6.2.2</i> &lt;https://tools.ietf.org/html/rfc3986#section-6.2.2&gt;:</p>

<p>1.The URL is parsed into scheme, userinfo, host, port, path, query and fragment components. (Not all of these members are necessarily present.)</p>

<p>2.The scheme, hostname, and port if present, are converted to lower case.</p>

<p>3.Percent-encoded values for <i>unreserved characters</i> &lt;https://tools.ietf.org/html/rfc3986#section-2.3&gt; converted to their unencoded forms.</p>

<p>4.Additionally URL percent-encoded values for characters in the path and with numeric values larger than 127 (i.e. not ASCII) are decoded.</p>

<p>5.The resulting path is checked for invalid UTF-8 sequences, consisting of surrogate pairs, illegal byte sequences, or overlong encodings. If this check fails, then the entire URL is considered invalid.</p>

<p>6.Path segments consisting of . and .. are resolved as per <i>RFC 3986 6.2.2.3</i> &lt;https://tools.ietf.org/html/rfc3986#section-6.2.2.3&gt;.</p>

<p>7.Further, empty path segments are removed, meaning that duplicate slash (/) separators are removed from the path.</p>
<p>Note that steps 4, 5, and 7 are not specified by RFC 3986, but performing them is believed to improve both the usability and security of applications, without violating RFC 3986 itself.</p>

<p><br/>
<b>Tip</b></p><p>Port numbers may be service names in some instances, but it is recommended <br/> that numeric port numbers be used when known. If service names are used, it is recommended that they follow the naming conventions for C identifiers, and not be longer than 32 characters in length. This will maximize compatibility across systems and minimize opportunities for confusion when they are parsed on different systems.</p>
 <h3>API</h3>
<p>The library API is documented at <a href="/docs/linux/man/3-libnng/">libnng</a>(3).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libnng/">libnng</a>(3), nng_compat(3compat)</p>
