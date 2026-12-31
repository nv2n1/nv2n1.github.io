---

title: "libinput-replay(1)"
name: "libinput-replay"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-replay/"
description: "libinput-replay – replay kernel events from a recording"
---

<p>libinput-replay – replay kernel events from a recording</p> <h2>SYNOPSIS</h2>
<pre><code>libinput replay [options] recording</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput replay</b> tool replays kernel events from a device recording made by the <b>libinput <a href="/docs/linux/man/1-record/">record</a>(1)</b> tool. This tool needs to run as root to create a device and/or replay events.</p>
<p>If the recording contains more than one device, all devices are replayed simultaneously.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--once</b></dt> 
<dd>Only replay the recording once, then exit.</dd> 
<dt><b>--replay-after=s</b></dt> 
<dd>Replay the recording after waiting for s seconds. This replaces the default interactive prompt to start the replay.</dd>
</dl> <h2>NOTES</h2>
<p>This tool replays events from a recording through the the kernel and is independent of libinput. In other words, updating or otherwise changing libinput will not alter the output from this tool. libinput itself does not need to be in use to replay events.</p>
<p>This tool does not replay kernel-emulated key repeat events (events of type <i>EV_KEY</i> with a value of 2).</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
