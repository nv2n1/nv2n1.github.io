---

title: "globus_xio_file_driver_io(3)"
name: "globus_xio_file_driver_io"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_file_driver_io/"
description: "globus_xio_file_driver_io – Reading/Writing"
---

<p>globus_xio_file_driver_io – Reading/Writing</p>
<p> <br/> - Reading/Writing.</p>
  <h2>Detailed Description</h2>
<p>Reading/Writing.</p>
<p>Both the <b>globus_xio_register_read()</b> and <b>globus_xio_register_write()</b> calls follow similar semantics as described below.</p>

<p>If the waitforbytes parameter is greater than zero, the io will happen asynchronously and be completed when at least waitforbytes has been read/written.</p>

<p>If the waitforbytes parameter is equal to zero, one of the following alternative behaviors occur:</p>

<p>If the length of the buffer is &gt; 0 the read or write happens synchronously. If the user is using one of the blocking xio calls, no internal callback will occur.</p>

<p>If the length of the buffer is also 0, the call behaves like an asynchronous notification of data ready to be either read or written. ie, an asynchronous select().</p>

<p>In any case, when an error or EOF occurs before the waitforbytes request has been met, the outgoing nbytes is set to the amount of data actually read/written before the error or EOF occurred.</p>

<p>You may either use GLOBUS_XIO_FILE_SEEK or GLOBUS_XIO_SEEK to position the file pointer before each read or write or you can specify the desired offset on a data descriptor with the xio cmd, GLOBUS_XIO_DD_SET_OFFSET. Simultaneous reading and writing is only predictable if the data descriptor method is used.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
