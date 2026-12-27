---

title: "globus_gsi_sysconfig(3)"
name: "globus_gsi_sysconfig"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_sysconfig/"
description: "globus_gsi_sysconfig – Globus GSI System Config API"
---

<p>globus_gsi_sysconfig – Globus GSI System Config API</p>
<p> <br/> - Globus GSI System Config API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Defines Defines. Functions for UNIX platforms Functions for UNIX platforms. Functions for Win32 platforms Functions for Win32 platforms. Functions for all platforms Functions for all platforms. Activation Activation. Data Types Data Types.</p><h2>Detailed Description</h2>
<p>Globus GSI System Config API.</p>
<p>This API provides helper functions for detecting installation and environment specific settings applicable to GSI. It also servers as a abstraction layer for OS specific programming details. The public interface for this library consists of the GLOBUS_GSI_SYSCONFIG_* macros that point at the resolve to platform specific functions. <b>You should never use the platform specific functions directly.</b>.</p>

<p>Any program that uses Globus GSI System Config functions must include the <b>globus_gsi_system_config.h</b> header.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_sysconfig from the source code.</p>
