---
title: "opus_repacketizer(3)"
name: "opus_repacketizer"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_repacketizer/"
description: "opus_repacketizer – Repacketizer"
---

<p>opus_repacketizer – Repacketizer</p>
<p> <br/> - The repacketizer can be used to merge multiple Opus packets into a single packet or alternatively to split Opus packets that have previously been merged.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct OpusRepacketizer OpusRepacketizer</code></pre><h3>Functions</h3><p>int opus_repacketizer_get_size (void) Gets the size of an OpusRepacketizer structure. OpusRepacketizer * opus_repacketizer_init (OpusRepacketizer *rp) (Re)initializes a previously allocated repacketizer state. OpusRepacketizer * opus_repacketizer_create (void) Allocates memory and initializes the new repacketizer with opus_repacketizer_init(). void opus_repacketizer_destroy (OpusRepacketizer *rp) Frees an OpusRepacketizer allocated by opus_repacketizer_create(). int opus_repacketizer_cat (OpusRepacketizer *rp, const unsigned char *data, opus_int32 len) Add a packet to the current repacketizer state. opus_int32 opus_repacketizer_out_range (OpusRepacketizer *rp, int begin, int end, unsigned char *data, opus_int32 maxlen) Construct a new packet from data previously submitted to the repacketizer state via opus_repacketizer_cat(). int opus_repacketizer_get_nb_frames (OpusRepacketizer *rp) Return the total number of frames contained in packet data submitted to the repacketizer state so far via opus_repacketizer_cat() since the last call to opus_repacketizer_init() or opus_repacketizer_create(). opus_int32 opus_repacketizer_out (OpusRepacketizer *rp, unsigned char *data, opus_int32 maxlen) Construct a new packet from data previously submitted to the repacketizer state via opus_repacketizer_cat(). int opus_packet_pad (unsigned char *data, opus_int32 len, opus_int32 new_len) Pads a given Opus packet to a larger size (possibly changing the TOC sequence). opus_int32 opus_packet_unpad (unsigned char *data, opus_int32 len) Remove all padding from a given Opus packet and rewrite the TOC sequence to minimize space usage. int opus_multistream_packet_pad (unsigned char *data, opus_int32 len, opus_int32 new_len, int nb_streams) Pads a given Opus multi-stream packet to a larger size (possibly changing the TOC sequence). opus_int32 opus_multistream_packet_unpad (unsigned char *data, opus_int32 len, int nb_streams) Remove all padding from a given Opus multi-stream packet and rewrite the TOC sequence to minimize space usage.</p><h2>Detailed Description</h2>
<p>The repacketizer can be used to merge multiple Opus packets into a single packet or alternatively to split Opus packets that have previously been merged.</p>
<p>Splitting valid Opus packets is always guaranteed to succeed, whereas merging valid packets only succeeds if all frames have the same mode, bandwidth, and frame size, and when the total duration of the merged packet is no more than 120 ms. The 120 ms limit comes from the specification and limits decoder memory requirements at a point where framing overhead becomes negligible.</p>

<p>The repacketizer currently only operates on elementary Opus streams. It will not manipulate multistream packets successfully, except in the degenerate case where they consist of data from a single stream.</p>

<p>The repacketizing process starts with creating a repacketizer state, either by calling <b>opus_repacketizer_create()</b> or by allocating the memory yourself, e.g.,</p>

<pre>OpusRepacketizer *rp;
rp = (OpusRepacketizer*)malloc(opus_repacketizer_get_size());
if (rp != NULL)
    opus_repacketizer_init(rp);
</pre>
<p>Then the application should submit packets with <b>opus_repacketizer_cat()</b>, extract new packets with <b>opus_repacketizer_out()</b> or <b>opus_repacketizer_out_range()</b>, and then reset the state for the next set of input packets via <b>opus_repacketizer_init()</b>.</p>

<p>For example, to split a sequence of packets into individual frames:</p>

