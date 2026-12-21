---

title: "logout(3)"
name: "logout"
section: "3"
letter: "l"
url: "/docs/linux/man/3-logout/"
description: "login, logout – write utmp and wtmp entries"
---

<p>login, logout – write utmp and wtmp entries</p> <h2>LIBRARY</h2>
<p>System utilities library (<i>libutil</i>, <i>-lutil</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utmp.h&gt;
void login(const struct utmp *ut);
int logout(const char *ut_line);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>utmp</i> file records who is currently using the system. The <i>wtmp</i> file records all logins and logouts. See <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5).</p>
<p>The function <b>login</b>() takes the supplied <i>struct utmp</i>, <i>ut</i>, and writes it to both the <i>utmp</i> and the <i>wtmp</i> file.</p>
<p>The function <b>logout</b>() clears the entry in the <i>utmp</i> file again.</p> <h3>GNU details</h3>
<p>More precisely, <b>login</b>() takes the argument <i>ut</i> struct, fills the field <i>ut-&gt;ut_type</i> (if there is such a field) with the value <b>USER_PROCESS</b>, and fills the field <i>ut-&gt;ut_pid</i> (if there is such a field) with the process ID of the calling process. Then it tries to fill the field <i>ut-&gt;ut_line</i>. It takes the first of <i>stdin</i>, <i>stdout</i>, <i>stderr</i> that is a terminal, and stores the corresponding pathname minus a possible leading <i>/dev/</i> into this field, and then writes the struct to the <i>utmp</i> file. On the other hand, if no terminal name was found, this field is filled with &quot;???&quot; and the struct is not written to the <i>utmp</i> file. After this, the struct is written to the <i>wtmp</i> file.</p>
<p>The <b>logout</b>() function searches the <i>utmp</i> file for an entry matching the <i>ut_line</i> argument. If a record is found, it is updated by zeroing out the <i>ut_name</i> and <i>ut_host</i> fields, updating the <i>ut_tv</i> timestamp field and setting <i>ut_type</i> (if there is such a field) to <b>DEAD_PROCESS</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>logout</b>() function returns 1 if the entry was successfully written to the database, or 0 if an error occurred.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/utmp</i></dt> 
<dd>user accounting database, configured through <b>_PATH_UTMP</b> in <i>&lt;paths.h&gt;</i></dd> 
<dt><i>/var/log/wtmp</i></dt> 
<dd>user accounting log file, configured through <b>_PATH_WTMP</b> in <i>&lt;paths.h&gt;</i></dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>login (), logout ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent sig:ALRM timer</td> </tr>
</table>
<p>In the above table, <i>utent</i> in <i>race:utent</i> signifies that if any of the functions <b><a href="/docs/linux/man/3-setutent/">setutent</a></b>(3), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), or <b><a href="/docs/linux/man/3-endutent/">endutent</a></b>(3) are used in parallel in different threads of a program, then data races could occur. <b>login</b>() and <b>logout</b>() calls those functions, so we use race:utent to remind users.</p> <h2>VERSIONS</h2>
<p>The member <i>ut_user</i> of <i>struct utmp</i> is called <i>ut_name</i> in BSD. Therefore, <i>ut_name</i> is defined as an alias for <i>ut_user</i> in <i>&lt;utmp.h&gt;</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p>
