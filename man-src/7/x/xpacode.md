---
title: "xpacode(7)"
name: "xpacode"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpacode/"
description: "XPACode – Where to Find Example/Test Code"
---

<p><b>XPACode - Where to Find Example/Test Code</b></p> <h2>SYNOPSIS</h2>
<p>The XPA source code directory contains two test programs, stest.c, and ctest.c that can serve as examples for writing XPA servers and clients, respectively. They also can be used to test various features of XPA.</p><h2>DESCRIPTION</h2>
<p>To build the XPA test programs, execute:</p>

<pre>   make All
</pre>
<p>in the XPA source directory to generate the <i>stest</i> and <i>ctest</i> programs. (NB: this should work on all platforms, although we have had problems with unresolved externals on one Sun/Solaris machine, for reasons still unknown.)</p>
<p>The stest program can be executed with no arguments to start an XPA server that contains the access points: xpa, xpa1, c_xpa (containing sub-commands cmd1 and cmd2), and i_xpa. You then can use xpaset and xpaget to interact with these access points:</p>

<pre>  cat xpa.c | xpaset xpa      # send to xpa
  cat xpa.c | xpaset &quot;xpa*&quot;   # send to xpa and xpa1
  xpaget xpa                  # receive from xpa
  xpaget xpa*                 # receive from xpa and xpa1
</pre>
<p>etc. You also can use ctest to do the same thing, or to iterate:</p>

<pre>  ctest -s -l 100 xpa        # send to xpa 100 times
  ctest -s -l 100 &quot;xpa*&quot;     # send to xpa and xpa1 100 times
  ctest -g -l 100 xpa        # receive from xpa 100 times
  ctest -g -l 100 &quot;xpa*&quot;     # receive from xpa and xpa1 100 times
</pre>
<p>More options are available: see the stest.c and ctest.c code itself, which were used extensively to debug XPA.</p>
<p>The file test.tcl in the XPA source directory gives examples for using the XPATclInterface.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
