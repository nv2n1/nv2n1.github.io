---
title: "xpaconvert(7)"
name: "xpaconvert"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpaconvert/"
description: "XPAConvert – Converting the XPA API to 2.0"
---

<p><b>XPAConvert - Converting the XPA API to 2.0</b></p> <h2>SYNOPSIS</h2>
<pre><code>This document describes tips for converting from xpa 1.0 (Xt-based xpa) to xpa 2.0 (socket-based xpa).</code></pre><h2>DESCRIPTION</h2>
<p>The following are tips for converting from xpa 1.0 (Xt-based xpa) to xpa 2.0 (socket-based xpa). The changes are straight-forward and almost can be done automatically (we used editor macros for most of the conversion).</p>
<ul> <li>The existence of the cpp XPA_VERSION directive to distinguish between 1.0 (where it is not defined) and 2.0 (where it is defined).</li> <li>Remove the first widget argument from all send and receive server callbacks. Also change first 2 arguments from XtPointer to void *. For example: <p>#ifdef XPA_VERSION static void XPAReceiveFile(client_data, call_data, paramlist, buf, len) <br/> void *client_data; <br/> void *call_data; <br/> char *paramlist; <br/> char *buf; <br/> int len; #else static void XPAReceiveFile(w, client_data, call_data, paramlist, buf, len) <br/> Widget w; <br/> XtPointer client_data; <br/> XtPointer call_data; <br/> char *paramlist; <br/> char *buf; <br/> int len; #endif</p> </li> <li>Server callbacks should be declared as returning int instead of void. They now should return 0 for no errors, -1 for error.</li> <li>The mode flags have changed when defining XPA server callbacks. The old <i>S</i> flag (save buffer) is replaced by <i>freebuf=false</i>. The old <i>E</i> flag (empty buffer is OK) is no longer used (it was an artifact of the X implementation).</li> <li>Change <i>NewXPACommand()</i> to <i>XPAcmdNew()</i>, with the new calling sequence:  <pre>  xpa = NewXPACommand(toplevel, NULL, prefix, NULL);
    </pre> <p>is changed to:</p>  <pre>  xpa = XPACmdNew(xclass, name);
    </pre> </li> <li>Change the <i>AddXPACommand()</i> subroutine name to XPACmdAdd (with the same calling sequence):  <pre>  AddXPACommand(xpa, &quot;file&quot;,
    &quot;\tdisplay a new file\n\t\t  requires: filename&quot;,
    NULL, NULL, NULL, XPAReceiveFile, text, NULL);
    </pre> <p>is changed to:</p>  <pre>  XPACmdAdd(xpa, &quot;file&quot;,
    &quot;\tdisplay a new file\n\t\t  requires: filename&quot;,
    NULL, NULL, NULL, XPAReceiveFile, text, NULL);
    </pre> </li> <li>The <i>XPAXtAppInput()</i> routine should be called just before <i>XtAppMainLoop()</i> to add xpa fds to the Xt event loop:  <pre>  /* add the xpas to the Xt loop */
  XPAXtAddInput(app, NULL);
  /* process events */
  XtAppMainLoop(app);
    </pre> </li> <li>Change <i>NewXPA()</i> to <i>XPANew()</i> and call <i>XPAXtAddInput()</i> if the XtAppMainLoop routine already has been entered:  <pre>  xpa = NewXPA(saotng-&gt;xim-&gt;toplevel, prefix, xparoot,
               &quot;FITS data or image filename\n\t\t  options: file type&quot;,
               XPASendData, new, NULL,
               XPAReceiveData, new, &quot;SE&quot;);
    </pre> <p>is changed to:</p>  <pre>  sprintf(tbuf, &quot;%s.%s&quot;, prefix, xparoot);
  xpa = XPANew(&quot;SAOTNG&quot;, tbuf,
               &quot;FITS data or image filename\n\t\t  options: file type&quot;,
               XPASendData, new, NULL,
               XPAReceiveData, new, &quot;SE&quot;);
  XPAXtAddInput(XtWidgetToApplicationContext(saotng-&gt;xim-&gt;toplevel), xpa);
    </pre> </li> <li>Change <i>XPAInternalReceiveCommand()</i> to <i>XPACmdInternalReceive()</i> remove first argument in the calling sequence):  <pre>  XPAInternalReceiveCommand(im-&gt;saotng-&gt;xim-&gt;toplevel,
                            im-&gt;saotng, im-&gt;saotng-&gt;commands,
                            &quot;zoom reset&quot;, NULL, 0);
    </pre> <p>is changed to:</p>  <pre>  XPACmdInternalReceive(im-&gt;saotng, im-&gt;saotng-&gt;commands,
                        &quot;zoom reset&quot;, NULL, 0);
    </pre> </li> <li>Change DestroyXPA to XPAFree:  <pre>  DestroyXPA(im-&gt;dataxpa);
    </pre> <p>is changed to:</p>  <pre>  XPAFree(im-&gt;dataxpa);
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
