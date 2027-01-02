---
title: "XPresentPixmap(3)"
name: "xpresentpixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpresentpixmap/"
description: "XPresentPixmap – provide pixmap for presentation as window contents"
---

<p>XPresentPixmap – provide pixmap for presentation as window contents</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/extensions/Xpresent.h&gt;</p>
<pre>void XPresentPixmap (Display *<i>display</i>,
	Window <i>window</i>,
	Pixmap <i>pixmap</i>,
	uint32_t <i>serial</i>,
	XserverRegion <i>valid</i>,
	XserverRegion <i>update</i>,
	int <i>x_off</i>,
	int <i>y_off</i>,
	RRCrtc <i>target_crtc</i>,
	XSyncFence <i>wait_fence</i>,
	XSyncFence <i>idle_fence</i>,
	uint32_t <i>options</i>,
	uint64_t <i>target_msc</i>,
	uint64_t <i>divisor</i>,
	uint64_t <i>remainder</i>,
	XPresentNotify <i>*notifies</i>,
	int <i>nnotifies</i>);</pre> <h2>DESCRIPTION</h2>
<p><b>XPresentPixmap</b> provides new content for the specified <i>window</i>, on the X server specified by <i>display</i>, to be made visible at the specified time (defined by <i>target-msc</i>, <i>divisor</i> and <i>remainder</i>). If the depth of <i>pixmap</i> and <i>window</i> do not match, a Match error will be generated.</p>
<p><i>serial</i> is an arbitrary client-specified value which will be returned in the associated <b>PresentCompleteNotify</b> event so that the client can associate the event and request.</p>
<p><i>valid-area</i> defines the portion of <i>pixmap</i> which contains valid window contents, or None if the pixmap contains valid contents for the whole window.</p>
<p><i>update-area</i> defines the subset of the window to be updated, or None if the whole window is to be updated.</p>
<p><b>XPresentPixmap</b> may use any region of <i>pixmap</i> which contains <i>update-area</i> and which is contained by <i>valid-area</i>. In other words, areas inside <i>update-area</i> will be presented from <i>pixmap</i>, areas outside <i>valid-area</i> will not be presented from <i>pixmap</i> and areas inside <i>valid-area</i> but outside <i>update-area</i> may or may not be presented at the discretion of the X server.</p>
<p><i>x-off</i> and <i>y-off</i> define the location in the window where the 0,0 location of the pixmap will be presented. <i>valid-area</i> and <i>update-area</i> are relative to the pixmap.</p>
<p><i>wait-fence</i> and <i>idle-fence</i> are fences from the XSync extension, which may be created with <b>XSyncCreateFence</b>().</p>
<p>The X server will block the presentation action until <i>wait-fence</i> is triggered, but the <b>XPresentPixmap</b> function returns immediately.</p>
<p>When the X server has finished using <i>pixmap</i> for this operation, it will send a <b>PresentIdleNotify</b> event and arrange for any <i>idle-fence</i> to be triggered. This may be at any time following the <b>PresentPixmap</b> request -- the contents may be immediately copied to another buffer, copied just in time for the vblank interrupt or the pixmap may be used directly for display (in which case it will be busy until some future <b>PresentPixmap</b> operation).</p>
<p>If <i>idle-fence</i> is not None, then the client guarantees to the X server that it will wait for that fence to be signalled before it uses the pixmap again. If <i>idle-fence</i> is None, then the X server must arrange for the pixmap to be re-usable by the client as soon as the <b>PresentIdleNotify</b> event has been received. Note that if <b>PresentCapabilityFence</b> is set for the associated CRTC, then clients should use fences to improve overall system performance. If <b>PresentCapabilityFence</b> is not set, then using fences offers no benefit, but also no cost.</p>
<p>If <i>target-msc</i> is greater than the current msc for <i>window</i>, the presentation will occur at (or after) the <i>target-msc</i> field. Otherwise, the presentation will occur after the next field where msc % <i>divisor</i> == <i>remainder</i>.</p>
<p>If <i>target-crtc</i> is None, then the X server will choose a suitable CRTC for synchronization.</p>
<p>If <i>options</i> contains <b>PresentOptionAsync</b>, and the <i>target-msc</i> is less than or equal to the current Media Stream Counter (msc) for <i>window</i>, then the operation will be performed as soon as possible, not necessarily waiting for the next vertical blank interval.</p>
<p>If <i>options</i> contains <b>PresentOptionCopy</b>, then <i>pixmap</i> will be idle, and <i>idle-fence</i> triggered as soon as the operation occurs. If <i>options</i> contains <b>PresentOptionUST</b>, then <i>target-msc</i>, <i>divisor</i>, and <i>remainder</i> will all be interpreted as UST values instead of MSC values and the frame update will be scheduled for the specified UST time, If the <i>target-crtc</i> supports <b>PresentCapabilityUST</b>, then the swap time will be as close to the target time as the driver can manage. Otherwise, the server will take the target UST time and convert it to a suitable target MSC value.</p>
<p>If <i>options</i> contains <b>PresentOptionSuboptimal</b>, then the <b>PresentCompleteNotify</b> event can have mode <b>PresentCompleteModeSuboptimalCopy</b> as the client supports it.</p>
<p>After the presentation occurs, a <b>PresentCompleteNotify</b> event with kind <b>PresentCompleteKindPixmap</b> will be generated, both to <i>window</i> as well as all members of <i>notifies</i>. <i>notifies</i> is specified as an array of <b>XPresentNotify</b> structures with <i>nnotifies</i> members in the array.</p>
<p>If <i>window</i> is destroyed before the presentation occurs, then the presentation action will not be completed.</p>
<p>The X server holds a reference to <i>pixmap</i> until the presentation occurs, so <i>pixmap</i> may be immediately freed after the request executes, even if that is before the presentation occurs.</p>
<p>If <i>idle-fence</i> is destroyed before the presentation occurs, then <i>idle-fence</i> will not be signaled but the presentation will occur normally.</p>
<p>If <i>wait-fence</i> is destroyed before it becomes triggered, then the presentation operation will no longer wait for it and will occur when the other conditions are satisfied.</p> <h2>SEE ALSO</h2>
<p><b>Xpresent</b>(3), <b>XPresentNotifyMSC</b>(3), <b>XPresentQueryCapabilities</b>(3), <b>XPresentSelectInput</b>(3)</p> <h2>AUTHORS</h2>
<p>Keith Packard, Intel</p>
