---

title: "globus_xio_ordering_driver_io(3)"
name: "globus_xio_ordering_driver_io"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_ordering_driver_io/"
description: "globus_xio_ordering_driver_io – Reading/Writing"
---

<p>globus_xio_ordering_driver_io – Reading/Writing</p>
<p> <br/> - Reading/Writing.</p>
  <h2>Detailed Description</h2>
<p>Reading/Writing.</p>
<p>Ordering driver does not allow multiple <b>globus_xio_register_read()</b> to be outstanding. This limitation is there to enforce that the users get the read callback in order. There is a known issue in enforcing the order in which read callbacks are delivered with multiple outstanding reads. This limitation does not restrict the use of parallel reads feature provided by the underlying transport driver. <b>GLOBUS_XIO_ORDERING_SET_MAX_READ_COUNT</b> on the attr can be used to specify the number of parallel reads. Ordering will have a maximum of this many number of reads outstanding to the driver below it on the stack. It buffers the data read and delivers it to the user in order.</p>

<p><b>globus_xio_register_write()</b> does not enforce any restriction.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
