---

title: "brlapi_packet_t(3)"
name: "brlapi_packet_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_packet_t/"
description: "brlapi_packet_t"
---

<p>brlapi_packet_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi_protocol.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned char data [BRLAPI_MAXPACKETSIZE] brlapi_versionPacket_t version brlapi_authClientPacket_t authClient brlapi_authServerPacket_t authServer brlapi_errorPacket_t error brlapi_getDriverSpecificModePacket_t getDriverSpecificMode brlapi_writeArgumentsPacket_t writeArguments brlapi_paramValuePacket_t paramValue brlapi_paramRequestPacket_t paramRequest uint32_t uint32</p><h2>Detailed Description</h2>
<p>Type for packets. Should be used instead of a mere char[], since it has correct alignment requirements.</p> <h2>Field Documentation</h2> <h3><b>brlapi_authClientPacket_t</b> brlapi_packet_t::authClient</h3> <h3><b>brlapi_authServerPacket_t</b> brlapi_packet_t::authServer</h3> <h3>unsigned char brlapi_packet_t::data[<b>BRLAPI_MAXPACKETSIZE</b>]</h3> <h3><b>brlapi_errorPacket_t</b> brlapi_packet_t::error</h3> <h3><b>brlapi_getDriverSpecificModePacket_t</b> brlapi_packet_t::getDriverSpecificMode</h3> <h3><b>brlapi_paramRequestPacket_t</b> brlapi_packet_t::paramRequest</h3> <h3><b>brlapi_paramValuePacket_t</b> brlapi_packet_t::paramValue</h3> <h3>uint32_t brlapi_packet_t::uint32</h3> <h3><b>brlapi_versionPacket_t</b> brlapi_packet_t::version</h3> <h3><b>brlapi_writeArgumentsPacket_t</b> brlapi_packet_t::writeArguments</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
