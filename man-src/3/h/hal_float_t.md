---
title: "hal_float_t(3)"
name: "hal_float_t"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_float_t/"
description: "hal_type_t – typedefs for HAL datatypes"
---

<p>hal_type_t – typedefs for HAL datatypes</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>typedef ... <b>hal_bool;</b></dt> 
<dd>A type which may have a value of 0 or nonzero.</dd> 
<dt>typedef ... <b>hal_bit_t;</b></dt> 
<dd>A volatile type which may have a value of 0 or nonzero.</dd> 
<dt>typedef ... <b>hal_s32_t</b>;</dt> 
<dd>A volatile type which may have a value from -2147483648 to 2147483647.</dd> 
<dt>typedef ... <b>hal_u32_t</b>;</dt> 
<dd>A volatile type which may have a value from 0 to 4294967295.</dd> 
<dt>typedef ... <b>hal_port_t</b>;</dt> 
<dd>A volatile handle to a port object. Used with hal_port* functions.</dd> 
<dt>typedef ... <b>hal_float_t</b>;</dt> 
<dd>A volatile floating-point type, which typically has the same precision and range as the C type <b>double</b>.</dd> 
<dt>typedef ... <b>real_t</b>;</dt> 
<dd>A nonvolatile floating-point type with at least as much precision as <b>hal_float_t</b>.</dd> 
<dt>typedef ... <b>ireal_t</b>;</dt> 
<dd>A nonvolatile unsigned integral type the same size as <b>hal_float_t</b>.</dd> 
<dt>typedef enum <b>hal_type_t</b>;</dt> 

</dl> <dl> 
<dt><b>HAL_BIT</b></dt> 
<dd>Corresponds to the type <b>hal_bit_t</b>.</dd> 
<dt><b>HAL_FLOAT</b></dt> 
<dd>Corresponds to the type <b>hal_float_t</b>.</dd> 
<dt><b>HAL_S32</b></dt> 
<dd>Corresponds to the type <b>hal_s32_t</b>.</dd> 
<dt><b>HAL_U32</b></dt> 
<dd>Corresponds to the type <b>hal_u32_t</b>.</dd>
</dl> <h2>NOTES</h2>
<p><b>hal_bit_t</b> is typically a typedef to an integer type whose range is larger than just 0 and 1. When testing the value of a <b>hal_bit_t</b>, never compare it to 1. Prefer one of the following:</p> <ul> <li>if(b)</li> <li>if(b != 0)</li>
</ul> <p>It is often useful to refer to a type that can represent all the values as a HAL type, but without the volatile qualifier. The following types correspond with the HAL types:</p> <dl> 
<dt>hal_bit_t</dt> 
<dd>int  </dd> 
<dt>hal_s32_t</dt> 
<dd>__s32  </dd> 
<dt>hal_u32_t</dt> 
<dd>__u32  </dd> 
<dt>hal_float_t</dt> 
<dd>hal_real_t  </dd> 
<dt>hal_port_t</dt> 
<dd>int</dd>
</dl> <p>Take care not to use the types <b>s32</b> and <b>u32</b>. These will compile in kernel modules but not in userspace, and not for realtime components when using uspace realtime.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_pin_new(3hal)</b>, <b>hal_param_new(3hal)</b></p>
