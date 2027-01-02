---
title: "PX_set_parameter(3)"
name: "px_set_parameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_set_parameter/"
description: "PX_set_parameter – Sets various parameters"
---

<p>PX_set_parameter – Sets various parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_set_parameter(pxdoc_t *pxdoc, const char *name, const char *value)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the parameter <b>name</b> to the value <b>value</b>. This function must be used for all values of type string. float-values can be set with PX_set_value(3). <b>name</b> may be one of the following.</p>
<dl> 
<dt>tablename</dt> 
<dd>The name of the table as it will be stored in the datbase header.  </dd> 
<dt>password</dt> 
<dd>Set the password for writing an encrypted database. It must be set before writing the first record. There is no need to set the password for reading a database.  </dd> 
<dt>warning</dt> 
<dd>Turn on/off warnings. Warnings are turned on by default.  </dd> 
<dt>targetencoding</dt> 
<dd>The encoding for the output. Data which is being read with one of the PX_get_data_xxx(3) functions will return string data in the targetencoding.  </dd> 
<dt>inputencoding</dt> 
<dd>The econding of the input data which is to be stored into the database.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_parameter(3)</b>, <b>PX_set_value(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
