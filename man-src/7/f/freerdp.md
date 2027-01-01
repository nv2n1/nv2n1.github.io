---
title: "freerdp(7)"
name: "freerdp"
section: "7"
letter: "f"
url: "/docs/linux/man/7-freerdp/"
description: "H264 encoding and decoding can be provided by various backends. Not all of them might be available depending on operating system in use and compilation options used."
---

<p>H264 encoding and decoding can be provided by various backends. Not all of them might be available depending on operating system in use and compilation options used.</p>
 <h2>BACKEND NAME</h2>
<p>FFMPEG - FFMPEG based H264 encoding/decoding support</p>
 <h2>DESCRIPTION</h2>
<p>H264 encoding and decoding can be provided by various backends. One of these utilizes the FFMPEG framework. It provides a high level abstraction that is capable of using hardware backed encoding and decoding.</p>
<p>To enable this feature these three requirements must be met:</p>
<p>1. The RDP client or server must enable support for this feature. <br/> 2. The environment variables or configuration file must not have it disabled <br/> 3. The hardware must actually support the requested accelerator</p>
 <h2>CONFIG FILE</h2><p> Format and Location:</p>

<p>The configuration file is stored system wide or per user.</p><p>The <i>XDG_CONFIG_HOME</i> environment variable can be used to override the base directory for per user configurations.</p>
<p>The user configuration defaults to <i>~/.config</i> The location relative to <i>XDG_CONFIG_HOME</i> is <i>$XDG_CONFIG_HOME/freerdp/ffmpeg.json</i></p>
<p>For system wide configurations the default is <i>/etc/freerdp/ffmpeg.json</i></p>
<p>The configuration is stored in JSON format</p> <p>Supported options:</p> <p><i>allowUserConfig</i></p> 
<p>(system config only) Allow the user configuration file to be used.</p><p>Default <i>true</i> <br/> A JSON bool value</p> <p><i>allowEnvOverrides</i></p> 
<p>Allow environment variables to be evaluated.</p><p>Default <i>true</i> <br/> A JSON bool value</p> <p><i>seHwDecoderfR</i></p> 
<p>Enable hardware accelerated decoding.</p><p>Default <i>true</i> <br/> A JSON bool value</p> <p><i>useHwEncoder</i></p> 
<p>Enable hardware accelerated encoding.</p><p>Default <i>true</i> <br/> A JSON bool value</p> <p><i>hwDeviceType</i></p> 
<p>Set acceleration API to use.</p><p>Default <i>platform dependent default accelerator</i> <br/> A JSON string value</p> <p><i>hwDeviceName</i></p> 
<p>Set hardware device to utilize.</p><p>Default <i>Default device used by accelerator</i> <br/> A JSON string value</p>  <h2>ENVIRONMENT</h2>
<dl> 
<dt>FREERDP_VAAPI_DEVICE</dt> 
<dd>legacy option, superseded by FREERDP_HWCTX_DEVICE</dd> 
<dt>FREERDP_HWCTX_DEVICE</dt> 
<dd>For accelerators that support to select from different devices the device to us.</dd> 
<dt>FREERDP_HWCTX_TYPE</dt> 
<dd>The accelerator type, see enum AVHWDeviceType for possible supported accelerators. Use av_hwdevice_get_type_name to get the actual values that can be put here.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs at https://github.com/FreeRDP/FreeRDP/issues</p>
 <h2>SEE ALSO</h2>
<p>Additional information and the latest version is available at: <b>https://freerdp.com</b></p>
 <h2>AUTHOR</h2>
<p>Armin Novak &lt;anovak@thincast.com&gt;</p>
