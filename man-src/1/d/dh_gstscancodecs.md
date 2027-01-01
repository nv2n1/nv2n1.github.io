---
title: "dh_gstscancodecs(1)"
name: "dh_gstscancodecs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_gstscancodecs/"
description: "?[4mDH_GSTSCANCODECS?[24m(1) User Contributed Perl Documentation ?[4mDH_GSTSCANCODECS?[24m(1)"
---

<p>?[4mDH_GSTSCANCODECS?[24m(1) User Contributed Perl Documentation ?[4mDH_GSTSCANCODECS?[24m(1)</p><p>?[1mNAME?[0m <br/> dh_gstscancodecs - enumerate and classify gstreamer codecs</p>
<p>?[1mSYNOPSIS?[0m <br/> dh_gstscancodecs [debhelper options]</p>
<p>?[1mDESCRIPTION?[0m <br/> This program is meant to assist in building a package that provides codecs, <br/> demultiplexers and other media-handling components for gstreamer-based ap‐ <br/> plications.</p>
<p> <br/> dh_gstscancodecs generates substitution variable for debian/control, by <br/> scanning libraries /usr/lib/gstreamer-1.0/*.so and /usr/lib/$DEB_HOST_MUL‐ <br/> TIARCH/gstreamer-1.0/*.so.</p>
<p> <br/> The generated substitution variables are</p>
<p> <br/> gstreamer:Version <br/> Should be added to XB-GStreamer-Version</p>
<p> <br/> gstreamer:Elements <br/> Should be added to XB-GStreamer-Elements</p>
<p> <br/> gstreamer:Provides <br/> Should be added to Provides</p>
<p> <br/> gstreamer:URISources <br/> Should be added to XB-GStreamer-URI-Sources</p>
<p> <br/> gstreamer:URISinks <br/> Should be added to XB-GStreamer-URI-Sinks</p>
<p> <br/> gstreamer:Encoders <br/> Should be added to XB-GStreamer-Encoders</p>
<p> <br/> gstreamer:Decoders <br/> Should be added to XB-GStreamer-Decoders</p>
<p> <br/> This control fields will be used by the /usr/bin/gstreamer-codec-install <br/> helper to install required missing GStreamer elements.</p>
<p>?[1mOPTIONS?[0m <br/> The standard debhelper options are supported.</p>
<p>?[1mSEE ALSO?[0m <br/> ?[1mdebhelper?[22m(1)</p>
<p> <br/> This program is an extension to debhelper.</p>
<p>?[1mAUTHOR?[0m <br/> Ian Jackson &lt;iwj@ubuntu.com&gt; Sebastian Dröge &lt;sebastian.droege@collab‐ <br/> ora.co.uk&gt;</p>
<p>?[1mPOD ERRORS?[0m <br/> Hey! ?[1mThe above document had some coding errors, which are explained below:?[0m</p>
<p> <br/> Around line 131: <br/> Non-ASCII character seen before =encoding in 'Dröge'. Assuming UTF-8</p>
<p>perl v5.42.3 2026-09-08 ?[4mDH_GSTSCANCODECS?[24m(1)</p>
