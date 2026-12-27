---
title: "mysql_set_server_option(3)"
name: "mysql_set_server_option"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_set_server_option/"
description: "mysql_set_server_option – Sets server option."
---

<h3>Name</h3>
<p>mysql_set_server_option - Sets server option</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_set_server_option(MYSQL * mysql,
                            <b>enum</b> enum_mysql_set_option);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Sets server option.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>enum_mysql_set_option - server option (see below) Server option, which can be one of the following values:</dd>
</dl>

<table> <tr style="border-bottom-style: solid;"> <td>Option</td> <td>Description</td> </tr> <tr> <td>MYSQL_OPTION_MULTI_STATEMENTS_OFF</td> <td>Disables multi statement support</td> </tr> <tr> <td>MYSQL_OPTION_MULTI_STATEMENTS_ON</td> <td>Enable multi statement support</td> </tr>
</table> <h3>Return value</h3>
<p>Returns zero on success, non-zero on failure.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b></dd>
</dl>
