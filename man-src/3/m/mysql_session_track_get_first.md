---
title: "mysql_session_track_get_first(3)"
name: "mysql_session_track_get_first"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_session_track_get_first/"
description: "mysql_session_track_get_first() retrieves the first session status change information received from the server."
---

<h3>Name</h3>
<p>mysql_session_track_get_first - retrieves first session status change information</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_session_track_get_first(MYSQL * mysql,
                                  <b>enum</b> enum_session_state_type type,
                                  const char **data,
                                  size_t *length );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>mysql_session_track_get_first() retrieves the first session status change information received from the server.</p>
<p>Depending on the specified type the read only data pointer will contain the following information: * SESSION_TRACK_SCHEMA: The name of the default schema (database) * SESSION_TRACK_SYSTEM_VARIABLES: If a session system variable is changed, the first call contains the name of the changed system variable, the second call contains the new value. Both name and value are represented as strings. * SESSION_TRACK_STATE_CHANGE: shows whether the session status has changed. The value is changed as string “1” (changed) or “0” (unchanged).</p>
<p>Further data needs to be obtained by calling <b>mysql_session_track_get_next(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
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
</dl> <h3>Returns</h3>
<p>Zero for success, nonzero if no session tracking information is available.</p> <h3>History</h3>
<p>mysql_session_track_get_first() was added in Connector/C 3.0 and MariaDB Server 10.2.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_session_track_get_next(3)</b></dd>
</dl>
