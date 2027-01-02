---
title: "r3d_objects(1)"
name: "r3d_objects"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3d_objects/"
description: "rd3_objects – object types used by the Raster3D package"
---

<p>rd3_objects – object types used by the Raster3D package</p>
 <h2>DESCRIPTION</h2>
<p>These are the object descriptor types, and the required parameters, recognized by the <b>render</b> program and other components of the Raster3D package.</p>
 <h2>Object type 1 - triangle</h2>
<p>x1, y1, z1, x2, y2, z2, x3, y3, z3, red, green, blue;</p>
 <h2>Object type 2 - sphere</h2>
<p>x, y, z, radius, red, green, blue;</p>
 <h2>Object type 3 - cylinder with round ends</h2>
<p>x1, y1, z1, R1, x2, y2, z2, R2, red, green, blue. <br/> (R1 is the cylinder radius, R2 is currently ignored).</p>
  <h2>Object type 5 - cylinder with flat ends</h2>
<p>x1, y1, z1, R1, x2, y2, z2, R2, red, green, blue. <br/> (R1 is the cylinder radius, R2 is currently ignored).</p>
 <h2>Object type 6 - plane</h2>
<p>x1, y1, z1, x2, y2, z2, x3, y3, z3, red, green, blue; <br/> The plane is defined by any three points. It's color fades from full intensity in the foreground to half-intensity at the back.</p>
 <h2>Object type 7 - Vertex normals</h2>
<p>Explicit vertex normals for preceding triangle object. This object must directly follow the triangle object, and uses the same format.</p>
 <h2>Object type 8 - Material properties.</h2>
<p>These values override the specification of lighting and specular highlighting in the header records, allowing some objects to have different surface properties from the rest. The specified values will apply to all subsequent objects until an object of type 9 is encountered. The parameters are read as free format floating point numbers from the next line of the input stream: <br/> 8 <br/> MPHONG MSPEC SR SG SB CLRITY OPT1 OPT2 OPT3 OPT4</p>

