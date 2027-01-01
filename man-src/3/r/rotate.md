---
title: "Rotate(3)"
name: "rotate"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotate/"
description: "vpRotate – multiply the current transformation matrix by a rotation matrix"
---

<p>vpRotate – multiply the current transformation matrix by a rotation matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpRotate(vpc, axis, degrees)</code></pre><dl> 
 
<dd>vpContext <i>*vpc;</i></dd> 
 
<dd>int <i>axis;</i></dd> 
 
<dd>double <i>degrees;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>axis</i></dt> 
<dd>Rotation axis code (VP_X_AXIS, VP_Y_AXIS or VP_Z_AXIS).</dd> 
<dt><i>degrees</i></dt> 
<dd>Number of degrees to rotate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpRotate</b> is used to multiply the current transformation matrix by a 4-by-4 rotation matrix. The rotation axis must be one of the three principal viewing axes and is specified with one of the following codes: VP_X_AXIS	X axis <br/> VP_Y_AXIS	Y axis <br/> VP_Z_AXIS	Z axis</p>
<p>The rotation angle is specified in degrees. A positive angle indicates a clockwise rotation when looking towards the positive direction along the axis. For an X-axis rotation, the rotation matrix is:</p>
<dl> 
 
<dd>	1	0	0	0 <br/> 0	cos(d)	sin(d)	0 <br/> 0	-sin(d)	cos(d)	0 <br/> 0	0	0	1</dd>
</dl>
<p>where d stands for the <i>degrees</i> argument. For a Y-axis rotation, the rotation matrix is:</p>
<dl> 
 
<dd>	cos(d)	0	-sin(d)	0 <br/> 0	1	0	0 <br/> sin(d)	0	cos(d)	0 <br/> 0	0	0	1</dd>
</dl>
<p>For a Z-axis rotation, the rotation matrix is:</p>
<dl> 
 
<dd>	cos(d)	sin(d)	0	0 <br/> -sin(d)	cos(d)	0	0 <br/> 0	0	1	0 <br/> 0	0	0	1</dd>
</dl>
<p>Use <b>vpCurrentMatrix</b> to set the current transformation matrix. By default, the rotation matrix is post-multiplied (M = M*R where M is the current matrix and R is the rotation matrix). The VP_CONCAT_MODE option to <b>vpSeti</b> can be used to select pre-multiplication.</p> <h2>STATE VARIABLES</h2>
<p>The current matrix concatenation parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_CURRENT_MATRIX, VP_CONCAT_MODE.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>The <i>axis</i> argument is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3)</p>
