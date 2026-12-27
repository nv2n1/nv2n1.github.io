---
title: "SDL_GPUTextureTransferInfo(3)"
name: "sdl_gputexturetransferinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturetransferinfo/"
description: "SDL_GPUTextureTransferInfo – A structure specifying parameters related to transferring data to or from a texture."
---

<p>SDL_GPUTextureTransferInfo – A structure specifying parameters related to transferring data to or from a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTextureTransferInfo
{
    SDL_GPUTransferBuffer *transfer_buffer;  /**&lt; The transfer buffer used in the transfer operation. */
    Uint32 offset;                           /**&lt; The starting byte of the image data in the transfer buffer. */
    Uint32 pixels_per_row;                   /**&lt; The number of pixels from one row to the next. */
    Uint32 rows_per_layer;                   /**&lt; The number of rows from one layer/depth-slice to the next. */
} SDL_GPUTextureTransferInfo;</code></pre><h2>DESCRIPTION</h2>
<p>If either of <b>pixels_per_row</b> or <b>rows_per_layer</b> is zero, then width and height of passed <b>SDL_GPUTextureRegion</b> to <b>SDL_UploadToGPUTexture</b> or <b>SDL_DownloadFromGPUTexture</b> are used as default values respectively and data is considered to be tightly packed.</p>
<p><b>WARNING</b>: On some older/integrated hardware, Direct3D 12 requires texture data row pitch to be 256 byte aligned, and offsets to be aligned to 512 bytes. If they are not, SDL will make a temporary copy of the data that is properly aligned, but this adds overhead to the transfer process. Apps can avoid this by aligning their data appropriately, or using a different GPU backend than Direct3D 12.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUTexture</b>(3), <b>SDL_DownloadFromGPUTexture</b>(3)</p>
