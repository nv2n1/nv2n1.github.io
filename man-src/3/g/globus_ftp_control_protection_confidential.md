---
title: "globus_ftp_control_protection_confidential(3)"
name: "globus_ftp_control_protection_confidential"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_control_protection_confidential/"
description: "globus_ftp_control_constants – GridFTP Constants"
---

<p>globus_ftp_control_constants – GridFTP Constants</p>
<p> <br/> - Constants.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_FTP_CONTROL_MODULE (&amp;globus_i_ftp_control_module)
Module descriptor.</code></pre><h3>Typedefs</h3><pre><code>typedef enum globus_ftp_control_type_e globus_ftp_control_type_t
GridFTP TYPE values. typedef enum globus_ftp_control_mode_e globus_ftp_control_mode_t
GridFTP MODE values. typedef enum globus_ftp_control_dcau_mode_e globus_ftp_control_dcau_mode_t
GridFTP DCAU values. typedef enum globus_ftp_control_striping_mode_e globus_ftp_control_striping_mode_t
GridFTP Striping Types.</code></pre><h3>Enumerations</h3><p>enum globus_ftp_control_type_e { GLOBUS_FTP_CONTROL_TYPE_NONE, GLOBUS_FTP_CONTROL_TYPE_ASCII = 'A', GLOBUS_FTP_CONTROL_TYPE_EBCDIC = 'E', GLOBUS_FTP_CONTROL_TYPE_IMAGE = 'I', GLOBUS_FTP_CONTROL_TYPE_LOCAL = 'L' } GridFTP TYPE values. enum globus_ftp_control_mode_e { GLOBUS_FTP_CONTROL_MODE_NONE, GLOBUS_FTP_CONTROL_MODE_STREAM = 'S', GLOBUS_FTP_CONTROL_MODE_BLOCK = 'B', GLOBUS_FTP_CONTROL_MODE_EXTENDED_BLOCK = 'E', GLOBUS_FTP_CONTROL_MODE_COMPRESSED = 'C' } GridFTP MODE values. enum globus_ftp_control_dcau_mode_e { GLOBUS_FTP_CONTROL_DCAU_NONE = 'N', GLOBUS_FTP_CONTROL_DCAU_SELF = 'A', GLOBUS_FTP_CONTROL_DCAU_SUBJECT = 'S', GLOBUS_FTP_CONTROL_DCAU_DEFAULT } GridFTP DCAU values. enum globus_ftp_control_striping_mode_e GridFTP Striping Types. enum globus_ftp_control_protection_t { GLOBUS_FTP_CONTROL_PROTECTION_CLEAR = 'C', GLOBUS_FTP_CONTROL_PROTECTION_SAFE = 'S', GLOBUS_FTP_CONTROL_PROTECTION_CONFIDENTIAL = 'E', GLOBUS_FTP_CONTROL_PROTECTION_PRIVATE = 'P' } GridFTP Protection Types.</p><h2>Detailed Description</h2>
<p>Constants.</p>

 <h2>Typedef Documentation</h2> <h3>typedef enum <b>globus_ftp_control_dcau_mode_e</b> <b>globus_ftp_control_dcau_mode_t</b></h3>
<p>GridFTP DCAU values. The enumeration values match the character value of the argument to DCAU.</p> <h3>typedef enum <b>globus_ftp_control_mode_e</b> <b>globus_ftp_control_mode_t</b></h3>
<p>GridFTP MODE values. The enumeration values match the character value of the argument to MODE.</p> <h3>typedef enum <b>globus_ftp_control_striping_mode_e</b> <b>globus_ftp_control_striping_mode_t</b></h3>
<p>GridFTP Striping Types. The enumeration values match the types of striping handled by the GridFTP server.</p> <h3>typedef enum <b>globus_ftp_control_type_e</b> <b>globus_ftp_control_type_t</b></h3>
<p>GridFTP TYPE values. The enumeration values match the character value of the argument to TYPE.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_ftp_control_dcau_mode_e</b></h3>
<p>GridFTP DCAU values. The enumeration values match the character value of the argument to DCAU.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_FTP_CONTROL_DCAU_NONE </i></b></dt> 
<dd>No Authorization</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_DCAU_SELF </i></b></dt> 
<dd>Self Authorization</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_DCAU_SUBJECT </i></b></dt> 
<dd>Subject Authorization</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_DCAU_DEFAULT </i></b></dt> 
<dd>Default Authorization</dd>
</dl> <h3>enum <b>globus_ftp_control_mode_e</b></h3>
<p>GridFTP MODE values. The enumeration values match the character value of the argument to MODE.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_FTP_CONTROL_MODE_NONE </i></b></dt> 
<dd>Undefined MODE</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_MODE_STREAM </i></b></dt> 
<dd>Stream Mode</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_MODE_BLOCK </i></b></dt> 
<dd>Block Mode</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_MODE_EXTENDED_BLOCK </i></b></dt> 
<dd>Extended Block Mode</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_MODE_COMPRESSED </i></b></dt> 
<dd>Compressed Mode</dd>
</dl> <h3>enum <b>globus_ftp_control_protection_t</b></h3>
<p>GridFTP Protection Types. The enumeration values match the types of protection handled by the GridFTP server.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_FTP_CONTROL_PROTECTION_CLEAR </i></b></dt> 
<dd>Clear protection</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_PROTECTION_SAFE </i></b></dt> 
<dd>Safe (integrity) protection</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_PROTECTION_CONFIDENTIAL </i></b></dt> 
<dd>Confidential (encrypted) protection</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_PROTECTION_PRIVATE </i></b></dt> 
<dd>Private (integrity and encrypted) protection</dd>
</dl> <h3>enum <b>globus_ftp_control_striping_mode_e</b></h3>
<p>GridFTP Striping Types. The enumeration values match the types of striping handled by the GridFTP server.</p> <h3>enum <b>globus_ftp_control_type_e</b></h3>
<p>GridFTP TYPE values. The enumeration values match the character value of the argument to TYPE.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_FTP_CONTROL_TYPE_NONE </i></b></dt> 
<dd>Undefined TYPE</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_TYPE_ASCII </i></b></dt> 
<dd>ASCII TYPE</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_TYPE_EBCDIC </i></b></dt> 
<dd>EBCDIC TYPE</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_TYPE_IMAGE </i></b></dt> 
<dd>Image TYPE</dd> 
<dt><b><i>GLOBUS_FTP_CONTROL_TYPE_LOCAL </i></b></dt> 
<dd>Local TYPE</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_control from the source code.</p>
