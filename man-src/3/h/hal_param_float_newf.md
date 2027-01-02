---
title: "hal_param_float_newf(3)"
name: "hal_param_float_newf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_param_float_newf/"
description: "hal_param_new – creates a HAL parameter"
---

<p>hal_param_new – creates a HAL parameter</p>
 <h2>SYNTAX</h2>
<p> <br/> int hal_param_bit_new(const char *<i>name</i>, hal_param_dir_t <i>dir</i>, hal_bit_t * <i>data_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_param_float_new(const char *<i>name</i>, hal_param_dir_t <i>dir</i>, hal_float_t * <i>data_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_param_u32_new(const char *<i>name</i>, hal_param_dir_t <i>dir</i>, hal_u32_t * <i>data_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_param_s32_new(const char *<i>name</i>, hal_param_dir_t <i>dir</i>, hal_s32_t * <i>data_addr</i>, int <i>comp_id</i>)</p>

<p> <br/> int hal_param_bit_newf(hal_param_dir_t <i>dir</i>, hal_bit_t * <i>data_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_param_float_newf(hal_param_dir_t <i>dir</i>, hal_float_t * <i>data_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_param_u32_newf(hal_param_dir_t <i>dir</i>, hal_u32_t * <i>data_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_param_s32_newf(hal_param_dir_t <i>dir</i>, hal_s32_t * <i>data_addr</i>, int <i>comp_id</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int hal_param_new(const char *<i>name</i>, hal_type_t <i>type</i>, hal_param_dir_t <i>dir</i>, void *<i>data_addr</i>, int <i>comp_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>The name to give to the created parameter</dd> 
<dt><i>dir</i></dt> 
<dd>The direction of the parameter, from the viewpoint of the component. It may be one of <b>HAL_RO</b>, or <b>HAL_RW</b> A component may assign a value to any parameter, but other programs (such as halcmd) may only assign a value to a parameter that is <b>HAL_RW</b>.</dd> 
<dt><i>data_addr</i></dt> 
<dd>The address of the data, which must lie within memory allocated by <b>hal_malloc</b>.</dd> 
<dt><i>comp_id</i></dt> 
<dd>A HAL component identifier returned by an earlier call to <b>hal_init</b>.</dd> 
<dt><i>fmt, ...</i></dt> 
<dd>A printf-style format string and arguments</dd> 
<dt><i>type</i></dt> 
<dd>The type of the parameter, as specified in <b>hal_type_t(3hal)</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>hal_param_new</b> family of functions create a new <i>param</i> object.</p>
<p>There are functions for each of the data types that the HAL supports. Pins may only be linked to signals of the same type.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p> <h2>SEE ALSO</h2>
<p><b>hal_type_t(3hal)</b></p>
