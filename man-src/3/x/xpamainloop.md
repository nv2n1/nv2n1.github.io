---
title: "xpamainloop(3)"
name: "xpamainloop"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpamainloop/"
description: "XPAMainLoop – optional main loop for XPA"
---

<p><b>XPAMainLoop - optional main loop for XPA</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  void XPAMainLoop();</code></pre><h2>DESCRIPTION</h2>
<p>Once XPA access points have been defined, a program must enter an event loop to watch for requests from external programs. This can be done in a variety of ways, depending on whether the event loop is processing events other than XPA events. In cases where there are no non-XPA events to be processed, the program can simply call the <i>XPAMainLoop()</i> event loop. This loop is implemented essentially as follows (error checking is simplified in this example):</p>

<pre>  FD_ZERO(&amp;readfds);
  while( XPAAddSelect(NULL, &amp;readfds) ){
    if( sgot = select(swidth, &amp;readfds, NULL, NULL, NULL) &gt;0 )
      XPAProcessSelect(&amp;readfds, 0);
    else
      break;
    FD_ZERO(&amp;readfds);
  }
</pre>
<p>The <i>XPAAddSelect()</i> routine sets up the <i>select()</i> readfds variable so that <i>select()</i> will wait for I/O on all the active XPA channels. It returns the number of XPAs that are active; the loop will end when there are no active XPAs. The standard <i>select()</i> routine is called to wait for an external I/O request. Since no timeout struct is passed in argument 5, the <i>select()</i> call hangs until there is an external request. When an external I/O request is made, the <i>XPAProcessSelect()</i> routine is executed to process the pending requests. In this routine, the maxreq value determines how many requests will be processed: if maxreq &lt;=0, then all currently pending requests will be processed. Otherwise, up to maxreq requests will be processed. (The most usual values for maxreq is 0 to process all requests.)</p>
<p>If a program has its own Unix <i>select()</i> loop, then XPA access points can be added to it by using a variation of the standard XPAMainLoop:</p>

<pre>  XPAAddSelect(xpa, &amp;readfds);
  [app-specific ...]
  if( select(width, &amp;readfds, ...) ){
    XPAProcessSelect(&amp;readfds, maxreq);
    [app-specific ...]
    FD_ZERO(&amp;readfds);
  }
</pre>
<p><i>XPAAddSelect()</i> is called before <i>select()</i> to add the access points. If the first argument is NULL, then all active XPA access points are added. Otherwise only the specified access point is added. After <i>select()</i> is called, the <i>XPAProcessSelect()</i> routine can be called to process XPA requests. Once again, the maxreq value determines how many requests will be processed: if maxreq &lt;=0, then all currently pending requests will be processed. Otherwise, up to maxreq requests will be processed.</p>
<p>XPA access points can be added to Xt event loops (using <i>XtAppMainLoop()</i>) and Tcl/Tk event loops (using vwait and the Tk loop). When using XPA with these event loops, you only need to call:</p>
<p>int XPAXtAddInput(XtAppContext app, XPA xpa)</p>
<p>or</p>

<pre>  int XPATclAddInput(XPA xpa)
</pre>
<p>respectively before entering the loop.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
