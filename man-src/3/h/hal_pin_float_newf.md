---
title: "hal_pin_float_newf(3)"
name: "hal_pin_float_newf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_pin_float_newf/"
description: "hal_pin_new – creates a HAL pin"
---

<p>hal_pin_new – creates a HAL pin</p>
 <h2>SYNTAX</h2>
<p> <br/> int hal_pin_bit_new(const char *<i>name</i>, hal_pin_dir_t <i>dir</i>, hal_bit_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_pin_float_new(const char *<i>name</i>, hal_pin_dir_t <i>dir</i>, hal_float_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_pin_u32_new(const char *<i>name</i>, hal_pin_dir_t <i>dir</i>, hal_u32_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_pin_s32_new(const char *<i>name</i>, hal_pin_dir_t <i>dir</i>, hal_s32_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_pin_port_new(const char *<i>name</i>, hal_pin_dir_t <i>dir</i>, hal_port_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_pin_bit_newf(hal_pin_dir_t <i>dir</i>, hal_bit_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_pin_float_newf(hal_pin_dir_t <i>dir</i>, hal_float_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_pin_u32_newf(hal_pin_dir_t <i>dir</i>, hal_u32_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_pin_s32_newf(hal_pin_dir_t <i>dir</i>, hal_s32_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_pin_port_newf(hal_pin_dir_t <i>dir</i>, hal_port_t ** <i>data_ptr_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_pin_new(const char *<i>name</i>, hal_type_t <i>type</i>, hal_pin_dir_t <i>dir</i>, void **<i>data_ptr_addr</i>, int <i>comp_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>name of the pin</dd> 
<dt><i>dir</i></dt> 
<dd> <p>The direction of the pin, from the viewpoint of the component. It may be one of <b>HAL_IN</b>, <b>HAL_OUT</b>, or <b>HAL_IO</b>. Any number of <b>HAL_IN</b> or <b>HAL_IO</b> pins may be connected to the same signal, but at most one <b>HAL_OUT</b> pin is permitted. A component may assign a value to a pin that is <b>HAL_OUT</b> or <b>HAL_IO</b>, but may not assign a value to a pin that is <b>HAL_IN</b>.</p>  </dd> 
<dt><i>data_ptr_addr</i></dt> 
<dd>The address of the pointer-to-data, which must lie within memory allocated by <b>hal_malloc</b>.  </dd> 
<dt><i>comp_id</i></dt> 
<dd>HAL component identifier returned by an earlier call to <b>hal_init</b>.  </dd> 
<dt><i>fmt,</i></dt> 
<dd>printf-style format string and arguments  </dd> 
<dt><i>type</i></dt> 
<dd>The type of the param, as specified in <b>hal_type_t(3hal)</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>hal_pin_new</b> family of functions create a new <i>pin</i> object. Once a pin has been created, it can be linked to a signal object using <b>hal_link</b>. A pin contains a pointer, and the component that owns the pin can dereference the pointer to access whatever signal is linked to the pin. (If no signal is linked, it points to a dummy signal.)</p>
<p>There are functions for each of the data types that the HAL supports. Pins may only be linked to signals of the same type.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or a negative errno value on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_type_t(3hal)</b>, <b>hal_link(3hal)</b></p>