<pre>unsigned char *data;
int len;
while (get_next_packet(&amp;data, &amp;len))
{
  unsigned char out[1276];
  opus_int32 out_len;
  int nb_frames;
  int err;
  int i;
  err = opus_repacketizer_cat(rp, data, len);
  if (err != OPUS_OK)
  {
    release_packet(data);
    return err;
  }
  nb_frames = opus_repacketizer_get_nb_frames(rp);
  for (i = 0; i &lt; nb_frames; i++)
  {
    out_len = opus_repacketizer_out_range(rp, i, i+1, out, sizeof(out));
    if (out_len &lt; 0)
    {
       release_packet(data);
       return (int)out_len;
    }
    output_next_packet(out, out_len);
  }
  opus_repacketizer_init(rp);
  release_packet(data);
}
</pre>
<p>Alternatively, to combine a sequence of frames into packets that each contain up to TARGET_DURATION_MS milliseconds of data:</p>

<pre>// The maximum number of packets with duration TARGET_DURATION_MS occurs
// when the frame size is 2.5 ms, for a total of (TARGET_DURATION_MS*2/5)
// packets.
unsigned char *data[(TARGET_DURATION_MS*2/5)+1];
opus_int32 len[(TARGET_DURATION_MS*2/5)+1];
int nb_packets;
unsigned char out[1277*(TARGET_DURATION_MS*2/2)];
opus_int32 out_len;
int prev_toc;
nb_packets = 0;
while (get_next_packet(data+nb_packets, len+nb_packets))
{
  int nb_frames;
  int err;
  nb_frames = opus_packet_get_nb_frames(data[nb_packets], len[nb_packets]);
  if (nb_frames &lt; 1)
  {
    release_packets(data, nb_packets+1);
    return nb_frames;
  }
  nb_frames += opus_repacketizer_get_nb_frames(rp);
  // If adding the next packet would exceed our target, or it has an
  // incompatible TOC sequence, output the packets we already have before
  // submitting it.
  // N.B., The nb_packets &gt; 0 check ensures we've submitted at least one
  // packet since the last call to opus_repacketizer_init(). Otherwise a
  // single packet longer than TARGET_DURATION_MS would cause us to try to
  // output an (invalid) empty packet. It also ensures that prev_toc has
  // been set to a valid value. Additionally, len[nb_packets] &gt; 0 is
  // guaranteed by the call to opus_packet_get_nb_frames() above, so the
  // reference to data[nb_packets][0] should be valid.
  if (nb_packets &gt; 0 &amp;&amp; (
      ((prev_toc &amp; 0xFC) != (data[nb_packets][0] &amp; 0xFC)) ||
      opus_packet_get_samples_per_frame(data[nb_packets], 48000)*nb_frames &gt;
      TARGET_DURATION_MS*48))
  {
    out_len = opus_repacketizer_out(rp, out, sizeof(out));
    if (out_len &lt; 0)
    {
       release_packets(data, nb_packets+1);
       return (int)out_len;
    }
    output_next_packet(out, out_len);
    opus_repacketizer_init(rp);
    release_packets(data, nb_packets);
    data[0] = data[nb_packets];
    len[0] = len[nb_packets];
    nb_packets = 0;
  }
  err = opus_repacketizer_cat(rp, data[nb_packets], len[nb_packets]);
  if (err != OPUS_OK)
  {
    release_packets(data, nb_packets+1);
    return err;
  }
  prev_toc = data[nb_packets][0];
  nb_packets++;
}
// Output the final, partial packet.
if (nb_packets &gt; 0)
{
  out_len = opus_repacketizer_out(rp, out, sizeof(out));
  release_packets(data, nb_packets);
  if (out_len &lt; 0)
    return (int)out_len;
  output_next_packet(out, out_len);
}
</pre>
<p>An alternate way of merging packets is to simply call <b>opus_repacketizer_cat()</b> unconditionally until it fails. At that point, the merged packet can be obtained with <b>opus_repacketizer_out()</b> and the input packet for which <b>opus_repacketizer_cat()</b> needs to be re-added to a newly reinitialized repacketizer state.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>OpusRepacketizer</b> <b>OpusRepacketizer</b></h3> <h2>Function Documentation</h2> <h3>int opus_multistream_packet_pad (unsigned char * data, <b>opus_int32</b> len, <b>opus_int32</b> new_len, int nb_streams)</h3>
<p>Pads a given Opus multi-stream packet to a larger size (possibly changing the TOC sequence).</p>
<p><b>Parameters</b></p>
<p><i>data</i> const unsigned char*: The buffer containing the packet to pad.
<br/>
<i>len</i> <b>opus_int32</b><b>: The size of the packet. This must be at least 1.</b>
<br/>
<i>new_len</i> <b>opus_int32</b><b>: The desired size of the packet after padding. This must be at least 1.</b>
<br/>
<i>nb_streams</i> <b>opus_int32</b><b>: The number of streams (not channels) in the packet. This must be at least as large as len.</b></p>
<p><b>Returns</b></p>
<p>an error code</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_OK</b><i></i><b> </b><i>on</i><b> success.</b>
<br/>
<i></i><b>OPUS_BAD_ARG</b><i></i><b> </b><i>len</i><b> was less than 1.</b>
<br/>
<i></i><b>OPUS_INVALID_PACKET</b><i></i><b> </b><i>data</i><b> did not contain a valid Opus packet.</b></p> <h3><b>opus_int32</b> opus_multistream_packet_unpad (unsigned char * data, <b>opus_int32</b> len, int nb_streams)</h3>
<p>Remove all padding from a given Opus multi-stream packet and rewrite the TOC sequence to minimize space usage.</p>
<p><b>Parameters</b></p>
<p><i>data</i> const unsigned char*: The buffer containing the packet to strip.
<br/>
<i>len</i> <b>opus_int32</b><b>: The size of the packet. This must be at least 1.</b>
<br/>
<i>nb_streams</i> <b>opus_int32</b><b>: The number of streams (not channels) in the packet. This must be at least 1.</b></p>
<p><b>Returns</b></p>
<p>The new size of the output packet on success, or an error code on failure.</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_BAD_ARG</b><i></i><b> </b><i>len</i><b> was less than 1 or new_len was less than len.</b>
<br/>
<i></i><b>OPUS_INVALID_PACKET</b><i></i><b> </b><i>data</i><b> did not contain a valid Opus packet.</b></p> <h3>int opus_packet_pad (unsigned char * data, <b>opus_int32</b> len, <b>opus_int32</b> new_len)</h3>
<p>Pads a given Opus packet to a larger size (possibly changing the TOC sequence).</p>
<p><b>Parameters</b></p>
<p><i>data</i> const unsigned char*: The buffer containing the packet to pad.
<br/>
<i>len</i> <b>opus_int32</b><b>: The size of the packet. This must be at least 1.</b>
<br/>
<i>new_len</i> <b>opus_int32</b><b>: The desired size of the packet after padding. This must be at least as large as len.</b></p>
<p><b>Returns</b></p>
<p>an error code</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_OK</b><i></i><b> </b><i>on</i><b> success.</b>
<br/>
<i></i><b>OPUS_BAD_ARG</b><i></i><b> </b><i>len</i><b> was less than 1 or new_len was less than len.</b>
<br/>
<i></i><b>OPUS_INVALID_PACKET</b><i></i><b> </b><i>data</i><b> did not contain a valid Opus packet.</b></p> <h3><b>opus_int32</b> opus_packet_unpad (unsigned char * data, <b>opus_int32</b> len)</h3>
<p>Remove all padding from a given Opus packet and rewrite the TOC sequence to minimize space usage.</p>
<p><b>Parameters</b></p>
<p><i>data</i> const unsigned char*: The buffer containing the packet to strip.
<br/>
<i>len</i> <b>opus_int32</b><b>: The size of the packet. This must be at least 1.</b></p>
<p><b>Returns</b></p>
<p>The new size of the output packet on success, or an error code on failure.</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_BAD_ARG</b><i></i><b> </b><i>len</i><b> was less than 1.</b>
<br/>
<i></i><b>OPUS_INVALID_PACKET</b><i></i><b> </b><i>data</i><b> did not contain a valid Opus packet.</b></p> <h3>int opus_repacketizer_cat (<b>OpusRepacketizer</b> * rp, const unsigned char * data, <b>opus_int32</b> len)</h3>
<p>Add a packet to the current repacketizer state. This packet must match the configuration of any packets already submitted for repacketization since the last call to <b>opus_repacketizer_init()</b>. This means that it must have the same coding mode, audio bandwidth, frame size, and channel count. This can be checked in advance by examining the top 6 bits of the first byte of the packet, and ensuring they match the top 6 bits of the first byte of any previously submitted packet. The total duration of audio in the repacketizer state also must not exceed 120 ms, the maximum duration of a single packet, after adding this packet.</p>

