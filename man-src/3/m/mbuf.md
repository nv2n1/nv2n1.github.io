---
title: "mbuf(3)"
name: "mbuf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbuf/"
description: "FBB::Mbuf – std::streambuf handling messages"
---

<p>FBB::Mbuf – std::streambuf handling messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/mbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are derived from <i>std::streambuf</i>, and are used to handle messages in a standardized way. Messages may be prefixed with order (line) numbers and/or labels.</p>
<p>By default all messages are inserted into the standard output stream, but other destinations (standard error, a named file, etc.) can easily be configured.</p>
<p><b>FBB::Mbuf</b> objects themselves are <i>std::streambuf</i> objects, so they can be used to construct <i>std::ostream</i> objects. However, they are intended to be used by <b>mstream</b>(3bobcat) objects, and passing <i>Mbuf</i> objects to other kind of <i>ostream</i> objects is deprecated and results in undefined behavior.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All elements mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Mbuf()</b>: <br/> The default constructor handles messages using the <i>std::streambuf</i> also used by <i>std::cout</i>. There is no limit to the number of messages that may be inserted. No message or line numbers are shown, no exception are thrown when inserting messages.</dd> 
<dt>o</dt> 
<dd><b>explicit Mbuf(std::streambuf *buf,</b> <b>size_t maxCount = std::numeric_limits&lt;size_t&gt;::max(),</b> <b>std::string const &amp;tag = &quot;&quot;, bool throwing = false)</b>: <br/> This constructor uses <i>buf</i> to handle messages. By default (using the default argument values) there is no limit to the number of messages that may be inserted. No message or line numbers are shown, no exception are thrown when inserting messages. Specifying any other value than <i>std::numeric_limits&lt;size_t&gt;::max()</i> sets the maximum number of messages that can be inserted to that value. The <i>tag</i> defines the text of the message label (e.g., <i>Error</i>). When <i>throwing</i> is specified as <i>true</i> an <i>FBB::Exception</i> exception is thrown after completing a message. The generated exception holds the id (see below for the member <i>id</i>) of the <b>FBB::Mbuf</b> object from which the exception was thrown as well as the text <i>FBB::Mbuf</i>.</dd> 
<dt>o</dt> 
<dd><b>explicit Mbuf(std::string const &amp;name, size_t maxCount =</b> <b>std::numeric_limits&lt;size_t&gt;::max(),</b> <b>std::string const &amp;tag = &quot;&quot;, bool throwing = false)</b>: <br/> This constructor creates a <i>std::ofstream</i> from the provided <i>name</i> parameter that receives the messages handled by the constructed <b>FBB:Mbuf</b> object. It throws an <i>FBB::Exception</i> exception if the stream cannot be opened for writing. If a file by that name already exists it is rewritten. The remaining parameters are identical to those of the previous two constructors.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t count() const</b>: <br/> returns the number of inserted messages (if <i>setCount</i> has been called: the value set by the last <i>setCount</i> call plus the number of inserted messages since that call).</dd> 
<dt>o</dt> 
<dd><b>bool lineExcess() const</b>: <br/> returns <b>true</b> after attempting to insert an additional message after <i>maxCount()</i> number of messages have been inserted.</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;lineTag() const</b>: <br/> returns the currently used line-tag (by default `<i>Line</i>’).</dd> 
<dt>o</dt> 
<dd><b>size_t maxCount() const</b>: <br/> returns the maximum number of messages that can be inserted. If the returned value equals <i>std::numeric_limits&lt;size_t&gt;::max()</i> then there is no limit to the number of messages that can be inserted.</dd> 
<dt>o</dt> 
<dd><b>void noLineNr()</b>: <br/> calling this member will suppress the display of a line number if it is called after calling <i>setLineNr</i> (see below) but before a message is being (or has been) inserted.</dd> 
<dt>o</dt> 
<dd><b>void reset(std::streambuf *buf, size_t maxCount,</b> <b>std::string const &amp;tag, bool throwing)</b>: <br/> messages inserted into <b>FBB::Mbuf</b> objects are handled by <i>std::streambuf buf</i>. By specifying <i>std::numeric_limits&lt;size_t&gt;::max()</i> for <i>maxCount</i> there is no limit to the number of messages that may be handled by this <i>std::streambuf</i>. The <i>tag</i> defines the text of the message label (e.g., <i>Error</i> or the empty string for no message label). When <i>throwing</i> is specified as <i>true</i> an <i>FBB::Exception</i> exception is thrown after completing a message.</dd> 
<dt>o</dt> 
<dd><b>void reset(std::string const &amp;name, size_t maxCount,</b> <b>std::string const &amp;tag, bool throwing)</b>: <br/> messages inserted into <b>FBB::Mbuf</b> objects are handled by a <i>std::ofstream</i> created using the provided <i>name</i> parameter. It throws an <i>FBB::Exception</i> exception if the stream cannot be opened for writing. If a file by that name already exists it is rewritten. The remaining parameters are identical to those of the previous <i>reset</i> members.</dd> 
<dt>o</dt> 
<dd><b>void reset(FBB::Mbuf const &amp;mbuf)</b>: <br/> the current object is reset using the parameters of the <i>mbuf</i> parameter. Following the reset all of the current object’s parameters can independently be modified from those used by <i>mbuf</i>.</dd> 
<dt>o</dt> 
<dd><b>void setCount(size_t count)</b>: <br/> assigns the value <i>count</i> to the object’s message counter.</dd> 
<dt>o</dt> 
<dd><b>void setLineNr(size_t lineNr)</b>: <br/> specifies the value <i>lineNr</i> as the message’s line number when the next line is displayed (see also <i>noLineNr</i>). This value is <i>not</i> changed by the <b>FBB::Mbuf</b> object. To display another line number the member will have to be called again (i.e., the line number is not displayed automatically again at every new line).</dd> 
<dt>o</dt> 
<dd><b>void setLineTag(std::string const &amp;tag)</b>: <br/> specifies the tag prefixing line numbers. By default the line tag equals `<i>Line</i>’.</dd> 
<dt>o</dt> 
<dd><b>void setMaxCount(size_t maxCount)</b>: <br/> defines <i>maxCount</i> as the maximum number of messages that can be inserted into the <b>FBB::Mbuf</b> object.</dd> 
<dt>o</dt> 
<dd><b>void setTag(std::string const &amp;tag)</b>: <br/> specifies the tag prefixing messages. By default the tag is empty. If not empty the tag is enclosed by square brackets. E.g., specifying the tag `<i>Error</i>’ will prefix messages with <i>[Error]</i>.</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;tag() const</b>: <br/> returns the currently used message tag (by default an empty string).</dd> 
<dt>o</dt> 
<dd><b>bool throws()</b>: <br/> returns <i>true</i> when the <b>FBB::Mbuf</b> object will throw an <i>FBB::Exception</i> exception at the next completed message. The generated exception holds the id (see earlier for the member <i>id</i>) of the <b>FBB::Mbuf</b> object from which the exception was thrown as well as the text <i>FBB::Mbuf</i>.</dd> 
<dt>o</dt> 
<dd><b>void throwing(bool ifTrue)</b>: <br/> modifies the behavior of <b>FBB::Mbuf</b> objects at completed messages. After passing <i>true</i> <b>FBB::Mbuf</b> objects will throw an <i>FBB::Exception</i> exception at the next completed message, otherwise this exception is not thrown.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the <b>mstream</b>(3bobcat) example.</p> <h2>FILES</h2>
<p><i>bobcat/mbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-exception/">exception</a></b>(3bobcat), <b>mstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
