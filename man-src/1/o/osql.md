---

title: "osql(1)"
name: "osql"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osql/"
description: "osql – utility to test FreeTDS connections and queries"
---

<p><code>osql</code> – utility to test FreeTDS connections and queries</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>osql</code></td> <td><code>-S</code> <var>dsn</var> <code>-U</code> <var>username</var> <code>-P</code> <var>password</var> [<code>-I</code> ini_directory]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>osql</code> is a diagnostic tool provided as part of FreeTDS. It is a Bourne shell script that checks and reports on your configuration files. If everything checks out OK, it invokes isql.</p>
<p><code>osql</code> works only with the isql that comes with unixODBC.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-S</code> <var>dsn</var></dt> 
<dd>the Data Source Name to which to connect, as known to odbc.ini.</dd> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>database login name.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>database password.</dd> 
<dt><code>-I</code> <var>ini_dir</var></dt> 
<dd>override odbc.ini file location.</dd>
</dl> <h2>EXAMPLE</h2>
<p>If you have an odbc.ini with a section like this:</p> <pre>[myDSN]
servername = myserver
TDS_Version = 5.0</pre> <p>You would invoke <code>osql</code> as:</p>
<p><code>osql -S myDSN</code> [...]</p> <h2>FILES</h2>
<p>odbc.ini freetds.conf</p> <h2>NOTES</h2>
<p>If you can connect with ‘<code>osql -S servername -U user -P passwd</code>’,your FreeTDS ODBC installation is working.</p>
<p><code>osql</code> guesses where unixODBC might look for its odbc.ini by examining the binary. This is not always an effective approach. If it doesn't work, you'll receive a report of candidate strings. Kindly pass along the output to help improve the guessing.</p>
<p>If <code>osql</code> cannot intuit your odbc.ini directory, you can force the issue with the <code>-I</code> option. However, you're then instructing <code>osql</code> what to test, not where unixODBC will eventually look. Your override is therefore only as good as you are. Look carefully at the error output before overriding.</p>
<p>If you have suggestions for ways to make <code>osql</code> more useful as a diagnostic tool, please post them to the FreeTDS mailing list.</p> <h2>HISTORY</h2>
<p><code>osql</code> first appeared in FreeTDS 0.65.</p> <h2>AUTHORS</h2>
<p>The <code>osql</code> utility was written by James K. Lowden.</p>
