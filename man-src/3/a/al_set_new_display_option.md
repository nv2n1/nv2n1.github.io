---
title: "al_set_new_display_option(3)"
name: "al_set_new_display_option"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_display_option/"
description: "al_set_new_display_option – Allegro 5 API"
---

<p>al_set_new_display_option – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_display_option(int option, int value, int importance)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set an extra display option, to be used when creating new displays on the calling thread. Display options differ from display flags, and specify some details of the context to be created within the window itself. These mainly have no effect on Allegro itself, but you may want to specify them, for example if you want to use multisampling.</p>
<p>The `importance' parameter can be either:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_REQUIRE - The display will not be created if the setting can not be met.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SUGGEST - If the setting is not available, the display will be created anyway with a setting as close as possible to the requested one. You can query the actual value used in that case by calling al_get_display_option(3alleg5) after the display has been created.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DONTCARE - If you added a display option with one of the above two settings before, it will be removed again. Else this does nothing.</dd>
</dl>
<p>The supported options are:</p>
<dl> 
<dt>ALLEGRO_COLOR_SIZE</dt> 
<dd>This can be used to ask for a specific bit depth. For example to force a 16-bit framebuffer set this to 16.</dd> 
<dt>ALLEGRO_RED_SIZE, ALLEGRO_GREEN_SIZE, ALLEGRO_BLUE_SIZE, ALLEGRO_ALPHA_SIZE</dt> 
<dd>Individual color component size in bits.</dd> 
<dt>ALLEGRO_RED_SHIFT, ALLEGRO_GREEN_SHIFT, ALLEGRO_BLUE_SHIFT, ALLEGRO_ALPHA_SHIFT</dt> 
<dd>Together with the previous settings these can be used to specify the exact pixel layout the display should use. Normally there is no reason to use these.</dd> 
<dt>ALLEGRO_ACC_RED_SIZE, ALLEGRO_ACC_GREEN_SIZE, ALLEGRO_ACC_BLUE_SIZE, ALLEGRO_ACC_ALPHA_SIZE</dt> 
<dd>This can be used to define the required accumulation buffer size.</dd> 
<dt>ALLEGRO_STEREO</dt> 
<dd>Whether the display is a stereo display.</dd> 
<dt>ALLEGRO_AUX_BUFFERS</dt> 
<dd>Number of auxiliary buffers the display should have.</dd> 
<dt>ALLEGRO_DEPTH_SIZE</dt> 
<dd>How many depth buffer (z-buffer) bits to use.</dd> 
<dt>ALLEGRO_STENCIL_SIZE</dt> 
<dd>How many bits to use for the stencil buffer.</dd> 
<dt>ALLEGRO_SAMPLE_BUFFERS</dt> 
<dd>Whether to use multisampling (1) or not (0).</dd> 
<dt>ALLEGRO_SAMPLES</dt> 
<dd>If the above is 1, the number of samples to use per pixel. Else 0.</dd> 
<dt>ALLEGRO_RENDER_METHOD:</dt> 
<dd>0 if hardware acceleration is not used with this display.</dd> 
<dt>ALLEGRO_FLOAT_COLOR</dt> 
<dd>Whether to use floating point color components.</dd> 
<dt>ALLEGRO_FLOAT_DEPTH</dt> 
<dd>Whether to use a floating point depth buffer.</dd> 
<dt>ALLEGRO_SINGLE_BUFFER</dt> 
<dd>Whether the display uses a single buffer (1) or another update method (0).</dd> 
<dt>ALLEGRO_SWAP_METHOD</dt> 
<dd>If the above is 0, this is set to 1 to indicate the display is using a copying method to make the next buffer in the flip chain available, or to 2 to indicate a flipping or other method.</dd> 
<dt>ALLEGRO_COMPATIBLE_DISPLAY</dt> 
<dd>Indicates if Allegro’s graphics functions can use this display. If you request a display not useable by Allegro, you can still use for example OpenGL to draw graphics.</dd> 
<dt>ALLEGRO_UPDATE_DISPLAY_REGION</dt> 
<dd>Set to 1 if the display is capable of updating just a region, and 0 if calling al_update_display_region(3alleg5) is equivalent to al_flip_display(3alleg5).</dd> 
<dt>ALLEGRO_VSYNC</dt> 
<dd>Set to 1 to tell the driver to wait for vsync in al_flip_display(3alleg5), or to 2 to force vsync off. The default of 0 means that Allegro does not try to modify the vsync behavior so it may be on or off. Note that even in the case of 1 or 2 it is possible to override the vsync behavior in the graphics driver so you should not rely on it.</dd> 
<dt>ALLEGRO_MAX_BITMAP_SIZE</dt> 
<dd>When queried this returns the maximum size (width as well as height) a bitmap can have for this display. Calls to al_create_bitmap(3alleg5) or al_load_bitmap(3alleg5) for bitmaps larger than this size will fail. It does not apply to memory bitmaps which always can have arbitrary size (but are slow for drawing).</dd> 
<dt>ALLEGRO_SUPPORT_NPOT_BITMAP</dt> 
<dd>Set to 1 if textures used for bitmaps on this display can have a size which is not a power of two. This is mostly useful if you use Allegro to load textures as otherwise only power-of-two textures will be used internally as bitmap storage.</dd> 
<dt>ALLEGRO_CAN_DRAW_INTO_BITMAP</dt> 
<dd>Set to 1 if you can use al_set_target_bitmap(3alleg5) on bitmaps of this display to draw into them. If this is not the case software emulation will be used when drawing into display bitmaps (which can be very slow).</dd> 
<dt>ALLEGRO_SUPPORT_SEPARATE_ALPHA</dt> 
<dd>This is set to 1 if the al_set_separate_blender(3alleg5) function is supported. Otherwise the alpha parameters will be ignored.</dd> 
<dt>ALLEGRO_AUTO_CONVERT_BITMAPS</dt> 
<dd>This is on by default. It causes any existing memory bitmaps with the ALLEGRO_CONVERT_BITMAP flag to be converted to a display bitmap of the newly created display with the option set.</dd>
</dl> <p>Since: 5.1.0</p> <dl> 
<dt>ALLEGRO_SUPPORTED_ORIENTATIONS</dt> 
<dd>This is a bit-combination of the orientations supported by the application. The orientations are the same as for al_get_display_orientation(3alleg5) with the additional possibilities:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_PORTRAIT</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_LANDSCAPE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_ALL</dd>
</dl>
<p>PORTRAIT means only the two portrait orientations are supported, LANDSCAPE means only the two landscape orientations and ALL allows all four orientations. When the orientation changes between a portrait and a landscape orientation the display needs to be resized. This is done by sending an ALLEGRO_EVENT_DISPLAY_RESIZE(3alleg5) message which should be handled by calling al_acknowledge_resize(3alleg5).</p>
<p>Since: 5.1.0</p> <dl> 
<dt>ALLEGRO_OPENGL_MAJOR_VERSION</dt> 
<dd>Request a specific OpenGL major version.</dd>
</dl> <p>Since: 5.1.13</p> <dl> 
<dt>ALLEGRO_OPENGL_MINOR_VERSION</dt> 
<dd>Request a specific OpenGL minor version.</dd>
</dl> <p>Since: 5.1.13</p> <dl> 
<dt>ALLEGRO_DEFAULT_SHADER_PLATFORM</dt> 
<dd>Specify the shader platform to use for the default shader. See ALLEGRO_SHADER_PLATFORM(3alleg5). The default is ALLEGRO_SHADER_AUTO.</dd>
</dl> <p>Since: 5.2.8</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_flags(3alleg5), al_get_display_option(3alleg5)</p>
