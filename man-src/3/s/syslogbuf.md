---
title: "syslogbuf(3)"
name: "syslogbuf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syslogbuf/"
description: "FBB::SyslogBuf – A streambuf object inserting syslog messages"
---

<p>FBB::SyslogBuf – A streambuf object inserting syslog messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/syslogbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Addresses of <b>FBB::SyslogBuf</b> objects can be passed as <b>std::streambuf</b> addresses to <i>std::ostream</i> objects to write messages to the syslog daemon using stream facilities.</p>
<p>Multiple separate insertions can be used to create a single syslog message: the message is only sent to the syslog daemon after receiving a <i>flush</i> command (e.g., after inserting <i>std::flush</i> or <i>std::endl</i>). Non-printable characters (like <i>’\n’</i>) show up in the syslog message as octal values, preceded by <i>#</i> (e.g., <i>#012</i> for <i>’\n’</i>). The newline normally inserted by <i>std::endl</i> is ignored: <b>SyslogStream</b> objects interpret <i>std::endl</i> like <i>std::flush</i>.</p>
<p>One series of insertions may contain multiple <i>std::endl</i> or <i>std::flush</i> manipulators. At each of these manipulators a new message is sent to the syslog daemon, containing all info that has so far been buffered. After sending a message to the syslog daemon, the <b>SyslogStream</b>’s internal buffer is cleared.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>FBB::EoiBuf</i> and thus from <i>std::streambuf</i></p> <h2>ENUMERATIONS</h2>
<p>The following enumerations are defined in the namespace <b>FBB</b>:</p>
<p><b>Priority</b>:</p>
<p>The values of this enumeration match the corresponding priority <b>LOG_xxx</b> values used with <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3):</p>
<dl> 
<dt>o</dt> 
<dd><b>EMERG</b>: <br/> system is unusable;</dd> 
<dt>o</dt> 
<dd><b>ALERT</b>: <br/> action must be taken immediately;</dd> 
<dt>o</dt> 
<dd><b>CRIT</b>: <br/> critical conditions;</dd> 
<dt>o</dt> 
<dd><b>ERR</b>: <br/> error conditions;</dd> 
<dt>o</dt> 
<dd><b>WARNING</b>: <br/> warning conditions;</dd> 
<dt>o</dt> 
<dd><b>NOTICE</b>: <br/> normal, but significant, condition;</dd> 
<dt>o</dt> 
<dd><b>INFO</b>: <br/> informational message;</dd> 
<dt>o</dt> 
<dd><b>DEBUG</b>: <br/> debug-level message;  </dd>
</dl>
<p><b>PriorityType</b>:</p>
<p>This enumeration has two values fine-tuning the type of messages that are actually processed by the syslog daemon:</p>
<dl> 
<dt>o</dt> 
<dd><b>SINGLE</b>: <br/> Only messages of the priority specified at the <i>setMask</i> call are processed by the syslog daemon;</dd> 
<dt>o</dt> 
<dd><b>UPTO</b>: <br/> Messages of priority <i>EMERG</i> up to the the priority specified at the <i>setMask</i> call are processed by the syslog daemon; By default, the syslog daemon processes all messages it receives.</dd>
</dl>
<p><b>Facility</b>:</p>
<p>The values of this enumeration match the corresponding facility <b>LOG_xxx</b> values used with <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3):</p>
<dl> 
<dt>o</dt> 
<dd><b>AUTHPRIV</b>: <br/> security/authorization messages (private)</dd> 
<dt>o</dt> 
<dd><b>CRON</b>: <br/> clock daemon (<i>cron</i> and <i>at</i>)</dd> 
<dt>o</dt> 
<dd><b>DAEMON</b>: <br/> other system daemons</dd> 
<dt>o</dt> 
<dd><b>KERN</b>: <br/> kernel messages</dd> 
<dt>o</dt> 
<dd><b>LOCAL0</b>: <br/> reserved for local use. <b>LOCAL1</b> through <b>LOCAL7</b> are available as well.</dd> 
<dt>o</dt> 
<dd><b>LPR</b>: <br/> line printer subsystem</dd> 
<dt>o</dt> 
<dd><b>MAIL</b>: <br/> mail subsystem</dd> 
<dt>o</dt> 
<dd><b>NEWS</b>: <br/> <i>USENET</i> news subsystem</dd> 
<dt>o</dt> 
<dd><b>SYSLOGBUF</b>: <br/> messages generated internally by <i>syslogbufd</i></dd> 
<dt>o</dt> 
<dd><b>USER</b>: <br/> generic user-level messages</dd> 
<dt>o</dt> 
<dd><b>UUCP</b>: <br/> UUCP subsystem  </dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>SyslogBuf(string const &amp;ident = &quot;&quot;,</b> <b>FBB::Priority priority = FBB::NOTICE,</b> <b>FBB::Facility facility = FBB::USER,</b> <b>int option = 0)</b>: <br/> The <i>ident</i> parameter is usually the name of the program. Its content are prepended to syslog messages.</dd> 
 
