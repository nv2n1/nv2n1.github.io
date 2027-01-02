---
title: "hello_xr(1)"
name: "hello_xr"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hello_xr/"
description: "hello_xr – A sample OpenXR application."
---

<p><code>hello_xr</code> – A sample OpenXR application.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hello_xr</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>hello_xr</code></td> <td><code>-g</code> | <code>--graphics</code> <var>graphics_api</var> [<code>-ff</code> | <code>--formfactor</code> <var>form_factor</var>] [<code>-vc</code> | <code>--viewconfig</code> <var>view_config</var>] [<code>-bm</code> | <code>--blendmode</code> <var>blend_mode</var>] [<code>-s</code> | <code>--space</code> <var>space</var>] [<code>-v</code> | <code>--verbose</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>hello_xr</code> is a sample application written using the OpenXR API.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Show brief usage instructions.</dd> 
<dt>g | <code>--graphics</code> <var>graphics_api</var></dt> 
<dd><i>Required:</i> specify the graphics API to use. (Note that not that not all graphics APIs are necessarily available on all systems.) The parameter <var>graphics_api</var> must be one of the following (case-insensitive): <dl> 
<dt>‘<code>D3D11</code>’</dt> 
<dd>Direct3D 11 (Windows-only)</dd> 
<dt>‘<code>D3D12</code>’</dt> 
<dd>Direct3D 12 (Windows-only)</dd> 
<dt>‘<code>OpenGLES</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>OpenGL</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Vulkan</code>’</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-ff</code> | <code>--formfactor</code> <var>form_factor</var></dt> 
<dd>Specify the form factor to use. (Note that you need a suitable XR system and a runtime supporting a given form factor for it to work.) The parameter <var>form_factor</var> must be one of the following (case-insensitive): <dl> 
<dt>‘<code>Hmd</code>’</dt> 
<dd>Head-mounted display (default)</dd> 
<dt>‘<code>Handheld</code>’</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-vc</code> | <code>--viewconfig</code> <var>view_config</var></dt> 
<dd>Specify the view configuration to use. (Note that you need a suitable XR system and a runtime supporting a given view configuration for it to work.) The parameter <var>view_config</var> must be one of the following (case-insensitive): <dl> 
<dt>‘<code>Mono</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Stereo</code>’</dt> 
<dd>(default)</dd> </dl> </dd> 
<dt><code>-bm</code> | <code>--blendmode</code> <var>blend_mode</var></dt> 
<dd>Specify the environment blend mode to use. (Note that you need a suitable XR system and a runtime supporting a given environment blend mode for it to work.) The parameter <var>blend_mode</var> must be one of the following (case-insensitive): <dl> 
<dt>‘<code>Opaque</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Additive</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>AlphaBlend</code>’</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-s</code> | <code>--space</code> <var>space</var></dt> 
<dd>Specify the space to use. The parameter <var>space</var> must be one of the following (case-insensitive): <dl> 
<dt>‘<code>View</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Local</code>’</dt> <dd style="width: auto;"> </dd> 
<dt>‘<code>Stage</code>’</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-v</code> | <code>--verbose</code></dt> 
<dd>Enable verbose logging output from the <code>hello_xr</code> application itself.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>hello_xr</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>openxr_runtime_list(1), https://registry.khronos.org/OpenXR/ , https://github.com/KhronosGroup/OpenXR-SDK-Source/tree/main/src/tests/hello_xr</p>
