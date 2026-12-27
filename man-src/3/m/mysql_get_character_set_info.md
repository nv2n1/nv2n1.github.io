---
title: "mysql_get_character_set_info(3)"
name: "mysql_get_character_set_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_character_set_info/"
description: "mysql_get_character_set_info – Returns information about the current default character set for the specified connection."
---

<h3>Name</h3>
<p>mysql_get_character_set_info - returns character set information</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_get_character_set_info(MYSQL * mysql,
                                  MY_CHARSET_INFO * charset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns information about the current default character set for the specified connection.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>charset - a pointer to a MY_CHARSET_INFO structure, in which the information will be copied.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>A complete list of supported character sets in the client library is listed in the function description for <b>mysql_set_character_set(3)</b>.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_get_infov(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_set_character_set(3)</b></dd>
</dl>
