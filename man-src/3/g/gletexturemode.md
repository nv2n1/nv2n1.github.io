---
title: "gleTextureMode(3)"
name: "gletexturemode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gletexturemode/"
description: "gleTextureMode – set the type of GLE automatic texture coordinate generation."
---

<p>gleTextureMode – set the type of GLE automatic texture coordinate generation.</p> <h2>SYNTAX</h2>
<pre>void gleTextureMode (int mode);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mode</i></dt> 
<dd>bitwise OR of GLE texture mode flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>In addition to the default glTexGen modes that are supplied by OpenGL, the tubing library also contains some of its own automatic texture coordinate generation routines. In addition, user-defined texture coord generation routines can be supplied.</p>
<p>To use texture mapping with the extrusion library, one must remember to &quot;do the obvious&quot;:</p>
<dl> 
 
<dd>Enable texture mapping through OpenGL</dd> 
 
<dd>Define and load (glTexImage2D/glBindTexture) a texture</dd> 
 
<dd>If using the routine below, then disable glTexgGen</dd>
</dl>
<p>gleTextureMode can be used to set the type of automatic texture coordinate generation to be used. The argument should be a bitwise-OR of any of the following flags:</p>
<dl> 
<dt><b>GLE_TEXTURE_ENABLE</b></dt> 
<dd>If this bit is set, then texturing is enabled. If this bit is NOT set, then automatic texture coordinate generation is disabled.</dd>
</dl>
<p>The way in which the automatic texture coordinate generation occurs is determined by one of the following flags. One and only one of these should be selected at a time. These tokens are enumerants, not bit-flags.</p>
<dl> 
<dt><b>GLE_TEXTURE_VERTEX_FLAT</b></dt> 
<dd>Uses the vertexes &quot;x&quot; coordinate as the texture &quot;u&quot; coordinate, and the accumulated segment length as the &quot;v&quot; coordinate.</dd> 
<dt><b>GLE_TEXTURE_NORMAL_FLAT</b></dt> 
<dd>Uses the normal vector's &quot;x&quot; coordinate as the texture &quot;u&quot; coordinate, and the accumulated segment length as the &quot;v&quot; coordinate.</dd> 
<dt><b>GLE_TEXTURE_VERTEX_CYL</b></dt> 
<dd>Uses u = phi/(2*pi) = arctan (vy/vx)/(2*pi) as the texture &quot;u&quot; coordinate, and the accumulated segment length as the &quot;v&quot; coordinate. In the above equation, &quot;vx&quot; and &quot;vy&quot; stand for the vertex's x and y coordinates.</dd> 
<dt><b>GLE_TEXTURE_NORMAL_CYL</b></dt> 
<dd>Uses u = phi/(2*pi) = arctan (ny/nx)/(2*pi) as the texture &quot;u&quot; coordinate, and the accumulated segment length as the &quot;v&quot; coordinate. In the above equation, &quot;nx&quot; and &quot;ny&quot; stand for the normal's x and y coordinates.</dd> 
<dt><b>GLE_TEXTURE_VERTEX_SPH</b></dt> 
<dd>Uses u = phi/(2*pi) = arctan (vy/vx)/(2*pi) as the texture &quot;u&quot; coordinate, and v = theta/pi = (1.0 - arccos(vz))/pi as the texture &quot;v&quot; coordinate. In the above equation, &quot;vx&quot;,&quot;vy&quot; and &quot;vz&quot; stand for the vertex's x, y and z coordinates.</dd> 
<dt><b>GLE_TEXTURE_NORMAL_SPH</b></dt> 
<dd>Uses u = phi/(2*pi) = arctan (ny/nx)/(2*pi) as the texture &quot;u&quot; coordinate, and v = theta/pi = (1.0 - arccos(nz))/pi as the texture &quot;v&quot; coordinate. In the above equation, &quot;nx&quot;,&quot;ny&quot; and &quot;nz&quot; stand for the normal's x, y and z coordinates.</dd> 
<dt><b>GLE_TEXTURE_VERTEX_MODEL_FLAT</b></dt> 
 
<dt><b>GLE_TEXTURE_NORMAL_MODEL_FLAT</b></dt> 
 
<dt><b>GLE_TEXTURE_VERTEX_MODEL_CYL</b></dt> 
 
<dt><b>GLE_TEXTURE_NORMAL_MODEL_CYL</b></dt> 
 
<dt><b>GLE_TEXTURE_VERTEX_MODEL_SPH</b></dt> 
 
