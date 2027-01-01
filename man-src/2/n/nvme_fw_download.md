---
title: "nvme_fw_download(2)"
name: "nvme_fw_download"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_download/"
description: "nvme_fw_download – Download part or all of a firmware image to the controller"
---

<p>nvme_fw_download – Download part or all of a firmware image to the controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_fw_download (struct nvme_fw_download_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_fw_download_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Firmware Image Download command downloads all or a portion of an image for a future update to the controller. The Firmware Image Download command downloads a new image (in whole or in part) to the controller.</p>
<p>The image may be constructed of multiple pieces that are individually downloaded with separate Firmware Image Download commands. Each Firmware Image Download command includes a Dword Offset and Number of Dwords that specify a dword range.</p>
<p>The new firmware image is not activated as part of the Firmware Image Download command. Use the <b>nvme_fw_commit</b> to activate a newly downloaded image.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
