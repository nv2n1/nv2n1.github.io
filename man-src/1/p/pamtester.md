---

title: "pamtester(1)"
name: "pamtester"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamtester/"
description: "pamtester – test pluggable authentication module (PAM) facility"
---

<p>pamtester – test pluggable authentication module (PAM) facility</p> <h2>SYNOPSIS</h2>
<pre><code>pamtester [-v] [-I item=value] [-E var=value] service user operation [operation ...]</code></pre><h2>DESCRIPTION</h2>
<p>Test pluggable authentication module (PAM) facility.</p>
<p><i>service</i> is the PAM service name. <i>user</i> is the name of the user account to operate with the PAM facility. The following operations are supported.</p>
<dl> 
<dt>authenticate</dt> 
<dd>Authenticate <i>user</i>. A conversation may subsequently take place to prompt user input to retrieve necessary authentication information.</dd> 
<dt>acct_mgmt</dt> 
<dd>Perform account management on <i>user</i>. A conversation may subsequently take place to prompt user input for necessary authentication information.</dd> 
<dt>open_session</dt> 
<dd>Open a new session for <i>user</i>.</dd> 
<dt>close_session</dt> 
<dd>Close the current session for <i>user</i>.</dd> 
<dt>chauthtok</dt> 
<dd>Change the authentication token currently assigned to <i>user</i>. Conversation may subsequently take place to prompt user input for necessary authentication information.</dd>
</dl>
<p>Note that some operations may eventually need additional privileges to fulfill the request depending on the service configuration.</p>
<p>Any operation may also be followed by the option flags that are provided between the pair of parenthesis. Flags are all named and combinable or inversible with bitwise operators; &quot;|&quot; (OR), &quot;&amp;&quot; (AND), &quot;^&quot; (XOR) and &quot;~&quot; (NOT) are accepted.</p>
<dl> 
 
<dd>authenticate(PAM_SILENT | PAM_DISALLOW_NULL_AUTHTOK)</dd>
</dl>
<p>The list of allowed options is shown below:</p>
<dl> 
<dt>-</dt> 
<dd>PAM_SILENT</dd> 
<dt>-</dt> 
<dd>PAM_DISALLOW_NULL_AUTHTOK</dd> 
<dt>-</dt> 
<dd>PAM_ESTABLISH_CRED</dd> 
<dt>-</dt> 
<dd>PAM_REINITIALIZE_CRED</dd> 
<dt>-</dt> 
<dd>PAM_REFRESH_CRED</dd> 
<dt>-</dt> 
<dd>PAM_CHANGE_EXPIRED_AUTHTOK</dd>
</dl>
<p>Additional authentication information such as the name of the remote user, the remote host and the tty can be supplied via <i>-I</i> (<i>--item</i>) option.</p>
<p>The following types of information are supported:</p>
<dl> 
<dt>-</dt> 
<dd>service</dd> 
<dt>-</dt> 
<dd>user</dd> 
<dt>-</dt> 
<dd>prompt</dd> 
<dt>-</dt> 
<dd>tty</dd> 
<dt>-</dt> 
<dd>ruser</dd> 
<dt>-</dt> 
<dd>rhost  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose mode.</dd> 
<dt><b>-I</b> <i>item</i>=<i>value</i>, <b>--item</b> <i>item</i>=<i>value</i></dt> 
<dd>Provide additional information to authentication module.</dd> 
<dt><b>-E</b> <i>var</i>=<i>value</i>, <b>--env</b> <i>var</i>=<i>value</i></dt> 
<dd>Set environment variable <i>var</i> to <i>value</i></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Moriyoshi Koizumi &lt;moriyoshi@users.sourceforge.net&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;pamtester-bugs@lists.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 - 2005 Moriyoshi Koizumi. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-pam/">pam</a></i>(7)</p>