<p>The contents of the current repacketizer state can be extracted into new packets using <b>opus_repacketizer_out()</b> or <b>opus_repacketizer_out_range()</b>.</p>

<p>In order to add a packet with a different configuration or to add more audio beyond 120 ms, you must clear the repacketizer state by calling <b>opus_repacketizer_init()</b>. If a packet is too large to add to the current repacketizer state, no part of it is added, even if it contains multiple frames, some of which might fit. If you wish to be able to add parts of such packets, you should first use another repacketizer to split the packet into pieces and add them individually.</p>
<p><b>See also</b></p>
<p><b>opus_repacketizer_out_range</b></p>
<p><b>opus_repacketizer_out</b></p>

<p><b>opus_repacketizer_init</b></p> <p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: The repacketizer state to which to add the packet.
<br/>
<i>data</i> const unsigned char*: The packet data. The application must ensure this pointer remains valid until the next call to <b>opus_repacketizer_init()</b> or <b>opus_repacketizer_destroy()</b>.
<br/>
<i>len</i> <b>opus_int32</b><b>: The number of bytes in the packet data.</b></p>
<p><b>Returns</b></p>
<p>An error code indicating whether or not the operation succeeded.</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_OK</b><i></i><b> The packet's contents have been added to the repacketizer state.</b>
<br/>
<i></i><b>OPUS_INVALID_PACKET</b><i></i><b> The packet did not have a valid TOC sequence, the packet's TOC sequence was not compatible with previously submitted packets (because the coding mode, audio bandwidth, frame size, or channel count did not match), or adding this packet would increase the total amount of audio stored in the repacketizer state to more than 120 ms.</b></p> <h3><b>OpusRepacketizer</b> * opus_repacketizer_create (void )</h3>
<p>Allocates memory and initializes the new repacketizer with <b>opus_repacketizer_init()</b>.</p> <h3>void opus_repacketizer_destroy (<b>OpusRepacketizer</b> * rp)</h3>
<p>Frees an <b>OpusRepacketizer</b><b> allocated by </b><b>opus_repacketizer_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: State to be freed.</p> <h3>int opus_repacketizer_get_nb_frames (<b>OpusRepacketizer</b> * rp)</h3>
<p>Return the total number of frames contained in packet data submitted to the repacketizer state so far via <b>opus_repacketizer_cat()</b> since the last call to <b>opus_repacketizer_init()</b> or <b>opus_repacketizer_create()</b>. This defines the valid range of packets that can be extracted with <b>opus_repacketizer_out_range()</b> or <b>opus_repacketizer_out()</b>.</p>
<p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: The repacketizer state containing the frames.</p>
<p><b>Returns</b></p>
<p>The total number of frames contained in the packet data submitted to the repacketizer state.</p> <h3>int opus_repacketizer_get_size (void )</h3>
<p>Gets the size of an <b>OpusRepacketizer</b><b> structure.</b></p>
<p><b>Returns</b></p>
<p>The size in bytes.</p> <h3><b>OpusRepacketizer</b> * opus_repacketizer_init (<b>OpusRepacketizer</b> * rp)</h3>
<p>(Re)initializes a previously allocated repacketizer state. The state must be at least the size returned by <b>opus_repacketizer_get_size()</b>. This can be used for applications which use their own allocator instead of malloc(). It must also be called to reset the queue of packets waiting to be repacketized, which is necessary if the maximum packet duration of 120 ms is reached or if you wish to submit packets with a different Opus configuration (coding mode, audio bandwidth, frame size, or channel count). Failure to do so will prevent a new packet from being added with <b>opus_repacketizer_cat()</b>.</p>
<p><b>See also</b></p>
<p><b>opus_repacketizer_create</b></p>
<p><b>opus_repacketizer_get_size</b></p>

