---
title: "SDL_GetGPUDeviceProperties(3)"
name: "sdl_getgpudeviceproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpudeviceproperties/"
description: "SDL_GetGPUDeviceProperties – Get the properties associated with a GPU device."
---

<p>SDL_GetGPUDeviceProperties – Get the properties associated with a GPU device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_PropertiesID SDL_GetGPUDeviceProperties(SDL_GPUDevice *device);</code></pre><h2>DESCRIPTION</h2>
<p>All properties are optional and may differ between GPU backends and SDL versions.</p>
<p>The following properties are provided by SDL:</p>
<p><b>SDL_PROP_GPU_DEVICE_NAME_STRING</b>: Contains the name of the underlying device as reported by the system driver. This string has no standardized format, is highly inconsistent between hardware devices and drivers, and is able to change at any time. Do not attempt to parse this string as it is bound to fail at some point in the future when system drivers are updated, new hardware devices are introduced, or when SDL adds new GPU backends or modifies existing ones.</p>
<p>Strings that have been found in the wild include:</p>
<p>• GTX 970</p>
<p>• GeForce GTX 970</p>
<p>• NVIDIA GeForce GTX 970</p>
<p>• Microsoft Direct3D12 (NVIDIA GeForce GTX 970)</p>
<p>• NVIDIA Graphics Device</p>
<p>• GeForce GPU</p>
<p>• P106-100</p>
<p>• AMD 15D8:C9</p>
<p>• AMD Custom GPU 0405</p>
<p>• AMD Radeon (TM) Graphics</p>
<p>• ASUS Radeon RX 470 Series</p>
<p>• Intel(R) Arc(tm) A380 Graphics (DG2)</p>
<p>• Virtio-GPU Venus (NVIDIA TITAN V)</p>
<p>• SwiftShader Device (LLVM 16.0.0)</p>
<p>• llvmpipe (LLVM 15.0.4, 256 bits)</p>
<p>• Microsoft Basic Render Driver</p>
<p>• unknown device</p>
<p>The above list shows that the same device can have different formats, the vendor name may or may not appear in the string, the included vendor name may not be the vendor of the chipset on the device, some manufacturers include pseudo-legal marks while others don't, some devices may not use a marketing name in the string, the device string may be wrapped by the name of a translation interface, the device may be emulated in software, or the string may contain generic text that does not identify the device at all.</p>
<p><b>SDL_PROP_GPU_DEVICE_DRIVER_NAME_STRING</b>: Contains the self-reported name of the underlying system driver.</p>
<p>Strings that have been found in the wild include:</p>
<p>• Intel Corporation</p>
<p>• Intel open-source Mesa driver</p>
<p>• Qualcomm Technologies Inc. Adreno Vulkan Driver</p>
<p>• MoltenVK</p>
<p>• Mali-G715</p>
<p>• venus</p>
<p><b>SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING</b>: Contains the self-reported version of the underlying system driver. This is a relatively short version string in an unspecified format. If <b>SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING</b> is available then that property should be preferred over this one as it may contain additional information that is useful for identifying the exact driver version used.</p>
<p>Strings that have been found in the wild include:</p>
<p>• 53.0.0</p>
<p>• 0.405.2463</p>
<p>• 32.0.15.6614</p>
<p><b>SDL_PROP_GPU_DEVICE_DRIVER_INFO_STRING</b>: Contains the detailed version information of the underlying system driver as reported by the driver. This is an arbitrary string with no standardized format and it may contain newlines. This property should be preferred over <b>SDL_PROP_GPU_DEVICE_DRIVER_VERSION_STRING</b> if it is available as it usually contains the same information but in a format that is easier to read.</p>
<p>Strings that have been found in the wild include:</p>
<p>• 101.6559</p>
<p>• 1.2.11</p>
<p>• Mesa 21.2.2 (LLVM 12.0.1)</p>
<p>• Mesa 22.2.0-devel (git-f226222 2022-04-14 impish-oibaf-ppa)</p>
<p>• v1.r53p0-00eac0.824c4f31403fb1fbf8ee1042422c2129</p>
<p>This string has also been observed to be a multiline string (which has a trailing newline):</p>

<dl> 
 
<dd> <pre>Driver Build: 85da404, I46ff5fc46f, 1606794520
Date: 11/30/20
Compiler Version: EV031.31.04.01
Driver Branch: promo490_3_Google
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
