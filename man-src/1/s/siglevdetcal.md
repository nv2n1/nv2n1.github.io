---
title: "siglevdetcal(1)"
name: "siglevdetcal"
section: "1"
letter: "s"
url: "/docs/linux/man/1-siglevdetcal/"
description: "siglevdetcal – The SvxLink signal level detector calibration utility"
---

<p>siglevdetcal – The SvxLink signal level detector calibration utility</p> <h2>SYNOPSIS</h2>
<pre><code>siglevdetcal &lt;configuration file&gt; &lt;RX config section name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>siglevdetcal</b> is the SvxLink signal level detector calibration utility. It is used to assist in the setup of the SIGLEV_SLOPE and SIGLEV_OFFSET configuration variables for a local receiver. The signal level detector need to be calibrated if a voter or the SIGLEV squelch detector is going to be used.</p>
<p>The siglevdetcal utility will also measure the CTCSS tone SNR offset so that the CTCSS_SNR_OFFSETS configuration variable can be set up to a proper value.</p>
<p>The calibration procedure is quite simple and everything is more or less explained at run-time. The procedure is outlined below.</p> <ul> <li>Disconnect the antenna and the PTT cable. The PTT might be triggered by the siglevdetcal utility. If you want to be really sure that no harm come to your transceiver, connect a dummy load.</li> <li>Setup the audio input level. The audio input level must not be changed after the calibration has been done.</li> <li>Start the siglevdetcal utility.</li> <li>Transmit on another radio so that the receiver under calibration will receive full signal strength.</li> <li>Still holding the PTT, press ENTER and wait until the squelch open level measurements have been done.</li> <li>Release the PTT. Make sure the squelch is open so that only noise is received.</li> <li>Press ENTER to start the squelch close level measurements.</li> <li>When finished, the two config variables SIGLEV_SLOPE and SIGLEV_OFFSET are printed. Put these in your configuration file under the corresponding receiver configuration section.</li> <li>Start the SvxLink server and verify that full signal strength is showed as about 100 and open squelch is showed as about 0. If full signal strength is not showed, you might have to setup SQL_DELAY to delay the signal level measurement until the signal is stable.</li>
</ul> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ASYNC_AUDIO_NOTRIGGER</dt> 
<dd>Set this environment variable to 1 if you get an error about <b>ioctl: Broken pipe</b> when the remotetrx server starts.</dd> 
<dt>ASYNC_AUDIO_ALSA_ZEROFILL</dt> 
<dd>Set this environment variable to 0 to stop the Alsa audio code from writing zeros to the audio device when there is no audio to write available.</dd> 
<dt>ASYNC_AUDIO_UDP_ZEROFILL</dt> 
<dd>Set this environment variable to 1 to enable the UDP audio code to write zeros to the UDP connection when there is no audio to write available.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink</b>(1), <b>remotetrx</b>(1), <b>svxlink.conf</b>(5)</p>
