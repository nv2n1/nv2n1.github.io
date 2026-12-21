---

title: "fmtmsg(3)"
name: "fmtmsg"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmtmsg/"
description: "fmtmsg – print formatted error messages"
---

<p>fmtmsg – print formatted error messages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fmtmsg.h&gt;
int fmtmsg(long classification, const char *label,
           int severity, const char *text,
           const char *action, const char *tag);</code></pre><h2>DESCRIPTION</h2>
<p>This function displays a message described by its arguments on the device(s) specified in the <i>classification</i> argument. For messages written to <i>stderr</i>, the format depends on the <b>MSGVERB</b> environment variable.</p>
<p>The <i>label</i> argument identifies the source of the message. The string must consist of two colon separated parts where the first part has not more than 10 and the second part not more than 14 characters.</p>
<p>The <i>text</i> argument describes the condition of the error.</p>
<p>The <i>action</i> argument describes possible steps to recover from the error. If it is printed, it is prefixed by &quot;TO FIX: &quot;.</p>
<p>The <i>tag</i> argument is a reference to the online documentation where more information can be found. It should contain the <i>label</i> value and a unique identification number.</p> <h3>Dummy arguments</h3>
<p>Each of the arguments can have a dummy value. The dummy classification value <b>MM_NULLMC</b> (0L) does not specify any output, so nothing is printed. The dummy severity value <b>NO_SEV</b> (0) says that no severity is supplied. The values <b>MM_NULLLBL</b>, <b>MM_NULLTXT</b>, <b>MM_NULLACT</b>, <b>MM_NULLTAG</b> are synonyms for <i>((char *) 0)</i>, the empty string, and <b>MM_NULLSEV</b> is a synonym for <b>NO_SEV</b>.</p> <h3>The classification argument</h3>
<p>The <i>classification</i> argument is the sum of values describing 4 types of information.</p>
<p>The first value defines the output channel.</p>
<dl> 
<dt><b>MM_PRINT</b></dt> 
<dd>Output to <i>stderr</i>.</dd> 
<dt><b>MM_CONSOLE</b></dt> 
<dd>Output to the system console.</dd> 
<dt><b>MM_PRINT | MM_CONSOLE</b></dt> 
<dd>Output to both.</dd>
</dl>
<p>The second value is the source of the error:</p>
<dl> 
<dt><b>MM_HARD</b></dt> 
<dd>A hardware error occurred.</dd> 
<dt><b>MM_FIRM</b></dt> 
<dd>A firmware error occurred.</dd> 
<dt><b>MM_SOFT</b></dt> 
<dd>A software error occurred.</dd>
</dl>
<p>The third value encodes the detector of the problem:</p>
<dl> 
<dt><b>MM_APPL</b></dt> 
<dd>It is detected by an application.</dd> 
<dt><b>MM_UTIL</b></dt> 
<dd>It is detected by a utility.</dd> 
<dt><b>MM_OPSYS</b></dt> 
<dd>It is detected by the operating system.</dd>
</dl>
<p>The fourth value shows the severity of the incident:</p>
<dl> 
<dt><b>MM_RECOVER</b></dt> 
<dd>It is a recoverable error.</dd> 
<dt><b>MM_NRECOV</b></dt> 
<dd>It is a nonrecoverable error.</dd>
</dl> <h3>The severity argument</h3>
<p>The <i>severity</i> argument can take one of the following values:</p>
<dl> 
<dt><b>MM_NOSEV</b></dt> 
<dd>No severity is printed.</dd> 
<dt><b>MM_HALT</b></dt> 
<dd>This value is printed as HALT.</dd> 
<dt><b>MM_ERROR</b></dt> 
<dd>This value is printed as ERROR.</dd> 
<dt><b>MM_WARNING</b></dt> 
<dd>This value is printed as WARNING.</dd> 
<dt><b>MM_INFO</b></dt> 
<dd>This value is printed as INFO.</dd>
</dl>
<p>The numeric values are between 0 and 4. Using <b><a href="/docs/linux/man/3-addseverity/">addseverity</a></b>(3) or the environment variable <b>SEV_LEVEL</b> you can add more levels and strings to print.</p> <h2>RETURN VALUE</h2>
<p>The function can return 4 values:</p>
<dl> 
<dt><b>MM_OK</b></dt> 
<dd>Everything went smooth.</dd> 
<dt><b>MM_NOTOK</b></dt> 
<dd>Complete failure.</dd> 
<dt><b>MM_NOMSG</b></dt> 
<dd>Error writing to <i>stderr</i>.</dd> 
<dt><b>MM_NOCON</b></dt> 
<dd>Error writing to the console.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>MSGVERB</b> (&quot;message verbosity&quot;) can be used to suppress parts of the output to <i>stderr</i>. (It does not influence output to the console.) When this variable is defined, is non-NULL, and is a colon-separated list of valid keywords, then only the parts of the message corresponding to these keywords is printed. Valid keywords are &quot;label&quot;, &quot;severity&quot;, &quot;text&quot;, &quot;action&quot;, and &quot;tag&quot;.</p>
<p>The environment variable <b>SEV_LEVEL</b> can be used to introduce new severity levels. By default, only the five severity levels described above are available. Any other numeric value would make <b>fmtmsg</b>() print nothing. If the user puts <b>SEV_LEVEL</b> with a format like</p>

