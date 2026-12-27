---
title: "mysql_session_track_get_next(3)"
name: "mysql_session_track_get_next"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_session_track_get_next/"
description: "mysql_session_track_get_next() retrieves the session status change information received from the server after a successful call to mysql_session_track_get_first(3)."
---

<h3>Name</h3>
<p>mysql_session_track_get_next - Retrieves the next session status change information</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_session_track_get_next(MYSQL * mysql,
                                 <b>enum</b> enum_session_state_type type,
                                 const char **data,
                                 size_t *length );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>mysql_session_track_get_next() retrieves the session status change information received from the server after a successful call to <b>mysql_session_track_get_first(3)</b>.</p>
<p>mysql_session_track_get_next() needs to be called repeatedly until a non zero return value indicates end of data.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected bys <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>type - type of information. Valid values are</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>SESSION_TRACK_SYSTEM_VARIABLES</dd> 
<dt>•</dt> 
<dd>SESSION_TRACK_SCHEMA</dd> 
<dt>•</dt> 
<dd>SESSION_TRACK_STATE_CHANGE</dd> 
<dt>•</dt> 
<dd>SESSION_TRACK_GTIDS (unsupported)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>data - pointer to data, which must be declared as const char *</dd> 
<dt>•</dt> 
<dd>length - pointer to a size_t variable, which will contain the length of data</dd>
</dl> <h3>Return value</h3>
<p>Zero for success, nonzero if an error occurred.</p> <h3>History</h3>
<p>mysql_session_track_get_next() was added in Connector/C 3.0 and MariaDB Server 10.2.</p> <h3>See also</h3>
<p><b>mysql_session_track_get_first(3)</b></p>
