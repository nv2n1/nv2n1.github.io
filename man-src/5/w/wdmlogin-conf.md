---
title: "wdmlogin.conf(5)"
name: "wdmlogin-conf"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wdmlogin-conf/"
description: "wdmlogin.conf – configuration options for wdmLogin"
---

<p>wdmlogin.conf – configuration options for wdmLogin</p>
 <h2>DESCRIPTION</h2>
<p><i>/etc/X11/wdm/wdmlogin.conf</i> specifies geometry and font attributes for wdmLogin, the login widget that is a component of the wdm package. An alternate location for this file can be specified via the wdmLoginConfig resource in /etc/X11/wdm/wdm.config.</p>
<p><i>wdmlogin.conf</i> uses the somewhat ill-documented libproplist file format. The file must begin and end with an open- and close-brace, respectively. Between the braces, three options are available:</p>

<dl> 
<dt>geometry = (w, h, x, y);</dt> 
<dd>If set, this option allows the wdmLogin window to be resized and repositioned within the screen. The x and y coordinates specify the location of the top left corner of the window and are optional.  </dd> 
<dt>aa = &lt;yes|no&gt;;</dt> 
<dd>If set to yes, then support for antialiased fonts is enabled. Note that this is not currently supported by libWINGs in Debian, and thus has no effect.  </dd> 
<dt>multibyte = &lt;yes|no&gt;;</dt> 
<dd>If set to yes, then support for multibyte character sets is enabled. Note that this is not currently supported by libWINGs in Debian, and thus has no effect.  </dd>
</dl> <h2>EXAMPLE</h2><p> { <br/> geometry = (530, 240); <br/> aa = no; <br/> multibyte = no; <br/> }</p>
 <h2>SEE ALSO</h2>
<p><b>wdm(1x)</b> <b>wdmLogin(1x)</b></p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Noah Meyerhans for Debian GNU/Linux. The wdm package was written by a long list of names that can be found in /usr/share/doc/wdm/AUTHORS</p>
