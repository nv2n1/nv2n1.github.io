---
title: "globus_xio_ordering_set_max_read_count(3)"
name: "globus_xio_ordering_set_max_read_count"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_ordering_set_max_read_count/"
description: "globus_xio_ordering_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_ordering_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_ordering_cmd_t { GLOBUS_XIO_ORDERING_SET_OFFSET, GLOBUS_XIO_ORDERING_SET_MAX_READ_COUNT, GLOBUS_XIO_ORDERING_GET_MAX_READ_COUNT, GLOBUS_XIO_ORDERING_SET_BUFFERING, GLOBUS_XIO_ORDERING_GET_BUFFERING, GLOBUS_XIO_ORDERING_SET_BUF_SIZE, GLOBUS_XIO_ORDERING_GET_BUF_SIZE, GLOBUS_XIO_ORDERING_SET_MAX_BUF_COUNT, GLOBUS_XIO_ORDERING_GET_MAX_BUF_COUNT }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_ORDERING_SET_OFFSET, globus_off_t offset)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_SET_MAX_READ_COUNT, int max_read_count)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_GET_MAX_READ_COUNT, int *max_read_count_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_SET_BUFFERING, globus_bool_t buffering)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_GET_BUFFERING, globus_bool_t *buffering_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_SET_BUF_SIZE, int buf_size)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_GET_BUF_SIZE, int *buf_size_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_SET_MAX_BUF_COUNT, int max_buf_count)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_ORDERING_GET_MAX_BUF_COUNT, int *max_buf_count_out)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>Ordering driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_ordering_cmd_t</b></h3>
<p>ORDERING driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_ORDERING_SET_OFFSET </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_SET_MAX_READ_COUNT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_GET_MAX_READ_COUNT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_SET_BUFFERING </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_GET_BUFFERING </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_SET_BUF_SIZE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_GET_BUF_SIZE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_SET_MAX_BUF_COUNT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_GET_MAX_BUF_COUNT </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_GET_BUF_SIZE</b> , int * buf_size_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the size of the buffer used for the internal reads.</p>

<p><b>Parameters</b></p>
<p><i>buf_size_out</i> The buffer size will be stored in here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_GET_BUFFERING</b> , globus_bool_t * buffering_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the buffering flag on the attr.</p>

<p><b>Parameters</b></p>
<p><i>buffering_out</i> Buffering flag will be stored in here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_GET_MAX_BUF_COUNT</b> , int * max_buf_count_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the maximum buffer count set on the attr.</p>

<p><b>Parameters</b></p>
<p><i>max_buf_count_out</i> The maximun buffer count will be stored in here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_GET_MAX_READ_COUNT</b> , int * max_read_count_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the maximum number of parallel reads set on the attr.</p>

<p><b>Parameters</b></p>
<p><i>max_read_count_out</i> The maximum number of parallel reads allowed will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_SET_BUF_SIZE</b> , int buf_size)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the size of the buffer that ordering driver creates to use for reading data from the driver below it.</p>

<p><b>Parameters</b></p>
<p><i>buf_size</i> Specifies the buffer size for internal reads (default is 100 KB).</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_SET_BUFFERING</b> , globus_bool_t buffering)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. This driver can be used in 2 modes; ordering (care about offsets of the data read - underlying transport driver may deliver data out of order - this driver will rearrange data based on the offset and deliver inorder to user) and buffering (do not care about offsets - just buffer the data read abd deliver it when requested). This attribute control can be used to enable buffering.</p>

<p><b>Parameters</b></p>
<p><i>buffering</i> GLOBUS_TRUE to enable buffering, GLOBUS_FALSE (default) to disable buffering.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_SET_MAX_BUF_COUNT</b> , int max_buf_count)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the maximum number of buffers that this driver can create for reading data from the driver below it.</p>

<p><b>Parameters</b></p>
<p><i>max_buf_count</i> Specifies the max buffer count for internal reads (default is 100).</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_ORDERING_SET_MAX_READ_COUNT</b> , int max_read_count)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the maximum number of reads that ordering driver can have outstanding on driver(s) below.</p>

<p><b>Parameters</b></p>
<p><i>max_read_count</i> Specifies the maximum number of parallel reads (default is 1).</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_ORDERING_SET_OFFSET</b> , globus_off_t offset)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set offset for the next IO operation. This is not allowed when there is an outstanding IO operation. This operation clears all the buffered data.</p>

<p><b>Parameters</b></p>
<p><i>offset</i> Specifies the offset to use in the next IO operation.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
