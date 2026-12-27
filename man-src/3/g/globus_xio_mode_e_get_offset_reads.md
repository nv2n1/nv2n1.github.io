---
title: "globus_xio_mode_e_get_offset_reads(3)"
name: "globus_xio_mode_e_get_offset_reads"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_mode_e_get_offset_reads/"
description: "globus_xio_mode_e_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_mode_e_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_mode_e_cmd_t { GLOBUS_XIO_MODE_E_SET_STACK, GLOBUS_XIO_MODE_E_GET_STACK, GLOBUS_XIO_MODE_E_SET_NUM_STREAMS, GLOBUS_XIO_MODE_E_GET_NUM_STREAMS, GLOBUS_XIO_MODE_E_SET_OFFSET_READS, GLOBUS_XIO_MODE_E_GET_OFFSET_READS, GLOBUS_XIO_MODE_E_SET_MANUAL_EODC, GLOBUS_XIO_MODE_E_GET_MANUAL_EODC, GLOBUS_XIO_MODE_E_SEND_EOD, GLOBUS_XIO_MODE_E_SET_EODC, GLOBUS_XIO_MODE_E_DD_GET_OFFSET, GLOBUS_XIO_MODE_E_SET_STACK_ATTR, GLOBUS_XIO_MODE_E_GET_STACK_ATTR }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_SET_STACK, globus_xio_stack_t stack)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_GET_STACK, globus_xio_stack_t *stack_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_SET_NUM_STREAMS, int num_streams)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_GET_NUM_STREAMS, int *num_streams_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_SET_OFFSET_READS, globus_bool_t offset_reads)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_GET_OFFSET_READS, globus_bool_t *offset_reads_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_SET_MANUAL_EODC, globus_bool_t manual_eodc)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_GET_MANUAL_EODC, globus_bool_t *manual_eodc_out)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_MODE_E_SEND_EOD, globus_bool_t send_eod)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_MODE_E_SET_EODC, int eod_count)
globus_result_t globus_xio_data_descriptor_cntl (dd, driver, GLOBUS_XIO_MODE_E_DD_GET_OFFSET, globus_off_t *offset_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_SET_STACK_ATTR, globus_xio_stack_t stack)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_MODE_E_GET_STACK_ATTR, globus_xio_attr_t *stack_out)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>Mode_e driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p>

<p><b>globus_xio_server_cntl()</b></p>

<p><b>globus_xio_data_descriptor_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_mode_e_cmd_t</b></h3>
<p>doxygen varargs filter stuff MODE_E driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_STACK </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_GET_STACK </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_NUM_STREAMS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_GET_NUM_STREAMS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_OFFSET_READS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_GET_OFFSET_READS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_MANUAL_EODC </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_GET_MANUAL_EODC </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SEND_EOD </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_EODC </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_DD_GET_OFFSET </i></b></dt> 
<dd>See usage for: <b>globus_xio_data_descriptor_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_SET_STACK_ATTR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_MODE_E_GET_STACK_ATTR </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_GET_MANUAL_EODC</b> , globus_bool_t * manual_eodc_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get MANUAL_EODC flag on the attr.</p>

<p><b>Parameters</b></p>
<p><i>manual_eodc_out</i> The MANUAL_EODC flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_GET_NUM_STREAMS</b> , int * num_streams_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the number of streams on the attr.</p>

<p><b>Parameters</b></p>
<p><i>num_streams_out</i> The stream count will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_GET_OFFSET_READS</b> , globus_bool_t * offset_reads_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get OFFSET_READS flag on the attr.</p>

<p><b>Parameters</b></p>
<p><i>offset_reads_out</i> The OFFSET_READS flag will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_GET_STACK</b> , globus_xio_stack_t * stack_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the stack on the attr.</p>

<p><b>Parameters</b></p>
<p><i>stack_out</i> The stack will be stored here. If none is set, GLOBUS_NULL will be set.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_GET_STACK_ATTR</b> , globus_xio_attr_t * stack_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the attr that will be used with the stack. This is intended for use with GLOBUS_XIO_MODE_E_SET_STACK.</p>

<p><b>Parameters</b></p>
<p><i>stack_out</i> The stack will be stored here. If none is set, GLOBUS_NULL will be set.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_SET_MANUAL_EODC</b> , globus_bool_t manual_eodc)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set flag to indicate whether EODC will be set manually by the user on a data_desc or the driver has to calculate the EODC</p>

<p><b>Parameters</b></p>
<p><i>manual_eodc</i> GLOBUS_TRUE to set EODC manually, GLOBUS_FALSE to not set EODC manually (default).</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_SET_NUM_STREAMS</b> , int num_streams)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the number of streams to be used between the client and the server.</p>

<p><b>Parameters</b></p>
<p><i>num_streams</i> Specifies the number of streams to use.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_SET_OFFSET_READS</b> , globus_bool_t offset_reads)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set flag to indicate whether the data read from user would always be preceded by an offset read or not. The user can do a read with wait_for_bytes set to zero, to find the offset of the data that he is going to get in his next read operation</p>

<p><b>Parameters</b></p>
<p><i>offset_reads</i> GLOBUS_TRUE to enable offset reads, GLOBUS_FALSE to disable offset reads (default).</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_SET_STACK</b> , globus_xio_stack_t stack)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the stack (of xio drivers) to be used for the connection(s).</p>

<p>Do not create a new ftp client handle, use this handle instead.</p>

<p><b>Parameters</b></p>
<p><i>stack</i> Specifies the stack to use for the connection(s). Note: this stack will not be destroyed.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_MODE_E_SET_STACK_ATTR</b> , globus_xio_stack_t stack)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the attr to be used with the stack set from GLOBUS_XIO_MODE_E_SET_STACK.</p>

<p>Do not create a new ftp client handle, use this handle instead.</p>

<p><b>Parameters</b></p>
<p><i>stack</i> Specifies the stack to use for the connection(s). Note: this stack will not be destroyed.</p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_MODE_E_DD_GET_OFFSET</b> , globus_off_t * offset_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get offset of the next available data</p>

<p>Used only if OFFSET_READS is enabled.</p>

<p><b>Parameters</b></p>
<p><i>offset_out</i> offset will be stored here</p> <h3>globus_result_t globus_xio_data_descriptor_cntl (dd , driver , <b>GLOBUS_XIO_MODE_E_SEND_EOD</b> , globus_bool_t send_eod)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set SEND_EOD flag</p>

<p>Used only for data descriptors to write calls.</p>

<p><b>Parameters</b></p>
<p><i>send_eod</i> GLOBUS_TRUE to send EOD, GLOBUS_FALSE to not send EOD (default).</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_MODE_E_SET_EODC</b> , int eod_count)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set EOD count</p>

<p>Used only if MANUAL_EODC flag is set to GLOBUS_TRUE.</p>

<p><b>Parameters</b></p>
<p><i>eod_count</i> specifies the eod count</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
