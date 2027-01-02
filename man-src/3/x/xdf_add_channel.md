---
title: "xdf_add_channel(3)"
name: "xdf_add_channel"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_add_channel/"
description: "xdf_add_channel – Appends a channel to a XDF file"
---

<p>xdf_add_channel – Appends a channel to a XDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
struct xdfch* xdf_add_channel(struct xdf* xdf, const char* label);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_add_channel</b>() appends a channel to the file referenced by the handle <i>xdf</i>. The new channel is initialized with the <i>label</i> argument (if not <b>NULL</b>) and with the default channel values set in the XDF file, i.e. those set using channel configuration fields in <b>xdf_set_conf</b>(3) (See the related manpage).</p>
<p>If the call to <b>xdf_add_channel</b>(3) is successful, the default offset value (the field referenced by <b>XDF_CF_ARROFFSET</b>) is incremented by the size of the current default stored type (field referenced by <b>XDF_CF_STOTYPE</b>). As a consequence, if the channel default values have not changed in-between, the next call to <b>xdf_add_channel</b>() will create a channel whose location is the array will be next to the previous one.</p>
<p>This type of initialization allows the user to add channels without having to specifically pack them: this is achieved by default.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_add_channel</b>() returns the handle to newly created channel descriptor in case of success. Otherwise NULL is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate resources.</dd> 
<dt><b>EPERM</b></dt> 
<dd>the file referenced by <i>xdf</i> has been opened with the mode <b>XDF_READ</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_copy_chconf</b>(3), <b>xdf_set_conf</b>(3), <b>xdf_set_chconf</b>(3)</p>
