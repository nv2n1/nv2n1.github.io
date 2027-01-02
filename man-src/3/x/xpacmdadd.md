---
title: "xpacmdadd(3)"
name: "xpacmdadd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpacmdadd/"
description: "XPACmdAdd – add a command to an XPA command public access point"
---

<p><b>XPACmdAdd - add a command to an XPA command public access point</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  XPACmd XPACmdAdd(XPA xpa, char *name, char *help,
                   int (*send_callback)(),
                   void *send_data, char *send_mode,
                   int (*rec_callback)(),
                   void *rec_data,  char *rec_mode);</code></pre><h2>DESCRIPTION</h2>
<p>Add a command to an XPA command access point. The XPA argument specifies the XPA struct returned by a call to <i>XPANewCmd()</i>. The name argument is the name of the command. The other arguments function identically to the arguments in the <i>XPANew()</i> command, i.e., the send_callback and rec_callback routines have identical calling sequences to their <i>XPANew()</i> counterparts, with the exceptions noted below.</p>
<p>When help is requested for a command access point using:</p>

<pre>  xpaget -h class:name
</pre>
<p>all of the command help strings are listed. To get help for a given command, use:</p>

<pre>  xpaget -h class:name cmd
</pre>
<p>Also, the acl keyword in the send_mode and receive_mode strings is global to the access point, not local to the command. Thus, the value for the acl mode should be the same in all send_mode (or receive_mode) strings for each command in a command access point. (The acl for send_mode need not be the same as the acl for receive_mode, though).</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