<dl> 
<dt><b>MPHONG</b></dt> 
<dd>value &gt;=0 overrides the global Phong power for specular highlighting</dd> 
<dt><b>MSPEC</b></dt> 
<dd>value &gt;=0 overrides the global specular scattering contribution</dd> 
<dt><b>SR,SG,SB</b></dt> 
<dd>RGB triple specifying color of reflected light (by default all specular highlights are white) A negative value for any component will default to the base colour component of the object being rendered.</dd> 
<dt><b>CLRITY</b></dt> 
<dd>The degree of transparency for this material, with 0.0 indicating an opaque surface and 1.0 a purely transparent one.</dd> 
<dt><b>OPT1</b></dt> 
<dd>Affects processing of transparent objects which belong to the same material, but occlude each other (for instance the front and back surfaces of a transparent molecular surface). <br/> OPT1 = 0 will render all outward-facing transparent surfaces <br/> OPT1 = 1 will render only the topmost outward-facing surface <br/> OPT1 = 2 will render both the outward- and inward- facing surfaces of transparent spheres and cylinders</dd> 
<dt><b>OPT2</b></dt> 
<dd>Selects from several variant treatments of transparency as a function of alpha and the Z component ZN of the surface normal. <br/> OPT2 = 0 T(ZN) = 0.25(1+cos(pi*alpha*ZN)^2 <br/> OPT2 = 1 T(ZN) = (1-abs(alpha*ZN))^2 <br/> OPT2 = 2 T(ZN) = 1 - alpha ^ (cos(pi/4) / abs(ZN)) <br/> OPT2 = 3 T(ZN) = 1 - alpha Option 0 is an empirical function that I think looks good.</dd> 
<dt><b>OPT3</b></dt> 
<dd>Not used</dd> 
<dt><b>OPT4</b></dt> 
<dd>Non-zero to indicate that additional modifier records follow immediately. Each modifier must constitute a single line, and OPT4 tells how many of these lines there will be. Here is a complete list of modifiers currently available, and their parameters <br/> SOLID		RED GREEN BLUE <br/> BACKFACE	RED GREEN BLUE MPHONG MSPEC <br/> FRONTCLIP	ZFRONT <br/> BACKCLIP	ZBACK <br/> BOUNDING_COLOR	RED GREEN BLUE <br/> BOUNDING_PLANE	BPTYPE X Y Z Xnorm Ynorm Znorm <br/> ORTEP_LIKE	used to create fancy ellipsoids (see rastep documentation)  </dd>
</dl> <h2>Object type 9 - End_material</h2>
<p>Terminates application of all previously defined special material properties (object type 8) or isolation from TMAT transformation (object type 15).</p>
 <h2>Object types 10,11,12 - Label descriptors</h2>
<p>These object types are used as label descriptors. The current version of render ignores them unless the -labels option is selected on the command line.</p>

<dl> 
<dt><b>Object type 10 - font_name size alignment</b></dt> 
<dd>Legal values subject to details of font processing implementation. <br/> <b>font_name</b> is any font name recognized by libgd <br/> <b>size</b> is the font size in points, but is modified by render's -fontscale option <br/> <b>alignment</b> is &quot;Left&quot;, &quot;Right&quot;, &quot;Center&quot;, or &quot;Offset&quot;.  </dd> 
<dt><b>Object type 11 - Label text</b></dt> 
<dd>X Y Z R G B (On one line) label position and color <br/> Label text (On 2nd line)  </dd>
</dl> <h2>Object type 13 - Glow light source.</h2>
<p>This is a colored, non-shadowing, light source with finite [x y z] coordinates and a limited range of illumination. Control parameters are read in free format from a single line of input following the line specifying the object type. <br/> 13 <br/> GLOWSRC(3) GLOWRAD GLOW GOPT GPHONG GLOWCOL(3)</p>
<dl> 
<dt><b>GLOWSRC(3)</b></dt> 
<dd>[x y z] coordinates of light source</dd> 
<dt><b>GLOWRAD</b></dt> 
<dd>limiting radius of light source (see GOPT)</dd> 
<dt><b>GLOW</b></dt> 
<dd>fractional contribution (0.0 - 1.0) of glow light to total lighting model</dd> 
<dt><b>GOPT</b></dt> 
<dd>(integer 0/1/2/3/...) - controls functional form in which limiting radius is applied [under development]</dd> 
<dt><b>GPHONG</b></dt> 
<dd>Phong parameter controlling specular highlights from glow light</dd> 
<dt><b>GLOWCOL(3)</b></dt> 
<dd>RGB triple specifying color of glow light source   </dd>
</dl> <h2>Object type 14 - Quadric surface</h2>
<p>x, y, z, limiting_radius, red, green, blue, A, B, C, D, E, F, G, H, I, J</p>
<p>Quadric surfaces include spheres, cones, ellipsoids, paraboloids, and hyperboloids. The motivation for this code was to allow rendering thermal ellipsoids for atoms, so the other shapes have not been extensively tested. A quadric surface is described by 10 parameters (A...J). Although these parameters are sufficient to describe a quadric surface located anywhere, for efficiency during rendering it is also useful to know the center and a bounding sphere. So by convention we require that (A...J) describe a surface centered at the origin, and add additional parameters x, y, z to add a translation component. Therefore a QUADRIC descriptor to render has the 17 parameters listed above.</p>
<p>The surface is the set of points for which Q(x,y,z) = 0 where</p>
<p> <br/> Q(x,y,z) = Ax2 + By2 + Cz2 + 2Dxy + 2Eyz + 2Fzx + 2Gx + 2Hy + 2Iz + J</p>
<p>Points further from the origin (prior to translation!) than the limiting radius are not rendered.</p>
 <h2>Object type 15 - TMAT Isolation</h2>
<p>Objects following this descriptor are interpreted as being in an absolute coordinate system centered at the origin and having unit extent in X, Y, and Z. If the image is rectangular, coordinates run from -0.5 to +0.5 along both X and Y. If the image is rectangular, coordinates run from -0.5 to +0.5 along the shorter dimension. The rotation and translation described by the TMAT matrix is not applied. This isolation from TMAT applies to subsequent objects until an object of type 9 is encountered.</p>
 <h2>Object type 16 - Global property</h2>
<p>Object type 16 is always followed by a single record that affects the rendering of the entire scene. Currently the options are FOG, FRONTCLIP, and BACKCLIP. There are also options ROTATION and TRANSLATION that affect only objects following their appearance in the input stream.</p>
 <h2>Object type 17 - Vertex colours</h2>
<p>Explicit vertex colours for preceding triangle or cylinder object. <br/> R1 G1 B1 R2 G2 B2 R3 G3 B3</p>
 <h2>Object type 18 - Vertex transparency</h2>
<p>Explicit transparency at vertices of preceding object. All three values are required, though only the first two are used for cylinders, and only the first one for spheres. <br/> Trans1 Trans2 Trans3</p>
 <h2>Object type 19 - TMAT Isolation</h2>
<p>Similar to object type 15, except the the x and y scales are the same only in the case of a square image. Both the x and y axes run from -0.5 to +0.5 regardless of the aspect ratio of the rendered image.</p>
 <h2>SEE ALSO</h2><p> PostScript and HTML documentation <br/> render(l)</p>
