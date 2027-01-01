---
title: "criu-amdgpu-plugin(1)"
name: "criu-amdgpu-plugin"
section: "1"
letter: "c"
url: "/docs/linux/man/1-criu-amdgpu-plugin/"
description: "NAME criu-amdgpu-plugin – A plugin extension to CRIU to support checkpoint/restore in userspace for AMD GPUs."
---

<p> <br/> <br/> <b>NAME</b> <br/> criu-amdgpu-plugin - A plugin extension to CRIU to support checkpoint/restore in userspace for AMD GPUs.</p>
<p> <br/> <br/> <b>CURRENT SUPPORT</b></p>
<p>Single and Multi GPU systems (Gfx9) Checkpoint / Restore on different system Checkpoint / Restore inside a docker container Pytorch Tensorflow Using CRIU Image Streamer</p>
<p> <br/> <br/> <b>DESCRIPTION</b></p>
<p>Though <b>criu</b> is a great tool for checkpointing and restoring running applications, it has certain limitations such as it cannot handle applications that have device files open. In order to support <b>ROCm</b> based workloads with <b>criu</b> we need to augment criu’s core functionality with a plugin based extension mechanism. <b>criu-amdgpu-plugin</b> provides the necessary support to criu to allow Checkpoint / Restore with ROCm.</p>
<p> <br/> <br/> <b>DEPENDENCIES</b> <br/>
</p>
<p><b>amdkfd support</b></p>
<p>In order to snapshot the <b>VRAM</b> and other <b>GPU</b> device states, we require an updated version of amdkfd(amdgpu) driver.</p>
<p> <br/> <br/> <b>OPTIONS</b></p>
<p>Optional parameters can be passed in as environment variables before executing criu command.</p>
<p><b>KFD_FW_VER_CHECK</b></p>
<p>Enable or disable firmware version check. If enabled, firmware version on restored gpu needs to be greater than or equal firmware version on checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_FW_VER_CHECK=0</pre> <p><b>KFD_SDMA_FW_VER_CHECK</b></p>
<p>Enable or disable SDMA firmware version check. If enabled, SDMA firmware version on restored gpu needs to be greater than or equal firmware version on checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_SDMA_FW_VER_CHECK=0</pre> <p><b>KFD_CACHES_COUNT_CHECK</b></p>
<p>Enable or disable caches count check. If enabled, the caches count on restored GPU needs to be greater than or equal caches count on checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_CACHES_COUNT_CHECK=0</pre> <p><b>KFD_NUM_GWS_CHECK</b></p>
<p>Enable or disable num_gws check. If enabled, the num_gws on restored GPU needs to be greater than or equal num_gws on checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_NUM_GWS_CHECK=0</pre> <p><b>KFD_VRAM_SIZE_CHECK</b></p>
<p>Enable or disable VRAM size check. If enabled, the VRAM size on restored GPU needs to be greater than or equal VRAM size on checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_VRAM_SIZE_CHECK=0</pre> <p><b>KFD_NUMA_CHECK</b></p>
<p>Enable or disable NUMA CPU region check. If enabled, the plugin will restore GPUs that belong to one CPU NUMA region to the same CPU NUMA region. Default:Enabled</p> <pre>E.g:
KFD_NUMA_CHECK=1</pre> <p><b>KFD_CAPABILITY_CHECK</b></p>
<p>Enable or disable capability check. If enabled, the capability on restored GPU needs to be equal to the capability on the checkpointed GPU. Default:Enabled</p> <pre>E.g:
KFD_CAPABILITY_CHECK=1</pre> <p><b>KFD_MAX_BUFFER_SIZE</b></p>
<p>On some systems, VRAM sizes may exceed RAM sizes, and so buffers for dumping and restoring VRAM may be unable to fit. Set to a nonzero value (in bytes) to set a limit on the plugin’s memory usage. Default:0 (Disabled)</p> <pre>E.g:
KFD_MAX_BUFFER_SIZE=&quot;2G&quot;</pre> <p> <br/> <br/> <b>AUTHOR</b></p>
<p>The AMDKFD team.</p>
<p> <br/> <br/> <b>COPYRIGHT</b></p>
<p>Copyright (C) 2020-2021, Advanced Micro Devices, Inc. (AMD)</p>
