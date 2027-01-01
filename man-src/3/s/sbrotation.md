---
title: "SbRotation(3)"
name: "sbrotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbrotation/"
description: "SbRotation – class for representing a rotation"
---

<p>SbRotation – class for representing a rotation</p> <h2>INHERITS FROM</h2>
<p>SbRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbRotation:</p><pre><code>SbRotation()
SbRotation(const SbVec3f &amp;axis, float radians)
SbRotation(const float v[4])
SbRotation(float q0, float q1, float q2, float q3)
SbRotation(const SbMatrix &amp;m)
SbRotation(const SbVec3f &amp;rotateFrom, const SbVec3f &amp;rotateTo)
const float * getValue() const
void getValue(float &amp;q0, float &amp;q1, float &amp;q2, float &amp;q3) const
SbRotation &amp; setValue(float q0, float q1, float q2, float q3)
void getValue(SbVec3f &amp;axis, float &amp;radians) const
void getValue(SbMatrix &amp;matrix) const
SbRotation &amp; invert()
SbRotation inverse() const
SbRotation &amp; setValue(const float q[4])
SbRotation &amp; setValue(const SbMatrix &amp;m)
SbRotation &amp; setValue(const SbVec3f &amp;axis, float radians)
SbRotation &amp; setValue(const SbVec3f &amp;rotateFrom, const SbVec3f &amp;rotateTo)
SbRotation &amp; operator *=(const SbRotation &amp;q)
int operator ==(const SbRotation &amp;q1, const SbRotation &amp;q2)
int operator !=(const SbRotation &amp;q1, const SbRotation &amp;q2)
SbBool equals(const SbRotation &amp;r, float tolerance) const
SbRotation operator *(const SbRotation &amp;q1, const SbRotation &amp;q2)
void multVec(const SbVec3f &amp;src, SbVec3f &amp;dst) const
void scaleAngle(float scaleFactor )
static SbRotation slerp(const SbRotation &amp;rot0, const SbRotation &amp;rot1, float t)
static SbRotation identity()</code></pre><h2>DESCRIPTION</h2>
<p>Object that stores a rotation. There are several ways to specify a rotation: quaternion (4 floats), 4x4 rotation matrix, or axis and angle. All angles are in radians and all rotations are right-handed.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbRotation</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbRotation</b><b>(const SbVec3f &amp;axis, float radians)</b> <br/> <br/> <b>	</b><b></b><b>SbRotation</b><b>(const float v[4])</b> <br/> <br/> <b>	</b><b></b><b>SbRotation</b><b>(float q0, float q1, float q2, float q3)</b> <br/> <br/> <b>	</b><b></b><b>SbRotation</b><b>(const SbMatrix &amp;m)</b> <br/> <br/> <b>	</b><b></b><b>SbRotation</b><b>(const SbVec3f &amp;rotateFrom, const SbVec3f &amp;rotateTo)</b> <br/> <br/> Constructors for rotation. The axis/radians constructor creates a rotation of angle radians about the given axis. The constructors that take four floats create a quaternion from those floats (careful, this differs from the four numbers in an axis/radian definition). Matrix constructor requires a valid rotation matrix. The rotateFrom/To constructor defines rotation that rotates from one vector into another. The <b>rotateFrom</b> and <b>rotateTo</b> vectors are normalized by the constructor before calculating the rotation.</p>
<p> <br/> <br/> <b>const float *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns pointer to array of 4 components defining quaternion.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(float &amp;q0, float &amp;q1, float &amp;q2, float &amp;q3) const</b> <br/> <br/> Returns 4 individual components of rotation quaternion.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>setValue</b><b>(float q0, float q1, float q2, float q3)</b> <br/> <br/> Sets value of rotation from 4 individual components of a quaternion.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(SbVec3f &amp;axis, float &amp;radians) const</b> <br/> <br/> Returns corresponding 3D rotation axis vector and angle in radians.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(SbMatrix &amp;matrix) const</b> <br/> <br/> Returns corresponding 4x4 rotation matrix.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>invert</b><b>()</b> <br/> <br/> Changes a rotation to be its inverse.</p>
<p> <br/> <br/> <b>SbRotation	</b><b></b><b>inverse</b><b>() const</b> <br/> <br/> Returns the inverse of a rotation.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>setValue</b><b>(const float q[4])</b> <br/> <br/> Sets value of rotation from array of 4 components of a quaternion.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>setValue</b><b>(const SbMatrix &amp;m)</b> <br/> <br/> Sets value of rotation from a rotation matrix.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;axis, float radians)</b> <br/> <br/> Sets value of vector from 3D rotation axis vector and angle in radians.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;rotateFrom, const SbVec3f &amp;rotateTo)</b> <br/> <br/> Sets rotation to rotate one direction vector to another. The <b>rotateFrom</b> and <b>rotateTo</b> arguments are normalized before the rotation is calculated.</p>
<p> <br/> <br/> <b>SbRotation &amp;	</b><b></b><b>operator *=</b><b>(const SbRotation &amp;q)</b> <br/> <br/> Multiplies by another rotation; results in product of rotations.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbRotation &amp;q1, const SbRotation &amp;q2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbRotation &amp;q1, const SbRotation &amp;q2)</b> <br/> <br/> Equality comparison operators.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>equals</b><b>(const SbRotation &amp;r, float tolerance) const</b> <br/> <br/> Equality comparison within given tolerance — the square of the length of the maximum distance between the two quaternion vectors.</p>
<p> <br/> <br/> <b>SbRotation	</b><b></b><b>operator *</b><b>(const SbRotation &amp;q1, const SbRotation &amp;q2)</b> <br/> <br/> Multiplication of two rotations; results in product of rotations.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>multVec</b><b>(const SbVec3f &amp;src, SbVec3f &amp;dst) const</b> <br/> <br/> Multiplies the given vector by the matrix of this rotation.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>scaleAngle</b><b>(float scaleFactor )</b> <br/> <br/> Keep the axis the same. Multiply the angle of rotation by the amount <b>scaleFactor</b>.</p>
<p> <br/> <br/> <b>static SbRotation	</b><b></b><b>slerp</b><b>(const SbRotation &amp;rot0, const SbRotation &amp;rot1, float t)</b> <br/> <br/> Spherical linear interpolation: as <b>t</b> goes from 0 to 1, returned value goes from <b>rot0</b> to <b>rot1</b>.</p>
<p> <br/> <br/> <b>static SbRotation	</b><b></b><b>identity</b><b>()</b> <br/> <br/> Returns a null rotation.</p>
 <h2>NOTES</h2>
<p>Rotations are stored internally as quaternions.</p> <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbMatrix</b></p>
