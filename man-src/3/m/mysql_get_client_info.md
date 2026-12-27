---
title: "mysql_get_client_info(3)"
name: "mysql_get_client_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_client_info/"
description: "mysql_get_client_info – Returns a string representing the client library version"
---

<h3>Name</h3>
<p>mysql_get_client_info - returns client library version as string representation</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_get_client_info(void );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a string representing the client library version</p> <h3>Notes</h3>
<p>To obtain the numeric value of the client library version use <b>mysql_get_client_version(3)</b>.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_client_version(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_get_host_info(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_get_proto_info(3)</b></dd>
</dl>
