---
title: "RTCQuaternionDecomposition(3)"
name: "rtcquaterniondecomposition"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcquaterniondecomposition/"
description: "RTCQuaternionDecomposition – The struct RTCQuaternionDecomposition represents an affine transformation decomposed into three parts."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCQuaternionDecomposition - structure that represents a quaternion
  decomposition of an affine transformation
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>struct RTCQuaternionDecomposition
{
  float scale_x, scale_y, scale_z;
  float skew_xy, skew_xz, skew_yz;
  float shift_x, shift_y, shift_z;
  float quaternion_r, quaternion_i, quaternion_j, quaternion_k;
  float translation_x, translation_y, translation_z;
};
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The struct RTCQuaternionDecomposition represents an affine transformation decomposed into three parts. An upper triangular scaling/skew/shift matrix</p>

<p>$$ S = \left( \begin{array}{cccc} scale_x &amp; skew_{xy} &amp; skew_{xz} &amp; shift_x \\ 0 &amp; scale_y &amp; skew_{yz} &amp; shift_y \\ 0 &amp; 0 &amp; scale_z &amp; shift_z \\ 0 &amp; 0 &amp; 0 &amp; 1 \\ \end{array} \right), $$</p>
<p>a translation matrix</p>

<p>$$ T = \left( \begin{array}{cccc} 1 &amp; 0 &amp; 0 &amp; translation_x \\ 0 &amp; 1 &amp; 0 &amp; translation_y \\ 0 &amp; 0 &amp; 1 &amp; translation_z \\ 0 &amp; 0 &amp; 0 &amp; 1 \\ \end{array} \right), $$</p>
<p>and a rotation matrix <i>R</i>, represented as a quaternion</p>
<p><i>q</i><i>u</i><i>a</i><i>t</i><i>e</i><i>r</i><i>n</i><i>i</i><i>o</i><i>n</i>~<i>r</i>~ + <i>q</i><i>u</i><i>a</i><i>t</i><i>e</i><i>r</i><i>n</i><i>i</i><i>o</i><i>n</i>~<i>i</i>~ <b>i</b> + <i>q</i><i>u</i><i>a</i><i>t</i><i>e</i><i>r</i><i>n</i><i>i</i><i>o</i><i>n</i>~<i>j</i>~ <b>i</b> + <i>q</i><i>u</i><i>a</i><i>t</i><i>e</i><i>r</i><i>n</i><i>i</i><i>o</i><i>n</i>~<i>k</i>~ <b>k</b></p>
<p>where <b>i</b>, <b>j</b> <b>k</b> are the imaginary quaternion units. The passed quaternion will be normalized internally.</p>
<p>The affine transformation matrix corresponding to a RTCQuaternionDecomposition is <i>T</i><i>R</i><i>S</i> and a point <i>p</i> = (<i>p</i>~<i>x</i>~, <i>p</i>~<i>y</i>~, <i>p</i>~<i>z</i>~, 1)^<i>T</i>^ will be transformed as</p>
<p><i>p</i>′ = <i>T</i> <i>R</i> <i>S</i> <i>p</i>.</p>
<p>The functions rtcInitQuaternionDecomposition, rtcQuaternionDecompositionSetQuaternion, rtcQuaternionDecompositionSetScale, rtcQuaternionDecompositionSetSkew, rtcQuaternionDecompositionSetShift, and rtcQuaternionDecompositionSetTranslation allow to set the fields of the structure more conveniently.</p> <h3>EXIT STATUS</h3>
<p>No error code is set by this function.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryTransformQuaternion], [rtcInitQuaternionDecomposition]</p>
