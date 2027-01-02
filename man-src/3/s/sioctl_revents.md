---
title: "sioctl_revents(3)"
name: "sioctl_revents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sioctl_revents/"
description: "sioctl_open, sioctl_close, sioctl_ondesc, sioctl_onval, sioctl_setval, sioctl_nfds, sioctl_pollfd, sioctl_eof – interface to audio parameters"
---

<p><code>sioctl_open</code>, <code>sioctl_close</code>, <code>sioctl_ondesc</code>, <code>sioctl_onval</code>, <code>sioctl_setval</code>, <code>sioctl_nfds</code>, <code>sioctl_pollfd</code>, <code>sioctl_eof</code> – interface to audio parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sndio.h&gt;
struct sioctl_hdl *
sioctl_open(const char *name, unsigned int mode, int nbio_flag);
void
sioctl_close(struct sioctl_hdl *hdl);
int
sioctl_ondesc(struct sioctl_hdl *hdl, void (*cb)(void *arg, struct sioctl_desc *desc, int val), void *arg);
int
sioctl_onval(struct sioctl_hdl *hdl, void (*cb)(void *arg, unsigned int addr, unsigned int val), void *arg);
int
sioctl_setval(struct sioctl_hdl *hdl, unsigned int addr, unsigned int val);
int
sioctl_nfds(struct sioctl_hdl *hdl);
int
sioctl_pollfd(struct sioctl_hdl *hdl, struct pollfd *pfd, int events);
int
sioctl_revents(struct sioctl_hdl *hdl, struct pollfd *pfd);
int
sioctl_eof(struct sioctl_hdl *hdl);</code></pre><h2>DESCRIPTION</h2>
<p>Audio devices may expose a number of controls, like the playback volume control. Each control has an integer <i>address</i> and an integer <i>value</i>. Some values are boolean and can only be switched to either 0 (off) or 1 (on). Any control may be changed by submitting a new value to its address. When values change, asynchronous notifications are sent.</p>
<p>Control descriptions are available, allowing them to be grouped and represented in a human readable form.</p> <h3>Opening and closing the control device</h3>
<p>First the application must call the <code>sioctl_open</code>() function to obtain a handle that will be passed as the <var>hdl</var> argument to other functions.</p>
<p>The <var>name</var> parameter gives the device string discussed in sndio(7). In most cases it should be set to SIO_DEVANY to allow the user to select it using the <code>AUDIODEVICE</code> environment variable. The <var>mode</var> parameter is a bitmap of the <code>SIOCTL_READ</code> and <code>SIOCTL_WRITE</code> constants indicating whether control values can be read and modified respectively.</p>
<p>If the <var>nbio_flag</var> argument is 1, then the <code>sioctl_setval</code>() function (see below) may fail instead of blocking and the <code>sioctl_ondesc</code>() function doesn't block.</p>
<p>The <code>sioctl_close</code>() function closes the control device and frees any allocated resources associated with the handle.</p> <h3>Control descriptions</h3>
<p>The <code>sioctl_ondesc</code>() function can be used to obtain the description of all available controls and their initial values. It registers a callback function that is immediately invoked for all controls. It is called once with a <code>NULL</code> argument to indicate that the full description was sent and that the caller has a consistent representation of the control set.</p>
<p>Then, whenever a control description changes, the callback is invoked with the updated information followed by a call with a <code>NULL</code> argument.</p>
<p>Controls are described by the <var>sioctl_desc</var> structure as follows:</p> <pre>struct sioctl_node {
	char name[SIOCTL_NAMEMAX];	/* ex. &quot;spkr&quot; */
	int unit;			/* optional number or -1 */
};

