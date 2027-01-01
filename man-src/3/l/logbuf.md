---
title: "logbuf(3)"
name: "logbuf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-logbuf/"
description: "FBB::LogBuf – std::streambuf handling log messages"
---

<p>FBB::LogBuf – <b>std::streambuf</b> handling log messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/logbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::LogBuf</b> is a class derived from <b>std::streambuf</b> handling log messages. The stream to log to, timestamps and log-levels can be configured both at construction time and beyond. The <b>FBB::LogBuf</b> may be used to initialize a <b>std::ostream</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>ENUMERATIONS</h2>
<p>The enumeration <b>TimeStamps</b> is defined in the namespace <b>FBB</b> to be used when initializing <b>FBB::LogBuf</b> objects. It has the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>NOTIMESTAMPS</b>: <br/> Log-messages will not have timestamps prepended to them.</dd> 
<dt>o</dt> 
<dd><b>TIMESTAMPS</b>: <br/> Log-messages will have timestamps prepended to them.</dd> 
<dt>o</dt> 
<dd><b>UTCTIMESTAMPS</b>: <br/> Log-messages will have timestamps showing the UTC time prepended to them.  </dd>
</dl>
<p>The enumeration <i>Active</i> is used to distinguish between suspending message insertion when a message’s level does not exceed a minimum level and suspending all message insertions (e.g., when suspending inserting messages into <b>FBB::Log</b> objects after calling their <i>off</i> member):</p>
<dl> 
<dt>o</dt> 
<dd><b>OFF</b>: <br/> All insertions into the <i>LogBuf</i> object are suspended;</dd> 
<dt>o</dt> 
<dd><b>NOT_ACTIVE</b>: <br/> Insertions of messages into the <i>LogBuf</i> object are suspended if their levels are less than the a specified minimum (as set by, e.g., <i>Log::setLevel</i>).</dd> 
<dt>o</dt> 
<dd><b>ACTIVE</b>: <br/> Messages are inserted  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>LogBuf(TimeStamps timestamps = TIMESTAMPS,</b> <b>bool active = true,</b> <b>char const *delim = &quot; &quot;)</b>: <br/> This constructor constructs an <b>FBB::LogBuf</b> object writing its log-messages to <b>std::cerr</b>. If the <b>active</b> parameter is initialized to <b>false</b> no messages will be logged until the buffer’s activity is switched on (see <b>setActive()</b> below). The parameter <b>delim</b> is inserted immediately beyond the time stamp. If a delimiter is inappropriate, an empty string or a 0-pointer may be specified. When <b>stamps == FBB::NOTIMESTAMPS</b> <b>delim</b> is ignored. A time stamp consists of the month, the day number of the month and the (local) time of the current message, as usually appearing in messages in <i>/var/log</i> files. E.g., <i>Aug 5 13:52:23</i>;</dd> 
<dt>o</dt> 
<dd><b>LogBuf(std::ostream &amp;stream,</b> <b>TimeStamps timestamps = TIMESTAMPS,</b> <b>bool active = true,</b> <b>char const *delim = &quot; &quot;)</b>: <br/> This constructor constructs an <b>FBB::LogBuf</b> object writing its log-messages to the stream used to initialize its <b>stream</b> parameter. If the <b>active</b> parameter is initialized to <b>false</b> no messages will be logged until the buffer’s activity is switched on (see <b>setActive()</b> below). The parameter <b>delim</b> is inserted immediately beyond the time stamp. If a delimiter is inappropriate, an empty string or a 0-pointer may be specified. When <b>stamps == FBB::NOTIMESTAMPS delim</b> is ignored. A time stamp consists of the month, the day number of the month and the (local) time of the current message, as usually appearing in messages in <i>/var/log</i> files. E.g., <i>Aug 5 13:52:23</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>PUBLIC MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::LogBuf</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>bool active() const</b>: <br/> Returns <i>true</i> if log-messages are currently processed;</dd> 
<dt>o</dt> 
<dd><b>bool empty() const</b>: <br/> Returns <i>true</i> if the object’s buffer is currently empty (initially or after a newline character has been inserted);</dd> 
<dt>o</dt> 
<dd><b>void setStream(std::ostream &amp;stream)</b>: <br/> This member may be used to switch the stream to log to. It is the responsibility of the programmer to ensure that the external stream remains available for as long as log-messages are inserted into it;</dd> 
<dt>o</dt> 
<dd><b>void settimestamp(FBB::TimeStamps timestamps,</b> <b>char const *delim = &quot; &quot;)</b>: <br/> The member function (de)activates time stamp prepending. Use the value <b>FBB::TIMESTAMPS</b> to prepend time stamps, <b>FBB::NOTIMESTAMPS</b> suppresses time stamps. A time stamp consists of the month, the day number of the month and the (local) time of the current message, as usually appearing in messages in <i>/var/log</i> files. E.g., <i>Aug 5 13:52:23</i>. The parameter <b>delim</b> is inserted immediately beyond the time stamp. If a delimiter is inappropriate, an empty string or a 0-pointer may be specified. When <b>stamps ==</b> <b>FBB::NOTIMESTAMPS delim</b> is ignored;</dd> 
<dt>o</dt> 
<dd><b>void setActive(bool active)</b>: <br/> Unless the current object’s <i>Active</i> state is <i>OFF</i> this member can be used to (de)activate logging. The argument <b>true</b> activates logging, the argument <b>false</b> deactivates it. If the current <i>Active</i> status is <i>OFF</i> then this member does not change the object’s activity status. This member is normally called by <b>FBB::Log::level</b> members;</dd> 
<dt>o</dt> 
<dd><b>void setActive(Active active)</b>: <br/> The member function (de)activates logging. The argument <b>ACTIVE</b> activates logging, the argument <b>OFF</b> completely suppresses logging, the argument <i>NOT_ACTIVE</i> also suppresses logging, but here <i>setActive(true)</i> can also be used reactivate logging;</dd> 
<dt>o</dt> 
<dd><b>void setEmpty(bool empty)</b>: <br/> This member may be called to ensure that a timestamp is inserted before the next insertion. It is called as <b>setEmpty(true)</b> when a newline character (<i>\n</i>) is inserted, ensuring that another timestamp is prepended before the next insertion.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;iomanip&gt;
#include &lt;bobcat/log&gt;
#include &lt;bobcat/level&gt;
using namespace std;
using namespace FBB;
int main()
{
    LogBuf buffer(cout, FBB::TIMESTAMPS);
    ostream log(&amp;buffer);
    log &lt;&lt; &quot;This message is written to cout&quot; &lt;&lt; nl &lt;&lt;
           setw(16) &lt;&lt; ’ ’ &lt;&lt; &quot;occupying multiple lines\n&quot;;
    buffer.setActive(false);
    log &lt;&lt; &quot;one line\n&quot;;
    log &lt;&lt; &quot;more lines &quot;;
    log &lt;&lt; fnl;
    log &lt;&lt; &quot;another\n&quot;;
    buffer.setActive(true);
    log &lt;&lt; &quot;and active again\n&quot;;
    log &lt;&lt; &quot;another log msg\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/logbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-log/">log</a></b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
