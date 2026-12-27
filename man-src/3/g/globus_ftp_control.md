---

title: "globus_ftp_control(3)"
name: "globus_ftp_control"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_control/"
description: "globus_ftp_control – GridFTP Control API"
---

<p>globus_ftp_control – GridFTP Control API</p>
<p> <br/> - GridFTP Control API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>GridFTP Constants Constants. GridFTP Server Control Manage GridFTP Server Control Connections. GridFTP Control Client Control Client. GridFTP Data Connections Data Connections.</p><h2>Detailed Description</h2>
<p>GridFTP Control API.</p>
<p>The globus_ftp_control library provides low-level services needed to implement FTP client and servers. The API provided is protocol specific. See the GASS Transfer library for a protocol-independent transfer interface.</p>

<p>This data transfer portion of this API provides support for the standard data methods described in the <b>FTP Specification</b> as well as <b>extensions</b> for parallel, striped, and partial data transfer.</p>

<p>Any program that uses the GridFTP Control Library must include the <b>globus_ftp_control.h</b> header.</p>

<p>The API documentation is organized into several sections</p>
<ul> <li><b>GridFTP Server Control</b></li> <li><b>GridFTP Control Client</b></li> <li><b>GridFTP Data Connections</b></li> <li><b>GridFTP Constants</b></li>
</ul>
<p>The Globus FTP Control library uses the standard module activation and deactivation API to initialize it's state. Before any GridFTP functions are called, the module must be activated</p>

<pre>globus_module_activate(GLOBUS_FTP_CONTROL_MODULE);</pre>
<p>This function returns GLOBUS_SUCCESS if the GridFTP library was successfully initialized. This may be called multiple times.</p>

<p>To deactivate the GridFTP library, the following must be called</p>

<pre>globus_module_deactivate(GLOBUS_FTP_CONTROL_MODULE);</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_control from the source code.</p>
