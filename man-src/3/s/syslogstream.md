---
title: "syslogstream(3)"
name: "syslogstream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syslogstream/"
description: "FBB::SyslogStream – An output stream inserting syslog messages"
---

<p>FBB::SyslogStream – An output stream inserting syslog messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/syslogstream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::SyslogStream</b> objects may be used as a <i>std::ostream</i> to write syslog messages using stream facilities.</p>
<p>Multiple separate insertions can be used to create a single syslog message: the message is only sent to the syslog daemon after receiving a <i>flush</i> command (e.g., after inserting <i>std::flush</i> or <i>std::endl</i>). Non-printable characters (like <i>’\n’</i>) show up in the syslog message as octal values, preceded by <i>#</i> (e.g., <i>#012</i> for <i>’\n’</i>). The newline normally inserted by <i>std::endl</i> is ignored: <b>SyslogStream</b> objects interpret <i>std::endl</i> like <i>std::flush</i>.</p>
<p>One series of insertions may contain multiple <i>std::endl</i> or <i>std::flush</i> manipulators. At each of these manipulators a new message is sent to the syslog daemon, containing all info that has so far been buffered. After sending a message to the syslog daemon, the <b>SyslogStream</b>’s internal buffer is cleared.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::ostream</b></p> <h2>ENUMERATIONS</h2>
<p>The following enumerations are defined in the namespace <b>FBB</b>:</p>
<p><b>Priority</b>:</p>
<p>The values of this enumeration match the corresponding priority <i>LOG_xxx</i> values used with <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3):</p>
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
<dd><b>DEBUG</b>: <br/> debug-level message; The <i>setMask</i> member (see below) can be used to select which type of messages will actually be processed by the syslog daemon.</dd>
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
<p>The values of this enumeration match the corresponding facility <i>LOG_xxx</i> values used with <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3):</p>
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
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>SyslogStream(string const &amp;ident = &quot;&quot;,</b> <b>FBB::Priority priority = FBB::NOTICE,</b> <b>FBB::Facility facility = FBB::USER,</b> <b>int option = 0)</b>: <br/> This constructor initializes a <b>SyslogStream</b> object. The <i>ident</i> parameter is usually the name of the program. Its content are prepended to syslog messages.</dd> 
 
<dd>The <i>priority</i> parameter determines the default importance of the message sent to the syslog daemon. By default messages are sent to the syslog daemon with priority <b>FBB::NOTICE</b>. Syslog messages may be given different priority by inserting a <b>SyslogStream</b> manipulator (see below). The priority set at construction time may also be modified using the <i>setPriority</i> and <i>setDefaultPriority</i> members.</dd> 
 
<dd>Which messages actually appear in log facilities is not determined by the messages’ priorities, but by syslog’s <i>log mask</i>. The log mask can be set by the static member <i>setMask</i> (see below).</dd> 
 
<dd>The <i>facility</i> parameter determines the type of program doing the logging. By default <b>FBB::USER</b> is used.</dd> 
 
<dd>The <i>option</i> parameter may be used to specify various options (use the binary `<i>bitor</i>’ (`<i>|</i>’) operator to combine options):</dd> 
 
<dd><b>LOG_CONS</b>: write directly to system console if there is an error while sending to system logger <br/> <b>LOG_NDELAY</b>: open the connection immediately (normally, the con- nection is opened when the first message is logged) <br/> <b>LOG_PERROR</b>: print to stderr as well <br/> <b>LOG__PID</b>: include PID with each message  </dd> 
 
