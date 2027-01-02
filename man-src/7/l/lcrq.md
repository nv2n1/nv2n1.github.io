---
title: "lcrq(7)"
name: "lcrq"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lcrq/"
description: "LCRQ – C library implementation of RFC6330 (RaptorQ) for Librecast"
---

<p>LCRQ – C library implementation of RFC6330 (RaptorQ) for Librecast</p> <h2>DESCRIPTION</h2>
<p>IP Multicast is based on UDP, which is inherently unreliable. Packets may arrive out of order, or not at all. TCP provides unicast with a reliable messaging layer on top of this unreliable, connectionless medium.</p>
<p>Unicast, however, is one-to-one only. Multicast could, in theory, use all of the same reliability options (ACKs etc.) as TCP, at the cost of not being scalable any more.</p>
<p>Fortunately there are other ways to achieve similar reliability. RFC3208 describes Pragmatic General Multicast (PGM) based on NAKs (negative acknowledgements). This, too, has scaling issues.</p>
<p>Forwards Error Correction (FEC) offers us another approach.</p>
<p>Thanks to parity checking in the network stack, we don't generally need to worry about errors within packets. Every packet has a checksum, and if that doesn't match, the packet is dropped before it reaches us. Our encryption provides further checking of data <i>received.</i> We need only concern ourselves with <i>erasures.</i> ie. dropped packets.</p>
<p>RaptorQ is an implementation of a class of systematic erasure codes called <i>fountain codes.</i></p>
<p>The data we want to send is split into blocks, and then pre-encoded into a set of intermediate symbols. From these intermediate symbols we can generate both our original <i>source</i> symbols, and also additional <i>repair</i> symbols.</p>
<p>Provided the recipient receives at least a minimum value K' of these symbols (any unique combination of source and repair) the intermediate symbols can be reconstituted, and the original data recovered.</p>
<p>RaptorQ is what is called a <i>systematic</i> encoding, because the set of symbols we send includes our original data as plain text. Provided all source symbols are received, the original data has been transmitted with no decoding overhead. It is only in the case where we need to supplement the source symbols with repair symbols that we must perform the decoding process.</p> <h2>CONFORMING TO</h2>
<p>RFC6330 (IETF) describes the RaptorQ proposed standard, which LCRQ more-or-less follows. The primary focus has been on building a fast, simple and dependency-free FEC implementation for use with Librecast, and not on strict standards compliance. The code does, however, fairly closely follow the RFC.</p> <h2>EXAMPLES</h2>
<p>There is example code in the <i>examples/</i> directory of the source repository.</p> <h2>BUGS</h2>
<p>If you find one, email <i>bugs@librecast.net</i></p> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_query</b>(3), <b>rq_encode</b>(3), <b>rq_decode</b>(3), <b>rq_symbol</b>(3), <b>rq_pid2sbn</b>(3), <b>rq_pid2esi</b>(3), <b>rq_pidsetsbn</b>(3), <b>rq_pidsetesi</b>(3)</p>
<p><i>https://datatracker.ietf.org/doc/html/rfc6330</i></p>
