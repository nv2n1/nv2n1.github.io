---
title: "poll_scroll(3)"
name: "poll_scroll"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poll_scroll/"
description: "poll_scroll – Checks the status of a scroll request with triple buffering. Allegro game programming library."
---

<p>poll_scroll – Checks the status of a scroll request with triple buffering. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int poll_scroll();</code></pre><h2>DESCRIPTION</h2>
<p>This function is used for triple buffering. It checks the status of a hardware scroll previously initiated by the request_scroll() routine.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero if it is still waiting to take place, and zero if the requested scroll has already happened.</p>
 <h2>SEE ALSO</h2>
<p><b>request_scroll</b>(3alleg4), <b>request_video_bitmap</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
