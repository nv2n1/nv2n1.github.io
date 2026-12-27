---

title: "globus_xio_file_driver_instance(3)"
name: "globus_xio_file_driver_instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_file_driver_instance/"
description: "globus_xio_file_driver_instance – Opening/Closing"
---

<p>globus_xio_file_driver_instance – Opening/Closing</p>
<p> <br/> - Opening/Closing.</p>
  <h2>Detailed Description</h2>
<p>Opening/Closing.</p>
<p>An XIO handle with the file driver can be created with <b>globus_xio_handle_create()</b></p>

<p>If there is no handle set on the attr passed to the <b>globus_xio_open()</b> call, it performs the equivalent of an open() call. In this case, the contact string must contain either a pathname or one of stdin://, stdout://, or stderr://. If a pathname is used, that path is opened. If one of the schemes are used the corresponding stdio handle is used (retrieved with fileno()).</p>

<p>In either of the above cases, it is most efficient to call the blocking version of <b>globus_xio_open()</b>. It is also safe to call within a locked critical section.</p>

<p>When the XIO handle is closed, the file driver will destroy its internal resources and close the fd (unless this fd was set on an attr or converted from one of the stdio handles).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
