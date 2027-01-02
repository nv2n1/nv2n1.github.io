---
title: "xpaset(1)"
name: "xpaset"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpaset/"
description: "xpaset – send data to one or more XPA servers"
---

<p><b>xpaset - send data to one or more XPA servers</b></p> <h2>SYNOPSIS</h2>
<pre><code>&lt;data&gt; | xpaset [-h] [-i nsinet] [-m method] [-n] [-p] [-s] [-t sval,lval] [-u users] [-v] &lt;template|host:port&gt; [paramlist]</code></pre><h2>OPTIONS</h2>
<pre>  -h            print help message
  -i            access XPA point on different machine (override XPA_NSINET)
  -m            override XPA_METHOD environment variable
  -n            don't wait for the status message after server completes
  -p            don't read (or send) buf data from stdin
  -s            enter server mode
  -t [s,l]      set short and long timeouts (override XPA_[SHORT,LONG]_TIMEOUT)
  -u [users]    XPA points can be from specified users (override XPA_NSUSERS)
  -v            verify message to stdout
  --version     display version and exit
</pre> <h2>DESCRIPTION</h2>
<p>Data read from stdin will be sent to access points matching the template or host:port. A set of qualifying parameters can be appended.</p>
<p>Normally, xpaset reads data input from stdin until EOF and sends those data to the XPA target, along with parameters entered on the command line. For example to send a FITS file to the ds9 image display:</p>

<pre>  cat foo.fits | xpaset ds9 fits
</pre>
<p>Sometimes, however, it is desirable to send only parameters to an XPA access point, without sending data. For such cases, use the -p switch to indicate that there is no data being send to stdin. For example, to change the colormap used by the ds9 image display program, use:</p>

<pre>  csh&gt; xpaset -p ds9 cmap Heat
</pre>
<p>Of course, this also can be accomplished by sending EOF to stdin in any of the usual ways:</p>

<pre>  csh&gt; echo &quot;&quot; | xpaset ds9 cmap Heat
  csh&gt; xpaget ds9 cmap Heat &lt; /dev/null
  csh&gt; xpaset ds9 cmap Heat
  ^D                    # Ctl-D signals EOF
</pre>
<p>The -s switch puts xpaset into server mode, in which commands and data can be sent to access points without having to run xpaset multiple times. (Its not clear if this buys you much!) The syntax for sending commands in server mode is:</p>

<pre>  csh&gt; xpaset -s
  xpaset ds9 colormap I8
  ^D
  xpaset ds9 regions
  circle 200 300 40
  circle 300 400 50
  ^D
etc.
</pre>
<p>After the required &quot;xpaset&quot; command is specified, optional ASCII data can be appended (as in the region example). A single data/command set is delimited by ^D. Note that typing ^D when a command is expected terminates the program.</p>
<p>NB: server mode only works from the terminal and only ASCII data can be sent in this way.</p>
<p><b>Examples:</b></p>

<pre>  csh&gt; xpaset ds9 file &lt; foo.fits
  csh&gt; echo &quot;stop&quot; | xpaset myhost:12345
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