<p>SEV_LEVEL=[description[:description[:...]]]</p>
<p>in the environment of the process before the first call to <b>fmtmsg</b>(), where each description is of the form</p>

<p>severity-keyword,level,printstring</p>
<p>then <b>fmtmsg</b>() will also accept the indicated values for the level (in addition to the standard levels 0–4), and use the indicated printstring when such a level occurs.</p>
<p>The severity-keyword part is not used by <b>fmtmsg</b>() but it has to be present. The level part is a string representation of a number. The numeric value must be a number greater than 4. This value must be used in the severity argument of <b>fmtmsg</b>() to select this class. It is not possible to overwrite any of the predefined classes. The printstring is the string printed when a message of this class is processed by <b>fmtmsg</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fmtmsg ()</td> <td>Thread safety</td> <td>glibc &gt;= 2.16: MT-Safe; glibc &lt; 2.16: MT-Unsafe</td> </tr>
</table>
<p>Before glibc 2.16, the <b>fmtmsg</b>() function uses a static variable that is not protected, so it is not thread-safe.</p>
<p>Since glibc 2.16, the <b>fmtmsg</b>() function uses a lock to protect the static variable, so it is thread-safe.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>fmtmsg</b>()</dt> 
 
<dt><b>MSGVERB</b></dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>fmtmsg</b>()</dt> 
<dd>System V. POSIX.1-2001 and POSIX.1-2008. glibc 2.1.</dd> 
<dt><b>MSGVERB</b></dt> 
<dd>System V. POSIX.1-2001 and POSIX.1-2008.</dd> 
<dt><b>SEV_LEVEL</b></dt> 
<dd>System V.</dd>
</dl>
<p>System V and UnixWare man pages tell us that these functions have been replaced by &quot;pfmt() and addsev()&quot; or by &quot;pfmt(), vpfmt(), lfmt(), and vlfmt()&quot;, and will be removed later.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;fmtmsg.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    long c = MM_PRINT | MM_SOFT | MM_OPSYS | MM_RECOVER;
    int err;
    err = fmtmsg(c, &quot;util-linux:mount&quot;, MM_ERROR,
                 &quot;unknown mount option&quot;, &quot;See mount(8).&quot;,
                 &quot;util-linux:mount:017&quot;);
    switch (err) {
    case MM_OK:
        break;
    case MM_NOTOK:
        printf(&quot;Nothing printed\n&quot;);
        break;
    case MM_NOMSG:
        printf(&quot;Nothing printed to stderr\n&quot;);
        break;
    case MM_NOCON:
        printf(&quot;No console output\n&quot;);
        break;
    default:
        printf(&quot;Unknown error from fmtmsg()\n&quot;);
    }
    exit(EXIT_SUCCESS);
}
</pre>
<p>The output should be:</p>

<pre>util-linux:mount: ERROR: unknown mount option
TO FIX: See mount(8).  util-linux:mount:017
</pre><p>and after</p>

<pre>MSGVERB=text:action; export MSGVERB
</pre><p>the output becomes:</p>

<pre>unknown mount option
TO FIX: See mount(8).
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-addseverity/">addseverity</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3)</p>
