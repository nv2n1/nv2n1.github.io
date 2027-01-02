---
title: "Net::SIP::DTMF(3)"
name: "net-sip-dtmf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-dtmf/"
description: "Net::SIP::DTMF – DTMF RTP packet generating and extracting"
---

<p>Net::SIP::DTMF – DTMF RTP packet generating and extracting</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SIP::DTMF;
  my $sub = dtmf_generator(
    11,                  # event '#'
        100,                 # duration 100ms
        rfc2833_type =&gt; 101, # RTP type 101 for telephone-event/8000
        # audio_type =&gt; 0,   # RTP type 0 for PCMU/8000, 8 for PCMA/8000
  );
  while (...) {
        my @pkt = $sub-&gt;($sequence,$timestamp,$srcid);
        last if ! @pkt;        # dtmf done
        next if $buf[0] eq ''; # more coming, but no data this time (pause)
        .. send @pkts ...
  }
  use Net::SIP::DTMF;
  my $sub = dtmf_extractor(
        rfc2833_type =&gt; 101, # RTP type 101 for telephone-event/8000
        audio_type =&gt; 0,     # RTP type 0 for PCMU/8000, 8 for PCMA/8000
  );
  while (...) {
        if ( my ($event,$duration,$type) = $sub-&gt;($packet)) {
          # event received
          ...
        }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package provides functions for generating RTP packets containing DTMF events or extracting DTMF events from RTP packets.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>dtmf_generator ( EVENT, DURATION, %ARGS )</dt> 
<dd>Generates a function which is used to generate packets for the given EVENT. <p>EVENT is the event numer (0..15) or undef if it should just generate silence or pause. DURATION is the time for the event in ms. ARGS contain information how the event should be packed: either as RFC2833 RTP event or as RTP audio PCMU/8000 or PCMA/8000. %ARGS can be</p> </dd>
</dl> <dl> 
<dt>rfc2833_type =&gt; rtp_type</dt> 
<dd>Gives the RTP payload type number for rfc2833 RTP events (telephone-event/8000). If not given will try <b>audio_type</b> instead.</dd> 
<dt>audio_type =&gt; rtp_type</dt> 
<dd>Gives the RTP payload type number. 8 for PCMA/8000 and 0 for PCMU/8000. If not given and no <b>rfc2833_type</b> given it will croak.</dd> 
<dt>volume =&gt; volume</dt> 
<dd>Sets the volume for RTP event according to rfc2833.</dd>
</dl> <p>The generated function should then be called with SEQUENCE,TIMESTAMP,SRCID to generate the RTP packets and will return @RTP_PACKETS, with</p>
<dl> 
<dt>() - DTMF event is finished</dt> 
 
<dt>$RTP_PACKETS[0] eq '' - no RTP packet for this call (pause)</dt> 
 
<dt>@RTP_PACKETS - RTP packets which can be send to the peer</dt> 

</dl> 
<dl> 
<dt>dtmf_extractor ( %ARGS )</dt> 
<dd>Generates a function which is used to extract DTMF events. Keys <b>rfc2833_type</b> and <b>audio_type</b> have the same meaning as in <b>generate_dtmf</b>. It will only attempt to extract DTMF events from rfc2833 RTP events or audio if the relevant rtp_type is given. <p>The function will be called with the RTP packet as the only argument and will return () if no new events where found or (EVENT,DURATION,TYPE) if an event finished, where DURATION is the duration in ms and TYPE is audio|rfc2833.</p> <p>For performance reasons it is best to use only rfc2833 if the peer supports it.</p> </dd>
</dl>
