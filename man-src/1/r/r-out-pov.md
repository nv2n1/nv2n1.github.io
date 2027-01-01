---
title: "r.out.pov(1)"
name: "r-out-pov"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-pov/"
description: "r.out.pov – Converts a raster map layer into a height-field file for POV-Ray."
---

<p><i></i><b>r.out.pov</b> - Converts a raster map layer into a height-field file for POV-Ray.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.pov r.out.pov --help r.out.pov input=name output=name [hftype=integer] [bias=float] [scale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of output povray file (TGA height field file)</dd> 
<dt><b>hftype</b>=<i>integer</i></dt> 
<dd>Height-field type (0=actual heights 1=normalized)</dd> 
<dt><b>bias</b>=<i>float</i></dt> 
<dd>Elevation bias</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Vertical scaling factor</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.pov</i> converts a user-specified raster map layer (map==name) into a height-field file for POVray (tga==name). The hftype==value option (where value is either 0 or 1) specifies the height-field type. When the user enters 0 the output will be actual heights. If entered 1 the cell-values will be normalized. If hftype is 0 (actual heights) the bias==value can be used to add or subtract a value from heights. Use scale==value to scale your heights by value. The GRASS program r.out.pov can be used to create height- field files for Persistence of Vision (POV) raytracer. POV can use a height-field defined in Targa (.TGA) image file format where the RGB pixel values are 24 bits (3 bytes). A 16 bit unsigned integer height-field value is assigned as follows: RED = high byte, GREEN = low byte, BLUE = empty.</p> <h2>EXAMPLE</h2>
<p>An example Povray script file may look like this:</p>

<pre>#include &quot;shapes.inc&quot;
#include &quot;colors.inc&quot;
#include &quot;textures.inc&quot;
#declare Scale = 7;
light_source { &lt;40000, Scale*3000, 5000&gt; color MainLight }
camera {
   location &lt; 23000, Scale*2000, 0&gt;
   angle  90
   look_at &lt; 23000, Scale*1400, 5000&gt;
}
height_field  {
   tga &quot;dem.lr.tga&quot;
   smooth
   water_level 0.11  // 726 / 6553.6 = 0.111
    texture {
      pigment {
          image_map { // image is always projected from -z, with front facing  +z, top to +Y
             ppm &quot;map.lr.ppm&quot;
             once
          }
          rotate x*90 // align map to height_field
      }
    }
   finish {
          ambient 0.2         // Very dark shadows
          diffuse 0.8         // Whiten the whites
          phong 0.2           // shiny
          phong_size 100.0    // with tight highlights
          specular 0.5
          roughness 0.05
   }
   scale &lt; 14500, Scale*6553.6, 13000 &gt;
   translate &lt;18300, 0, 1100&gt;
}
</pre> <h2>AUTHOR</h2>
<p>Klaus D. Meyer, GEUM.tec GbR, eMail: <i>GEUM.tec@geum.de</i></p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.pov source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
