---
title: "xputbackevent(3)"
name: "xputbackevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xputbackevent/"
description: "XPutBackEvent – put events back on the queue"
---

<p>XPutBackEvent – put events back on the queue</p> <h2>SYNTAX</h2>
<p>XPutBackEvent(Display *<i>display</i>, XEvent *<i>event</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the event.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XPutBackEvent</b> function pushes an event back onto the head of the display's event queue by copying the event into the queue. This can be useful if you read an event and then decide that you would rather deal with it later. There is no limit to the number of times in succession that you can call <b>XPutBackEvent</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xifevent/">XIfEvent</a></b>(3), <b><a href="/docs/linux/man/3-xnextevent/">XNextEvent</a></b>(3), <b><a href="/docs/linux/man/3-xsendevent/">XSendEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
