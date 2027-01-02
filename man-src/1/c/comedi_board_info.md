---
title: "comedi_board_info(1)"
name: "comedi_board_info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comedi_board_info/"
description: "comedi_board_info – reports useful information about COMEDI devices"
---

<p>comedi_board_info – reports useful information about COMEDI devices</p> <h2>SYNOPSIS</h2>
<pre><code>comedi_board_info [OPTIONS] COMEDI_DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>This program reads information about a comedi device and displays it in a human-readable form. It also probes the asynchronous acquisition by calling the function probe_cmd_generic_timed which provides information about the maximum sampling rate of the board and how the card acquires multiple channels (e.g. at once or one by one).</p>
<dl> 
<dt>-n NUMBER_OF_CHANNELS</dt> 
<dd>Requests the number of channels for the asynchronous acquisition. This might influence the maximum sampling rate and the mode how the comedi device samples the channels. If the number is higher than the available channels this will be corrected downwards to the number of available channels.</dd> 
<dt>-F SAMPLING_RATE</dt> 
<dd>Requests a sampling rate for the asynchronous acquisition. By default this is set to comedi's highest sampling rate (1GHz) so that the driver is forced to reduce it and will return the maximum possible sampling rate. This option is only provided for driver testing and for drivers which do not return the highest sampling rate.</dd> 
<dt>-v</dt> 
<dd>Verbose output.</dd> 
<dt>-h</dt> 
<dd>Shows a brief help screen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>More documentation can be found on http://www.comedi.org/</p> <h2>AUTHOR</h2>
<p>comedi_board_info was written by David Schleef &lt;ds@schleef.org&gt; and Bernd Porr &lt;berndporr@f2s.com&gt;.</p>
