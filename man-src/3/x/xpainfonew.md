---
title: "xpainfonew(3)"
name: "xpainfonew"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpainfonew/"
description: "XPAInfoNew – define an XPA info public access point"
---

<p><b>XPAInfoNew - define an XPA info public access point</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  XPA XPAInfoNew(char *class, char *name,
                 int (*info_callback)(),
                 void *info_data, char *info_mode);</code></pre><h2>DESCRIPTION</h2>
<p>[NB: this is an experimental interface, new to XPA 2.0, whose value and best use is evolving.]</p>
<p>A program can register interest in receiving a short message about a particular topic from any other process that cares to send such a message. Neither has to be an XPA server. For example, if a user starts to work with a new image file called new.fits, she might wish to alert interested programs about this new file by sending a short message using xpainfo:</p>

<pre>  xpainfo IMAGEFILE /data/new.fits
</pre>
<p>In this example, each process that has used the <i>XPAInfoNew()</i> call to register interest in messages associated with the identifier IMAGEFILE will have its <i>info_callback()</i> executed with the following calling sequence:</p>

<pre>  int info_cb(void *info_data, void *call_data, char *paramlist)
  {
    XPA xpa = (XPA)call_data;
  }
</pre>
<p>The arguments passed to this routine are equivalent to those sent in the <i>send_callback()</i> routine. The main difference is that there is no buf sent to the info callback: this mechanism is meant for short announcement of messages of interest to many clients.</p>
<p>The mode string is of the form: &quot;key1=value1,key2=value2,...&quot; The following keywords are recognized:</p>

<pre>  key           value           default         explanation
  ------        --------        --------        -----------
  acl           true/false      true            enable access control
</pre>
<p>Because no buf is passed to this callback, the usual buf-related keywords are not applicable here.</p>
<p>The information sent in the parameter list is arbitrary. However, we envision sending information such as file names or XPA access points from which to collect more data. Note that the xpainfo program and the <i>XPAInfo()</i> routine that cause the info_callback to execute do not wait for the callback to complete before returning.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