<dd>The <i>priority</i> parameter determines the default importance of the message sent to the syslog daemon. By default messages are sent to the syslog daemon with priority <b>FBB::NOTICE</b>. Syslog messages may be given different priority by inserting a <b>SyslogStream</b>(3bobcat) manipulator. The priority set at construction time may also be modified using the <i>setPriority</i> and <i>setDefaultPriority</i> members.</dd> 
 
<dd>Which messages actually appear in log facilities is not determined by the messages’ priorities, but by syslog’s <i>log mask</i>. The log mask can be set by the static member <i>setMask</i> (see below).</dd> 
 
<dd>The <i>facility</i> parameter determines the type of program doing the logging. By default <b>FBB::USER</b> is used.</dd> 
 
<dd>The <i>option</i> parameter may be used to specify various options (use the binary `<i>bitor</i>’ (`<i>|</i>’) operator to combine options):</dd> 
 
<dd><b>LOG_CONS</b>: write directly to system console if there is an error while sending to system logger <br/> <b>LOG_NDELAY</b>: open the connection immediately (normally, the con- nection is opened when the first message is logged) <br/> <b>LOG_PERROR</b>: print to stderr as well <br/> <b>LOG__PID</b>: include PID with each message  </dd> 
 
<dd>By default no options are used.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::SyslogBuf</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>Priority defaultPriority() const</b>: <br/> Returns the current default priority. I.e., the priority that will be used for the messages after inserting <i>endl</i> or <i>flush</i>.</dd> 
<dt>o</dt> 
<dd><b>void eoi()</b>: <br/> If the <b>SyslogStream</b>’s internal buffer is not empty it is flushed to the syslog daemon. Thereafer <b><a href="/docs/linux/man/3-closelog/">closelog</a></b>(3) is called. Instead of using this member the <i>eoi</i> manipulator can also be used.</dd> 
<dt>o</dt> 
<dd><b>Priority priority() const</b>: <br/> Returns the next priority. I.e., the priority that will be used for the next message that is sent to the syslog daemon.</dd> 
<dt>o</dt> 
<dd><b>void reset(string const &amp;ident,</b> <b>FBB::Priority priority = FBB::NOTICE,</b> <b>FBB::Facility facility = FBB::USER,</b> <b>int option = 0)</b>: <br/> Redefines the current identifier, priority, facility and options that are used when sending messages to the syslog daemon. If the <b>SyslogStream</b>’s internal buffer is not empty it is first flushed to the syslog daemon using the identifier, priority and options that were active just before calling <i>open</i>.</dd> 
<dt>o</dt> 
<dd><b>Priority setDefaultPriority(Priority priority)</b>: <br/> Changes the default priority of the next message that is sent to the syslog daemon after inserting <i>std::eoln</i> or <i>std::flush</i>. The previously active default priority is returned.</dd> 
<dt>o</dt> 
<dd><b>Priority setPriority(Priority priority)</b>: <br/> Changes the priority for the next message that is sent to the syslog daemon after inserting <i>std::eoln</i> or <i>std::flush</i>. Subsequent messages will again use the default priority. The previously active priority setting is returned.  </dd>
</dl> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>FBB::eoi</b>: <br/> The <i>eoi</i> manipulator can be inserted into the <i>ostream</i> instead of calling the <i>SyslogBuf::end</i> member. It performs the same actions as the <i>eoi</i> member. If inserted into a plain <i>std::ostream</i> nothing happens.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See also <b>syslogstream</b>(3bobcat)</p>

<pre>#include &lt;iostream&gt;
#include &lt;bobcat/syslogstream&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    ostream sls(new SyslogBuf(argv[0]));
    sls &lt;&lt; SyslogStream::debug &lt;&lt; &quot;Hello world&quot; &lt;&lt; flush &lt;&lt;
           SyslogStream::strerrno &lt;&lt; endl;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/syslogbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-closelog/">closelog</a></b>(3), <b><a href="/docs/linux/man/3-openlog/">openlog</a></b>(3), <b><a href="/docs/linux/man/8-rsyslogd/">rsyslogd</a></b>(8) <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>syslogstream</b>(3bobcat)</p> <h2>BUGS</h2>
<p>The constructor’s <i>option</i> parameter is an <i>int</i>. Because of this, <i>int</i> values rather than enumeration values are passed to the constructor. It is the responsibility of the programmer to pass defined option values only.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