<dt><b>GLE_TEXTURE_NORMAL_MODEL_SPH</b></dt> 
<dd>These define texture mapping modes that are very similar to those described above, except that the untransformed vertices and/or normals are used. As a result, textures tends to stick to the extrusion according to the extrusions local surface coordinates rather than according to real-space coordinates. This will in general provide the correct style of texture mapping when affine transforms are being applied to the contour, since the coordinates used are those prior to the affine transform.</dd>
</dl> <h2>OPERATION</h2>
<p>To best understand how to use the above functions, it is best to understand how the tubing is actually drawn. Let us start by defining some terms. The tubing library &quot;extrudes&quot; a &quot;contour&quot; along a &quot;path&quot;. The contour is a 2D polyline. The path is a 3D polyline. We use the word &quot;segment&quot; to refer to a straight-line segment of the path polyline. We also interchangeably use the word &quot;segment&quot; to stand for the section of the extrusion that lies along a path segment.</p>
<p>The tubing library draws segments one at a time. It uses glPushmatrix() and glPopmatrix() to orient each segment along the negative z-axis. The segment starts at z=0 and ends at some negative z-value (equal to the length of the segment). The segment is then drawn by calling glVertex3f() (and glNormal3F()) by drawing the 2D contour at z=0 and again at z=-len. (Of course, if the join style is one of the fancy ones, then the end-points are trimmed in a variety of ways, and do not land exactly on z=0, or z=-len, but they do come close). Note that glBegin() and glEnd() are called around each segment. (Note also that additional glBegins/Ends may be called to draw end-caps or filleting triangles for the more complex join styles.)</p>
<p>The obvious way to automatically generate textures is to warp the glVertex() and glNormal() functions, and compute texture coordinates based on the 3-space vertex and normal coordinates. This is essentially what the tubing code does, except that it passes some extra parameters. The glBegin calls are wrapped, and the integer segment number and the floating-point length of the segment are passed in. By knowing the segment number, and the segment length, the texture coordinates can be adjusted. Knowing the length allows the length to be accumulated, so that a texture is applied lengthwise along the extrusion. It is this accumulated length that is used in the FLAT and CYL mapping modes.</p>
<p>For each vertex, not only are the vertex x,y,z coordinates available, but so is a contour vertex counter indicating which contour vertex this corresponds to. There is also a flag indicating whether the vertex corresponds to a front or back vertex (i.e. a z=0 or z=-len vertex). Again, this info can be used to avoid confusion when drawing the more complex join styles.</p> <h2>HINTS</h2>
<p>Here are a few hints, tips, and techniques:</p>
<dl> 
<dt>o</dt> 
<dd>Hint: Confused? RUN THE DEMOS! The best way to understand what all the different texture modes are doing is to see them in action.</dd> 
<dt>o</dt> 
<dd>Hint: The texture matrix can be used to your advantage! That is, you can use glMatrixMode(GL_TEXTURE) to control how textures are mapped to the surface. In particular, you may/will want to use it to to rescale the V coordinate.</dd> 
<dt>o</dt> 
<dd>The origin of the contour will in general change the vertex x's and y's, thus changing the texture coordinates.</dd> 
<dt>o</dt> 
<dd>The contour &quot;up&quot; vector will NOT influence the texture coordinates.</dd> 
<dt>o</dt> 
<dd>For the FLAT and CYL modes, the accumulated length really is the accumulated length of the segments in modeling coordinates. Unless the extrusion is very small, this length will probably be much larger than 1.0, and so the resulting texture coordinate will wrap. You will generally want to rescale the &quot;V&quot; coordinate to make the texture map fit.</dd> 
<dt>o</dt> 
<dd>If the texture is &quot;swimming&quot; around on the surface in an undesired way, try using the &quot;MODEL&quot; version of the texture generation flag.</dd> 
<dt>o</dt> 
<dd>Typically, you will NOT want to use the &quot;SPH&quot; versions of the texture generation engine unless you really, really have an extrusion for which spherical coordinates are appropriate. Most uses of extrusions are best handled with the &quot;FLAT&quot; and &quot;CYL&quot; generation methods.</dd> 
<dt>o</dt> 
<dd>User-defined texture generation callbacks are not currently implemented, but these should be very, very easy to hack in as desired. It should be easy to let your imagination run wild in here. Look at texgen.c -- what needs to be done should be obvious, I hope. When in doubt, experiment.</dd>
</dl> <h2>BUGS</h2>
<p>Multiple threads using GLE share a single texture mode.</p> <h2>SEE ALSO</h2>
<p>gleExtrusion, gleSetJoinStyle</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
