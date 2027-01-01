---
title: "log4c_todo(3)"
name: "log4c_todo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_todo/"
description: "todo – Todo List"
---

<p>todo – Todo List</p>

<dl> 
<dt><b>File </b><b>appender.h</b><b> </b></dt> 
 
 
<dd>the appender interface needs a better configuration system depending on the layout type. The udata field is a just a trick.  </dd> 
<dt><b>File </b><b>layout.h</b><b> </b></dt> 
 
 
<dd>the layout interface needs a better configuration system depending on the layout type. The udata field is a just a trick.  </dd>
</dl>
<p>a pattern layout would be welcomed !!</p>

<dl> 
<dt><b>Global </b><b>log4c_category_get_chainedpriority</b><b> (const </b><b>log4c_category_t</b><b> *a_category)</b></dt> 
 
 
<dd>the <b>log4c_category_t</b> is designed so that this method executes as quickly as possible. It could even be faster if the set priority was propagated through the children hierarchy of a category.  </dd> 
<dt><b>Global </b><b>log4c_category_set_appender</b><b> (</b><b>log4c_category_t</b><b> *a_category, struct __log4c_appender *a_appender)</b></dt> 
 
 
<dd>need multiple appenders per category  </dd> 
<dt><b>Struct </b><b>log4c_location_info_t</b><b> </b></dt> 
 
 
<dd>this is not used  </dd> 
<dt><b>Global </b><b>log4c_logging_event_new</b><b> (const char *a_category, int a_priority, const char *a_message)</b></dt> 
 
 
<dd>need to handle multi-threading (NDC)  </dd>
</dl>
