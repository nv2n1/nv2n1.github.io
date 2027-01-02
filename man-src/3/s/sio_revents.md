---
title: "sio_revents(3)"
name: "sio_revents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sio_revents/"
description: "sio_revents – sndio interface to audio devices"
---

<p><code>sio_open</code>, <code>sio_close</code>, <code>sio_setpar</code>, <code>sio_getpar</code>, <code>sio_getcap</code>, <code>sio_start</code>, <code>sio_stop</code>, <code>sio_flush</code>, <code>sio_read</code>, <code>sio_write</code>, <code>sio_onmove</code>, <code>sio_nfds</code>, <code>sio_pollfd</code>, <code>sio_revents</code>, <code>sio_eof</code>, <code>sio_setvol</code>, <code>sio_onvol</code>, <code>sio_initpar</code>, <code>SIO_BPS</code> – sndio interface to audio devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sndio.h&gt;
struct sio_hdl *
sio_open(const char *name, unsigned int mode, int nbio_flag);
void
sio_close(struct sio_hdl *hdl);
int
sio_setpar(struct sio_hdl *hdl, struct sio_par *par);
int
sio_getpar(struct sio_hdl *hdl, struct sio_par *par);
int
sio_getcap(struct sio_hdl *hdl, struct sio_cap *cap);
int
sio_start(struct sio_hdl *hdl);
int
sio_stop(struct sio_hdl *hdl);
int
sio_flush(struct sio_hdl *hdl);
size_t
sio_read(struct sio_hdl *hdl, void *addr, size_t nbytes);
size_t
sio_write(struct sio_hdl *hdl, const void *addr, size_t nbytes);
void
sio_onmove(struct sio_hdl *hdl, void (*cb)(void *arg, int delta), void *arg);
int
sio_nfds(struct sio_hdl *hdl);
int
sio_pollfd(struct sio_hdl *hdl, struct pollfd *pfd, int events);
int
sio_revents(struct sio_hdl *hdl, struct pollfd *pfd);
int
sio_eof(struct sio_hdl *hdl);
int
sio_setvol(struct sio_hdl *hdl, unsigned int vol);
int
sio_onvol(struct sio_hdl *hdl, void (*cb)(void *arg, unsigned int vol), void *arg);
void
sio_initpar(struct sio_par *par);
unsigned int
SIO_BPS(unsigned int bits);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sndio</code> library allows user processes to access audio(4) hardware and the sndiod(8) audio server in a uniform way.</p> <h3>Opening and closing an audio device</h3>
<p>First the application must call the <code>sio_open</code>() function to obtain a handle to the device; later it will be passed as the <var>hdl</var> argument of most other functions. The <var>name</var> parameter gives the device string discussed in sndio(7). In most cases it should be set to <code>SIO_DEVANY</code> to allow the user to select it using the <code>AUDIODEVICE</code> environment variable.</p>
<p>The following values of the <var>mode</var> parameter are supported:</p>
<dl> 
<dt><code>SIO_PLAY</code></dt> 
<dd>Play-only mode: data written will be played by the device.</dd> 
<dt><code>SIO_REC</code></dt> 
<dd>Record-only mode: samples are recorded by the device and must be read.</dd> 
<dt><code>SIO_PLAY</code> | <code>SIO_REC</code></dt> 
<dd>The device plays and records synchronously; this means that the n-th recorded sample was physically sampled exactly when the n-th played sample was actually played.</dd>
</dl>
<p>If the <var>nbio_flag</var> argument is true (i.e. non-zero), then the <code>sio_read</code>() and <code>sio_write</code>() functions (see below) will be non-blocking.</p>
<p>The <code>sio_close</code>() function stops the device as if <code>sio_stop</code>() is called and frees the handle. Thus, no samples submitted with <code>sio_write</code>() are discarded.</p> <h3>Negotiating audio parameters</h3>
<p>Audio samples are interleaved. A frame consists of one sample for each channel. For example, a 16-bit stereo encoding has two samples per frame and, two bytes per sample (thus 4 bytes per frame).</p>
<p>The set of parameters of the device that can be controlled is given by the following structure:</p> <pre>struct sio_par {
	unsigned int bits;	/* bits per sample */
	unsigned int bps;	/* bytes per sample */
	unsigned int sig;	/* 1 = signed, 0 = unsigned int */
	unsigned int le;	/* 1 = LE, 0 = BE byte order */
	unsigned int msb;	/* 1 = MSB, 0 = LSB aligned */
	unsigned int rchan;	/* number channels for recording */
	unsigned int pchan;	/* number channels for playback */
	unsigned int rate;	/* frames per second */
	unsigned int appbufsz;	/* minimum buffer size without xruns */
	unsigned int bufsz;	/* end-to-end buffer size (read-only) */
	unsigned int round;	/* optimal buffer size divisor */
#define SIO_IGNORE	0	/* pause during xrun */
#define SIO_SYNC	1	/* resync after xrun */
#define SIO_ERROR	2	/* terminate on xrun */
	unsigned int xrun;	/* what to do on overrun/underrun */
};</pre> <p>The parameters are as follows:</p>
<dl> 
<dt><var>bits</var></dt> 
<dd>Number of bits per sample: must be between 1 and 32.</dd> 
<dt><var>bps</var></dt> 
<dd>Bytes per samples; if specified, it must be large enough to hold all bits. By default it's set to the smallest power of two large enough to hold <var>bits</var>.</dd> 
<dt><var>sig</var></dt> 
<dd>If set (i.e. non-zero) then the samples are signed, else unsigned.</dd> 
<dt><var>le</var></dt> 
<dd>If set, then the byte order is little endian, else big endian; it's meaningful only if <var>bps</var> &gt; 1.</dd> 
<dt><var>msb</var></dt> 
<dd>If set, then the <var>bits</var> are aligned in the packet to the most significant bit (i.e. lower bits are padded), else to the least significant bit (i.e. higher bits are padded); it's meaningful only if <var>bits</var> &lt; <var>bps</var> * 8.</dd> 
<dt><var>rchan</var></dt> 
<dd>The number of recorded channels; meaningful only if <code>SIO_REC</code> mode was selected.</dd> 
<dt><var>pchan</var></dt> 
<dd>The number of played channels; meaningful only if <code>SIO_PLAY</code> mode was selected.</dd> 
<dt><var>rate</var></dt> 
<dd>The sampling frequency in Hz.</dd> 
<dt><var>appbufsz</var></dt> 
<dd>Size of the buffer in frames the application must maintain non-empty (on the play end) or non-full (on the record end) by calling <code>sio_write</code>() or <code>sio_read</code>() fast enough to avoid overrun or underrun conditions. The audio subsystem may use additional buffering, thus this parameter cannot be used for latency calculations.</dd> 
<dt><var>bufsz</var></dt> 
<dd>The maximum number of frames that may be buffered. This parameter takes into account any buffers, and can be used for latency calculations. It is read-only.</dd> 
<dt><var>round</var></dt> 
<dd>Optimal number of frames that the application buffers should be a multiple of, to get best performance. Applications can use this parameter to round their block size.</dd> 
<dt><var>xrun</var></dt> 
<dd>The action when the client doesn't accept recorded data or doesn't provide data to play fast enough; it can be set to one of the <code>SIO_IGNORE</code>, <code>SIO_SYNC</code>, or <code>SIO_ERROR</code> constants.</dd>
</dl>
<p>The following approach is recommended to negotiate device parameters:</p>
<ul> <li>Initialize a <var>sio_par</var> structure using <code>sio_initpar</code>() and fill it with the desired parameters. Then call <code>sio_setpar</code>() to request the device to use them. Parameters left unset in the <var>sio_par</var> structure will be set to device-specific defaults.</li> <li>Call <code>sio_getpar</code>() to retrieve the actual parameters of the device and check that they are usable. If they are not, then fail or set up a conversion layer. Sometimes the rate set can be slightly different to what was requested. A difference of about 0.5% is not audible and should be ignored.</li>
</ul>
<p>Parameters cannot be changed after <code>sio_start</code>() has been called, <code>sio_stop</code>() or <code>sio_flush</code>() must be called before parameters can be changed.</p>
<p>If the device is exposed by the sndiod(8) server, which is the default configuration, a transparent emulation layer will automatically be set up, and in this case any combination of rate, encoding and numbers of channels is supported.</p>
<p>To ease filling the <var>sio_par</var> structure, the following macros can be used:</p>
<dl> 
<dt><code>SIO_BPS</code>(<var>bits</var>)</dt> 
<dd>Return the smallest value for <var>bps</var> that is a power of two and that is large enough to hold <var>bits</var>.</dd> 
<dt><code>SIO_LE_NATIVE</code></dt> 
<dd>Can be used to set the <var>le</var> parameter when native byte order is required. It is 1 if the native byte order is little endian or 0 otherwise.</dd>
</dl> <h3>Getting device capabilities</h3>
<p>There's no way to get an exhaustive list of all parameter combinations the device supports. Applications that need to have a set of working parameter combinations in advance can use the <code>sio_getcap</code>() function. However, for most new applications it's generally not recommended to use <code>sio_getcap</code>(). Instead, follow the recommendations for negotiating device parameters (see above).</p>
<p>The <var>sio_cap</var> structure contains the list of parameter configurations. Each configuration contains multiple parameter sets. The application must examine all configurations, and choose its parameter set from <i>one</i> of the configurations. Parameters of different configurations <i>are not</i> usable together.</p> <pre>struct sio_cap {
	struct sio_enc {		/* allowed encodings */
		unsigned int bits;
		unsigned int bps;
		unsigned int sig;
		unsigned int le;
		unsigned int msb;
	} enc[SIO_NENC];
	unsigned int rchan[SIO_NCHAN];	/* allowed rchans */
	unsigned int pchan[SIO_NCHAN];	/* allowed pchans */
	unsigned int rate[SIO_NRATE];	/* allowed rates */
	unsigned int nconf;		/* num. of confs[] */
	struct sio_conf {
		unsigned int enc;	/* bitmask of enc[] indexes */
		unsigned int rchan;	/* bitmask of rchan[] indexes */
		unsigned int pchan;	/* bitmask of pchan[] indexes */
		unsigned int rate;	/* bitmask of rate[] indexes */
	} confs[SIO_NCONF];
};</pre> <p>The parameters are as follows:</p>
<dl> 
<dt><var>enc</var>[<code>SIO_NENC</code>]</dt> 
<dd>Array of supported encodings. The tuple of <var>bits</var>, <var>bps</var>, <var>sig</var>, <var>le</var>, and <var>msb</var> parameters are usable in the corresponding parameters of the <var>sio_par</var> structure.</dd> 
<dt><var>rchan</var>[<code>SIO_NCHAN</code>]</dt> 
<dd>Array of supported channel numbers for recording usable in the <var>sio_par</var> structure.</dd> 
<dt><var>pchan</var>[<code>SIO_NCHAN</code>]</dt> 
<dd>Array of supported channel numbers for playback usable in the <var>sio_par</var> structure.</dd> 
<dt><var>rate</var>[<code>SIO_NRATE</code>]</dt> 
<dd>Array of supported sample rates usable in the <var>sio_par</var> structure.</dd> 
<dt><var>nconf</var></dt> 
<dd>Number of different configurations available, i.e. number of filled elements of the <var>confs</var>[] array.</dd> 
<dt><var>confs</var>[<code>SIO_NCONF</code>]</dt> 
<dd>Array of available configurations. Each configuration contains bitmasks indicating which elements of the above parameter arrays are valid for the given configuration. For instance, if the second bit of <var>rate</var> is set, in the <var>sio_conf</var> structure, then the second element of the <var>rate</var>[<code>SIO_NRATE</code>] array of the <var>sio_cap</var> structure is valid for this configuration. As such, when reading the array elements in the <var>sio_cap</var> structure, the corresponding <var>sio_conf</var> bitmasks should always be used.</dd>
</dl> <h3>Starting and stopping the device</h3>
<p>The <code>sio_start</code>() function prepares the device to start. Once the play buffer is full, i.e. <var>sio_par.bufsz</var> samples are queued with <code>sio_write</code>(), playback starts automatically. If record-only mode is selected, then <code>sio_start</code>() starts recording immediately. In full-duplex mode, playback and recording will start synchronously as soon as the play buffer is full.</p>
<p>The <code>sio_stop</code>() function puts the audio subsystem in the same state as before <code>sio_start</code>() was called. It stops recording, drains the play buffer and then stops playback. If samples to play are queued but playback hasn't started yet then playback is forced immediately; playback will actually stop once the buffer is drained. In no case are samples in the play buffer discarded.</p>
<p>The <code>sio_flush</code>() function stops playback and recording immediately, possibly discarding play buffer contents, and puts the audio subsystem in the same state as before <code>sio_start</code>() was called.</p> <h3>Playing and recording</h3>
<p>When record mode is selected, the <code>sio_read</code>() function must be called to retrieve recorded data; it must be called often enough to ensure that internal buffers will not overrun. It will store at most <var>nbytes</var> bytes at the <var>addr</var> location and return the number of bytes stored. Unless the <var>nbio_flag</var> flag is set, it will block until data becomes available and will return zero only on error.</p>
<p>Similarly, when play mode is selected, the <code>sio_write</code>() function must be called to provide data to play. Unless the <var>nbio_flag</var> is set, <code>sio_write</code>() will block until the requested amount of data is written.</p> <h3>Non-blocking mode operation</h3>
<p>If the <var>nbio_flag</var> is set on <code>sio_open</code>(), then the <code>sio_read</code>() and <code>sio_write</code>() functions will never block; if no data is available, they will return zero immediately.</p>
<p>The <a href="/docs/linux/man/2-poll/">poll</a>(2) system call can be used to check if data can be read from or written to the device. The <code>sio_pollfd</code>() function fills the array <var>pfd</var> of <var>pollfd</var> structures, used by <a href="/docs/linux/man/2-poll/">poll</a>(2), with <var>events</var>; the latter is a bit-mask of <code>POLLIN</code> and <code>POLLOUT</code> constants; refer to <a href="/docs/linux/man/2-poll/">poll</a>(2) for more details. The <code>sio_revents</code>() function returns the bit-mask set by <a href="/docs/linux/man/2-poll/">poll</a>(2) in the <var>pfd</var> array of <var>pollfd</var> structures. If <code>POLLIN</code> is set, recorded samples are available in the device buffer and can be read with <code>sio_read</code>(). If <code>POLLOUT</code> is set, space is available in the device buffer and new samples to play can be submitted with <code>sio_write</code>(). <code>POLLHUP</code> may be set if an error occurs, even if it is not selected with <code>sio_pollfd</code>().</p>
<p>The size of the <var>pfd</var> array, which the caller must pre-allocate, is provided by the <code>sio_nfds</code>() function.</p> <h3>Synchronizing non-audio events to the audio stream in real-time</h3>
<p>In order to perform actions at precise positions of the audio stream, such as displaying video in sync with the audio stream, the application must be notified in real-time of the exact position in the stream the hardware is processing.</p>
<p>The <code>sio_onmove</code>() function can be used to register the <code>cb</code>() callback function called at regular time intervals. The <var>delta</var> argument contains the number of frames the hardware played and/or recorded since the last call of <code>cb</code>(). It is called by <code>sio_read</code>(), <code>sio_write</code>(), and <code>sio_revents</code>(). When the first sample is played and/or recorded, right after the device starts, the callback is invoked with a zero <var>delta</var> argument. The value of the <var>arg</var> pointer is passed to the callback and can contain anything.</p>
<p>If desired, the application can maintain the current position by starting from zero (when <code>sio_start</code>() is called) and adding to the current position <var>delta</var> every time <code>cb</code>() is called.</p> <h3>Measuring the latency and buffers usage</h3>
<p>The playback latency is the delay it will take for the frame just written to become audible, expressed in number of frames. The exact playback latency can be obtained by subtracting the current position from the number of frames written. Once playback is actually started (first sample audible), the latency will never exceed the <var>bufsz</var> parameter (see the sections above). There's a phase during which <code>sio_write</code>() only queues data; once there's enough data, actual playback starts. During this phase talking about latency is meaningless.</p>
<p>In any cases, at most <var>bufsz</var> frames are buffered. This value takes into account all buffers. The number of frames stored is equal to the number of frames written minus the current position.</p>
<p>The recording latency is obtained similarly, by subtracting the number of frames read from the current position.</p>
<p>Note that <code>sio_write</code>() might block even if there is buffer space left; using the buffer usage to guess if <code>sio_write</code>() would block is false and leads to unreliable programs – consider using <a href="/docs/linux/man/2-poll/">poll</a>(2) for this.</p> <h3>Handling buffer overruns and underruns</h3>
<p>When the application cannot accept recorded data fast enough, the record buffer (of size <var>appbufsz</var>) might overrun; in this case recorded data is lost. Similarly if the application cannot provide data to play fast enough, the play buffer underruns and silence is played instead. Depending on the <var>xrun</var> parameter of the <var>sio_par</var> structure, the audio subsystem will behave as follows:</p>
<dl> 
<dt><code>SIO_IGNORE</code></dt> 
<dd>The device pauses during overruns and underruns, thus the current position (obtained through <code>sio_onmove</code>()) stops being incremented. Once the overrun and/or underrun condition is gone, the device resumes; play and record are always kept in sync. With this mode, the application cannot notice underruns and/or overruns and shouldn't care about them. <p>This mode is the default. It's suitable for applications, like audio players and telephony, where time is not important and overruns or underruns are not short.</p> </dd> 
<dt><code>SIO_SYNC</code></dt> 
<dd>If the play buffer underruns, then silence is played, but in order to reach the right position in time, the same amount of written samples will be discarded once the application is unblocked. Similarly, if the record buffer overruns, then samples are discarded, but the same amount of silence will be returned later. The current position (obtained through <code>sio_onmove</code>()) is still incremented. When the play buffer underruns the play latency might become negative; when the record buffer overruns, the record latency might become larger than <var>bufsz</var>. <p>This mode is suitable for applications, like music production, where time is important and where underruns or overruns are short and rare.</p> </dd> 
<dt><code>SIO_ERROR</code></dt> 
<dd>With this mode, on the first play buffer underrun or record buffer overrun, playback and/or recording is terminated and no other function than <code>sio_close</code>() will succeed. <p>This mode is mostly useful for testing.</p> </dd>
</dl> <h3>Controlling the volume</h3>
<p>The <code>sio_setvol</code>() function can be used to set playback attenuation. The <var>vol</var> parameter takes a value between 0 (maximum attenuation) and <code>SIO_MAXVOL</code> (no attenuation). It specifies the weight the audio subsystem will give to this stream. It is not meant to control hardware parameters like speaker gain; the mixerctl(8) interface should be used for that purpose instead.</p>
<p>An application can use the <code>sio_onvol</code>() function to register a callback function that will be called each time the volume is changed, including when <code>sio_setvol</code>() is used. The callback is always invoked when <code>sio_onvol</code>() is called in order to provide the initial volume. An application can safely assume that once <code>sio_onvol</code>() has returned a non-zero value, the callback has been invoked and thus the current volume is available. If there's no volume setting available, <code>sio_onvol</code>() returns 0 and the callback is never invoked and calls to <code>sio_setvol</code>() are ignored.</p>
<p>The <code>sio_onvol</code>() function can be called with a <code>NULL</code> argument to check whether a volume knob is available.</p> <h3>Error handling</h3>
<p>Errors related to the audio subsystem (like hardware errors, dropped connections) and programming errors (e.g. call to <code>sio_read</code>() on a play-only stream) are considered fatal. Once an error occurs, all functions taking a <var>sio_hdl</var> argument, except <code>sio_close</code>() and <code>sio_eof</code>(), stop working (i.e. always return 0). The <code>sio_eof</code>() function can be used at any stage.</p> <h2>RETURN VALUES</h2>
<p>The <code>sio_open</code>() function returns the newly created handle on success or <code>NULL</code> on failure.</p>
<p>The <code>sio_setpar</code>(), <code>sio_getpar</code>(), <code>sio_getcap</code>(), <code>sio_start</code>(), <code>sio_stop</code>(), <code>sio_flush</code>(), and <code>sio_setvol</code>() functions return 1 on success and 0 on failure.</p>
<p>The <code>sio_pollfd</code>() function returns the number of <var>pollfd</var> structures filled. The <code>sio_nfds</code>() function returns the number of <var>pollfd</var> structures the caller must preallocate in order to be sure that <code>sio_pollfd</code>() will never overrun.</p>
<p>The <code>sio_read</code>() and <code>sio_write</code>() functions return the number of bytes transferred.</p>
<p>The <code>sio_eof</code>() function returns 0 if there's no pending error, and a non-zero value if there's an error.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>AUDIODEVICE</code></dt> 
<dd>Device to use if <code>sio_open</code>() is called with <code>SIO_DEVANY</code> as the <var>name</var> argument.</dd> 
<dt><code>SNDIO_DEBUG</code></dt> 
<dd>The debug level: may be a value between 0 and 2.</dd>
</dl> <h2>SEE ALSO</h2>
<p>mio_open(3), sioctl_open(3), audio(4), sndio(7), sndiod(8), audio(9)</p> <h2>HISTORY</h2>
<p>These functions first appeared in OpenBSD 4.5.</p> <h2>AUTHORS</h2>
<p>Alexandre Ratchov &lt;<a href="mailto:ratchov@openbsd.org">ratchov@openbsd.org</a>&gt;</p> <h2>BUGS</h2>
<p>The audio(4) driver doesn't drain playback buffers, thus if sndio is used to directly access an audio(4) device, the <code>sio_stop</code>() function will stop playback immediately.</p>
<p>If the application doesn't consume recorded data fast enough then “control messages” from the sndiod(8) server are delayed and consequently <code>sio_onmove</code>() callback or volume changes may be delayed.</p>
<p>The <code>sio_open</code>(), <code>sio_setpar</code>(), <code>sio_getpar</code>(), <code>sio_getcap</code>(), <code>sio_start</code>(), <code>sio_stop</code>(), and <code>sio_flush</code>() functions may block for a very short period of time, thus they should be avoided in code sections where blocking is not desirable.</p>