<p><b>opus_repacketizer_cat</b></p> <p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: The repacketizer state to (re)initialize.</p>
<p><b>Returns</b></p>
<p>A pointer to the same repacketizer state that was passed in.</p> <h3><b>opus_int32</b> opus_repacketizer_out (<b>OpusRepacketizer</b> * rp, unsigned char * data, <b>opus_int32</b> maxlen)</h3>
<p>Construct a new packet from data previously submitted to the repacketizer state via <b>opus_repacketizer_cat()</b>. This is a convenience routine that returns all the data submitted so far in a single packet. It is equivalent to calling</p>

<pre>opus_repacketizer_out_range(rp, 0, opus_repacketizer_get_nb_frames(rp),
                            data, maxlen)
</pre>
<p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: The repacketizer state from which to construct the new packet.
<br/>
<i>data</i> const unsigned char*: The buffer in which to store the output packet.
<br/>
<i>maxlen</i> <b>opus_int32</b><b>: The maximum number of bytes to store in the output buffer. In order to guarantee success, this should be at least </b>1277*opus_repacketizer_get_nb_frames(rp)<b>. However, </b>1*opus_repacketizer_get_nb_frames(rp)<b> plus the size of all packet data submitted to the repacketizer since the last call to </b><b>opus_repacketizer_init()</b><b> or </b><b>opus_repacketizer_create()</b><b> is also sufficient, and possibly much smaller.</b></p>
<p><b>Returns</b></p>
<p>The total size of the output packet on success, or an error code on failure.</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_BUFFER_TOO_SMALL</b><i></i><b> </b><i>maxlen</i><b> was insufficient to contain the complete output packet.</b></p> <h3><b>opus_int32</b> opus_repacketizer_out_range (<b>OpusRepacketizer</b> * rp, int begin, int end, unsigned char * data, <b>opus_int32</b> maxlen)</h3>
<p>Construct a new packet from data previously submitted to the repacketizer state via <b>opus_repacketizer_cat()</b>.</p>
<p><b>Parameters</b></p>
<p><i>rp</i> OpusRepacketizer*: The repacketizer state from which to construct the new packet.
<br/>
<i>begin</i> int: The index of the first frame in the current repacketizer state to include in the output.
<br/>
<i>end</i> int: One past the index of the last frame in the current repacketizer state to include in the output.
<br/>
<i>data</i> const unsigned char*: The buffer in which to store the output packet.
<br/>
<i>maxlen</i> <b>opus_int32</b><b>: The maximum number of bytes to store in the output buffer. In order to guarantee success, this should be at least </b>1276<b> for a single frame, or for multiple frames, </b>1277*(end-begin)<b>. However, </b>1*(end-begin)<b> plus the size of all packet data submitted to the repacketizer since the last call to </b><b>opus_repacketizer_init()</b><b> or </b><b>opus_repacketizer_create()</b><b> is also sufficient, and possibly much smaller.</b></p>
<p><b>Returns</b></p>
<p>The total size of the output packet on success, or an error code on failure.</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_BAD_ARG</b><i></i><b> </b>[begin,end)<b> was an invalid range of frames (begin &lt; 0, begin &gt;= end, or end &gt; </b><b>opus_repacketizer_get_nb_frames()</b><b>).</b>
<br/>
<i></i><b>OPUS_BUFFER_TOO_SMALL</b><i></i><b> </b><i>maxlen</i><b> was insufficient to contain the complete output packet.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