<dd>By default no options are used.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::ostream</b> are available, as <b>FBB::SyslogStream</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>void close()</b>: <br/> If the <b>SyslogStream</b>’s internal buffer is not empty it is flushed to the syslog daemon. Thereafer <b><a href="/docs/linux/man/3-closelog/">closelog</a></b>(3) is called.</dd> 
<dt>o</dt> 
<dd><b>Priority defaultPriority() const</b>: <br/> Returns the current default priority. I.e., the priority that will be used for the messages after inserting <i>endl</i> or <i>flush</i>.</dd> 
<dt>o</dt> 
<dd><b>void open(string const &amp;ident,</b> <b>FBB::Priority priority = FBB::NOTICE,</b> <b>FBB::Facility facility = FBB::USER,</b> <b>int option = 0)</b>: <br/> Redefines the current identifier, priority, facility and options that are used when sending messages to the syslog daemon. If the <b>SyslogStream</b>’s internal buffer is not empty it is first flushed to the syslog daemon using the identifier, priority and options that were active just before calling <i>open</i>.</dd> 
<dt>o</dt> 
<dd><b>Priority priority() const</b>: <br/> Returns the next priority. I.e., the priority that will be used for the next message that is sent to the syslog daemon.</dd> 
<dt>o</dt> 
<dd><b>Priority setDefaultPriority(Priority priority)</b>: <br/> Changes the default priority of the next message that is sent to the syslog daemon after inserting <i>std::eoln</i> or <i>std::flush</i>. The previously active default priority is returned.</dd> 
<dt>o</dt> 
<dd><b>Priority setPriority(Priority priority)</b>: <br/> Changes the priority for the next message that is sent to the syslog daemon after inserting <i>std::eoln</i> or <i>std::flush</i>. Subsequent messages will again use the default priority. The previously active priority setting is returned.  </dd>
</dl> <h2>STATIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Priority setMask(Priority priority, PriorityMask upTo)</b>: <br/> Syslog messages of (if <i>upTo</i> equals <i>SINGLE</i>) or up to (if <i>upTo</i> equals <i>UPTO</i>) the indicated priority are processed by the syslog daemon.</dd> 
<dt>o</dt> 
<dd><b>Priority setMask(Priority priority, Priority ...priorities)</b>: <br/> Syslog messages of the priorities passed to <i>setMask</i> are processed by the syslog daemon. At least one priority must be specified.</dd> 
<dt>o</dt> 
<dd><b>Facility stoF(std::string const &amp;name, Facility facility = USER)</b>: <br/> Returns the facility matching the name of the facility provided by <i>name</i>. Facility matching is performed case insensitively. E.g., if <i>name</i> contains <i>daemon</i>, facility <i>FBB::DAEMON</i> is returned. If <i>name</i> does not match any facility name then the value of this function’s second argument is returned. The function’s name (<i>stoF</i>) was used in analogy of the various <i>sto...</i> conversion functions that were made available by the <b>C++11</b> standard.</dd> 
<dt>o</dt> 
<dd><b>Priority stoP(std::string const &amp;name, Priority priority = NOTICE)</b>: <br/> Returns the priority matching the name of the priority provided by <i>name</i>. Priority matching is performed case insensitively. E.g., if <i>name</i> contains <i>emerg</i>, priority <i>FBB::EMERG</i> is returned. If <i>name</i> does not match any priority name then the value of this function’s second argument is returned. The function’s name (<i>stoP</i>) was used in analogy of the various <i>sto...</i> conversion functions that were made available by the <b>C++11</b> standard.  </dd>
</dl> <h2>MANIPULATORS</h2>
<p>The following set of manipulators are all defined as (static) members. They may be inserted into an <b>FBB::SyslogStream</b> object. Except for the last manipulator (<i>strerrno</i>), they have the following characteristics in common:</p>
<dl> 
<dt>o</dt> 
<dd>They change the priority of the messages that are subsequently inserted by the <b>FBB::SyslogStream</b> object, thus acting like a separate <i>setPriority</i> call.</dd> 
<dt>o</dt> 
<dd>When inserting multiple manipulators before the inserted message is flushed (e.g., using the <i>std::flush</i> or the <i>std::endl</i> manipulators) the last inserted <b>FBB::SyslogStream</b> manipulator will be used.</dd> 
<dt>o</dt> 
<dd>If the manipulators are not inserted into an <b>FBB::SyslogStream</b> object (but in another <i>std::ostream</i> type of object) then they perform no action.  </dd>
</dl>
<p>Here are the available manipulators:</p>
<dl> 
<dt>o</dt> 
<dd><b>SyslogStream::alert</b>: <br/> Messages are inserted with priority <b>FBB::ALERT</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::crit</b>: <br/> Message are inserted with priority <b>FBB::CRIT</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::debug</b>: <br/> Messages are inserted with priority <b>FBB::DEBUG</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::emerg</b>: <br/> Messages are inserted with priority <b>FBB::EMERG</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::err</b>: <br/> Messages are inserted with priority <b>FBB::ERR</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::info</b>: <br/> Messages are inserted with priority <b>FBB::INFO</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::notice</b>: <br/> Messages are inserted with priority <b>FBB::NOTICE</b>.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::strerrno</b>: <br/> This manipulator inserts the textual interpretation of <i>std::errno</i>’s current value into a <i>std::ostream</i>. Note that, different from the other manipulators, the object into which this manipulator is inserted does not have to be a <b>FBB::SyslogStream</b> object.</dd> 
<dt>o</dt> 
<dd><b>SyslogStream::warning</b>: <br/> Messages are inserted with priority <b>FBB::WARNING</b>.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;bobcat/syslogstream&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    SyslogStream sls(argv[0]);
    sls &lt;&lt; SyslogStream::debug &lt;&lt; &quot;Hello world&quot; &lt;&lt; flush &lt;&lt;
           SyslogStream::strerrno &lt;&lt; endl;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/syslogstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-closelog/">closelog</a></b>(3), <b><a href="/docs/linux/man/3-log/">log</a></b>(3bobcat), <b><a href="/docs/linux/man/3-openlog/">openlog</a></b>(3), <b><a href="/docs/linux/man/8-rsyslogd/">rsyslogd</a></b>(8), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>syslogbuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
