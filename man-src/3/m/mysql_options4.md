---
title: "mysql_options4(3)"
name: "mysql_options4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_options4/"
description: "mysql_options4 – Used to set extra connect options and affect behavior for a connection."
---

<h3>Name</h3>
<p>mysql_options4 - Used to set extra connect options and affect behavior of a connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_options4(MYSQL * mysql,
                  <b>enum</b> mysql_option,
                  const void * arg1,
                  const void * arg2);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Used to set extra connect options and affect behavior for a connection. This function may be called multiple times to set several options. mysql_options() should be called after <b>mysql_init(3)</b>.</p> <h3>Notes</h3>
<p>This function is deprecated, new implementations should use <b>mysql_optionsv(3)</b> api function instead.</p> <h3>Options</h3>
<p>An overview of the possible options can be found in the description of the <b>mysql_optionsv(3)</b> API function.</p> <h3>See Also</h3>
<p><i></i><b><i>mysql_init(3)</i></b><i> </i><b>mysql_optionsv(3)</b> *<b>mysql_real_connect(3)</b></p>
