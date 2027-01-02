---
title: "kinect_upload_fw(8)"
name: "kinect_upload_fw"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kinect_upload_fw/"
description: "kinect_upload_fw – Kinect firmware uploader to have an Usb Audio Class device"
---

<p>kinect_upload_fw – Kinect firmware uploader to have an Usb Audio Class device</p> <h2>SYNOPSIS</h2>
<pre><code>kinect_upload_fw &lt;firmware file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>kinect_upload_fw</b> is a program that uploads the Usb Audio Class device firmware to a Microsoft Kinect sensor device.</p>
<p>Before the firmware is uploaded the device shows up as a generic usb device with a bulk endpoint, after the firmware upload a reenumeration takes place and a Usb Audio Class device becomes available.</p> <h2>SEE ALSO</h2>
<p><b>kinect_fetch_fw</b>(8)</p> <h2>AUTHOR</h2>
<p>kinect_upload_fw was written by Drew Fisher &lt;drew.m.fisher@gmail.com&gt;.</p>
<p>This manual page was written by Antonio Ospite &lt;ao2@ao2.it&gt;, for the Debian project (and may be used by others).</p>
