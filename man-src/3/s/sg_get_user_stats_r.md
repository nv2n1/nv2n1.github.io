---
title: "sg_get_user_stats_r(3)"
name: "sg_get_user_stats_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_user_stats_r/"
description: "sg_get_user_stats, sg_get_user_stats_r, sg_free_user_stats – get the current logged in users"
---

<p>sg_get_user_stats, sg_get_user_stats_r, sg_free_user_stats – get the current logged in users</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_user_stats *sg_get_user_stats
(size_t *entries);
sg_user_stats *sg_get_user_stats_r
(size_t *entries);
sg_error sg_free_user_stats
(sg_user_stats *data);</code></pre><h2>DESCRIPTION</h2>
<p>The user statistics module delivers some information about logged on users. Each logon is treated separately. Both statistic get functions, <b>sg_get_user_stats</b>() and <b>sg_get_user_stats_r</b>(), return a vector of sg_user_stats with entries elements.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_user_stats</td> <td style="border-right-style: solid;">sg_user_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_user_stats_r</td> <td style="border-right-style: solid;">sg_user_stats *</td> <td>caller</td> </tr>
</table>
<p>The sg_user_stats vector received from <b>sg_get_user_stats_r</b>() must be freed using <b>sg_free_user_stats</b>() when not needed any more. The caller is responsible for doing it.</p> <h2>RETURN VALUES</h2>
<p>The structure returned is of type sg_user_stats.</p>

<pre>typedef struct {
        char *login_name;
        char *record_id;
        size_t record_id_size;
        char *device;
        char *hostname;
        pid_t pid;
        time_t login_time;
        time_t systime;
} sg_user_stats;
    </pre>
<dl> 
<dt>login_name</dt> 
<dd>The username which was used to log in</dd> 
<dt>record_id</dt> 
<dd>Record identifier of host database containing login information (not necessarily 0-terminated)</dd> 
<dt>record_id_size</dt> 
<dd>Size of the record identifier</dd> 
<dt>device</dt> 
<dd>Device name (eg. &quot;pts/0&quot;) of the tty assigned to the login session</dd> 
<dt>hostname</dt> 
<dd>(remote) Hostname from where the user is logged on, eg. &quot;infoterm7.some.kind.of.domain.local&quot;, &quot;localhost&quot;, &quot;10.42.17.4&quot; or &quot;:0.0&quot; (in case it's a local logon via new xterm)</dd> 
<dt>pid</dt> 
<dd>Process identifier of the process which made the entry to the logged on users database</dd> 
<dt>login_time</dt> 
<dd>Timestamp (time in seconds since epoch) when the user logged on</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
