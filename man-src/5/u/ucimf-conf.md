---
title: "ucimf.conf(5)"
name: "ucimf-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-ucimf-conf/"
description: "ucimf.conf – ucimf configuration files"
---

<p>ucimf.conf – ucimf configuration files</p> <h2>DESCRIPTION</h2>
<p><b>ucimf.conf</b> can be used either as /etc/ucimf.conf as a system wide configuration or $HOME/.ucimf.conf as a per-user configuration.</p>
<p>ucimf uses <b>UCIMF_FONTPATH</b> to set unicode font to use. For example: <br/> <i>UCIMF_FONTPATH = /usr/share/ucimf/unifont.pcf</i> <br/> and font size can be set by <b>FONT_WIDTH</b> and <b>FONT_HEIGHT</b>: <br/> <i>FONT_WIDTH = 24</i> <br/> <i>FONT_HEIGHT = 24</i></p>
<p>Input method framework modules of UCIMF search path is set by <b>IMF_MODULE_DIR</b>: <br/> IMF_MODULE_DIR=/usr/lib/ucimf/</p> <h2>SEE ALSO</h2>
<p><b>ucimf</b>(1), <b>ucimf_keyboard</b>(1), <b>ucimf.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>libucimf was written by Chun-Yu Lee (Mat) &lt;MatLinuxer2@gmail.com&gt; and Jim Huang &lt;jserv.tw@gmail.com&gt;.</p>
<p>This manual page was written by Aron Xu &lt;happyaron.xu@gmail.com&gt;, for the Debian project (and may be used by others).</p>
