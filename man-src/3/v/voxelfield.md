---
title: "VoxelField(3)"
name: "voxelfield"
section: "3"
letter: "v"
url: "/docs/linux/man/3-voxelfield/"
description: "vpSetVoxelField, vpFieldOffset – define the size and location of a voxel field"
---

<p>vpSetVoxelField, vpFieldOffset – define the size and location of a voxel field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpSetVoxelField(vpc, field_num, field_size, field_offset, field_max)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>field_num;</i></dd> 
 
<dd>int <i>field_size;</i></dd> 
 
<dd>int <i>field_offset;</i></dd> 
 
<dd>int <i>field_max;</i>  </dd>
</dl><p>int</p><pre><code>vpFieldOffset(voxel_ptr, field_name)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>LITERAL <i>field_name;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>field_num</i></dt> 
<dd>Field number for the field to define (first field is 0).</dd> 
<dt><i>field_size</i></dt> 
<dd>Size of the field in bytes.</dd> 
<dt><i>field_offset</i></dt> 
<dd>Number of bytes from the beginning of the voxel to the beginning of the field.</dd> 
<dt><i>field_max</i></dt> 
<dd>Maximum possible value of the field.</dd> 
<dt><i>voxel_ptr</i></dt> 
<dd>Pointer to a C structure defining the fields in the voxel.</dd> 
<dt><i>field_name</i></dt> 
<dd>Literal name of the voxel field in the C structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpSetVoxelField</b> is used to define the size and location of each field in a voxel. Once you have chosen the sizes and order for the voxel fields, call <b>vpSetVoxelSize</b> once and then call <b>vpSetVoxelField</b> once for each field. Each field has a unique field number (the <i>field_num</i> argument); the first field is 0, the next is 1, and so on, up to one less than the total number of fields defined with <i>VpSetVoxelSize</i>. The <i>field_max</i> argument is used to determine the required size for lookup tables indexed by the value in a particular field; the maximum field value may be any number from 0 to the maximum unsigned integer representable by the field size.</p>
<p>If you have declared the layout of a voxel using a C structure then you can use the <i>sizeof</i> operator and the <b>vpFieldOffset</b> macro to compute the field sizes and offsets. <b>vpFieldOffset</b> returns the number of bytes from the beginning of a C structure to the beginning of a particular field in the structure. For example, the following code shows how to declare the size and offset for one voxel field:</p>
<dl> 
 
<dd> <pre>struct voxel {
    char field0;
    char field1;
    short field2;
} *dummy_voxel;
#define SIZE_0	sizeof(char)
#define OFFSET_0	vpFieldOffset(dummy_voxel, field0)
#define MAX_0	127
vpSetVoxelField(vpc, 0, SIZE_0, OFFSET_0, MAX_0);</pre> </dd>
</dl>
<pre>The size of each field must be 1, 2 or 4 bytes.
You must also obey any byte-alignment restrictions required by your
hardware.  On many machines, two-byte fields must begin on a two-byte
boundary and four-byte fields must begin on a four-byte boundary.
The total size of a voxel may also need to be padded so that voxels
packed one after the other still obey the alignment restrictions.
If you declare your voxel as a C structure and use the <i>sizeof</i>
operator and the <b>vpFieldOffset</b> macro then you should always get
correct results.  However, if you do not consider alignment
restrictions when choosing the voxel field ordering the compiler may
have to insert padding for you, resulting in wasted memory.</pre>
<pre>Some of the VolPack routines require you to declare fields of a
particular size in order to store their results.  The functions to
precompute surface normals and gradient magnitudes (see
vpVolumeNormals(3), vpScanlineNormals(3), vpClassifyVolume(3),
vpClassifyScalars(3) and vpClassifyScanline(3)) can optionally store a
one-byte scalar value, a one-byte
gradient magnitude, and a two-byte surface normal value in each voxel.
The following constants defined in volpack.h give the corresponding
maximum field values: VP_SCALAR_MAX, VP_GRAD_MAX, and VP_NORM_MAX.
If you choose not to use these functions then there is no need to
declare these fields.</pre>
<pre>It is usually not necessary to declare a field for the voxel opacity
if the opacity can be computed from the other voxel fields.  See
vpSetClassifierTable(3) for further discussion.</pre>
<pre>If the call to <b>vpSetVoxelSize</b> succeeds, any existing precomputed
volume data structures in the context are destroyed.</pre> <h2>STATE VARIABLES</h2>
<p>The current voxel field parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_FIELD_SIZES, VP_FIELD_OFFSETS, VP_FIELD_MAXES.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The field number, size or offset is out of range.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetvoxelsize/">vpSetVoxelSize</a>(3)</p>