struct sioctl_desc {
	unsigned int addr;		/* control address */
#define SIOCTL_NONE		0	/* deleted */
#define SIOCTL_NUM		2	/* integer in the maxval range */
#define SIOCTL_SW		3	/* on/off switch (1 or 0) */
#define SIOCTL_VEC		4	/* number, element of vector */
#define SIOCTL_LIST		5	/* switch, element of a list */
#define SIOCTL_SEL		6	/* element of a selector */
	unsigned int type;		/* one of above */
	char func[SIOCTL_NAMEMAX];	/* function name, ex. &quot;level&quot; */
	char group[SIOCTL_NAMEMAX];	/* group this control belongs to */
	struct sioctl_node node0;	/* affected node */
	struct sioctl_node node1;	/* dito for SIOCTL_{VEC,LIST,SEL} */
	unsigned int maxval;		/* max value */
	char display[SIOCTL_DISPLAYMAX];	/* free-format hint */
};</pre> <p>The <var>addr</var> attribute is the control address, usable with <code>sioctl_setval</code>() to set its value.</p>
<p>The <var>type</var> attribute indicates what the structure describes. Possible types are:</p>
<dl> 
<dt><code>SIOCTL_NONE</code></dt> 
<dd>A previously valid control was deleted.</dd> 
<dt><code>SIOCTL_NUM</code></dt> 
<dd>An integer control in the range from 0 to <var>maxval</var>, inclusive. For instance the volume of the speaker.</dd> 
<dt><code>SIOCTL_SW</code></dt> 
<dd>A boolean control. For instance the switch to mute the speaker.</dd> 
<dt><code>SIOCTL_VEC</code></dt> 
<dd>Element of an array of integer controls. For instance the knob to control the amount of signal flowing from the line input to the speaker.</dd> 
<dt><code>SIOCTL_LIST</code></dt> 
<dd>An element of an array of boolean switches. For instance the line-in position of the speaker source selector.</dd> 
<dt><code>SIOCTL_SEL</code></dt> 
<dd>Same as <code>SIOCTL_LIST</code> but exactly one element is selected at a time.</dd>
</dl>
<p>The <var>func</var> attribute is the name of the parameter being controlled. There may be no parameters of different types with the same name.</p>
<p>The <var>node0</var> and <var>node1</var> attributes indicate the names of the controlled nodes, typically channels of audio streams. <var>node1</var> is meaningful for <code>SIOCTL_VEC</code>, <code>SIOCTL_LIST</code>, and <code>SIOCTL_SEL</code> only.</p>
<p>Names in the <var>node0</var> and <var>node1</var> attributes and <var>func</var> are strings usable as unique identifiers within the given <var>group</var>.</p>
<p>The <var>maxval</var> attribute indicates the maximum value of this control. For boolean control types it is set to 1.</p>
<p>The <var>display</var> attribute contains an optional free-format string providing additional hints about the control, like the hardware model, or the units.</p> <h3>Changing and reading control values</h3>
<p>Controls are changed with the <code>sioctl_setval</code>() function, by giving the index of the control and the new value. The <code>sioctl_onval</code>() function can be used to register a callback which will be invoked whenever a control changes. Integer values are in the range from 0 to <var>maxval</var>.</p> <h3>Interface to <a href="/docs/linux/man/2-poll/">poll</a>(2)</h3>
<p>The <code>sioctl_pollfd</code>() function fills the array <var>pfd</var> of <var>pollfd</var> structures, used by <a href="/docs/linux/man/2-poll/">poll</a>(2), with <var>events</var>; the latter is a bit-mask of <code>POLLIN</code> and <code>POLLOUT</code> constants. <code>sioctl_pollfd</code>() returns the number of <var>pollfd</var> structures filled. The <code>sioctl_revents</code>() function returns the bit-mask set by <a href="/docs/linux/man/2-poll/">poll</a>(2) in the <var>pfd</var> array of <var>pollfd</var> structures. If <code>POLLOUT</code> is set, <code>sioctl_setval</code>() can be called without blocking. <code>POLLHUP</code> may be set if an error occurs, even if it is not selected with <code>sioctl_pollfd</code>(). <code>POLLIN</code> is not used yet.</p>
<p>The <code>sioctl_nfds</code>() function returns the number of <var>pollfd</var> structures the caller must preallocate in order to be sure that <code>sioctl_pollfd</code>() will never overrun.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>AUDIODEVICE</code></dt> 
<dd>The default sndio(7) device used by <code>sioctl_open</code>().</dd>
</dl> <h2>SEE ALSO</h2>
<p>sndioctl(1), <a href="/docs/linux/man/2-poll/">poll</a>(2), sio_open(3), sndio(7)</p> <h2>HISTORY</h2>
<p>These functions first appeared in OpenBSD 6.7.</p> <h2>AUTHORS</h2>
<p>Alexandre Ratchov &lt;<a href="mailto:ratchov@openbsd.org">ratchov@openbsd.org</a>&gt;</p>
