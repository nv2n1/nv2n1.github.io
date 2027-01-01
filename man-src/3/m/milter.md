---
title: "milter(3)"
name: "milter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-milter/"
description: "FBB::Milter – Interface to the sendmail mail filter facilities"
---

<p>FBB::Milter – Interface to the sendmail mail filter facilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/milter&gt;
Linking option: -lmilter -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>Milter</b> defines an abtract base class interfacing to the sendmail mail filter (milter) facilities. It defines a <b>C++</b> interface, based on the assumption that a single mail filter program does not implement multiple mail filters. The traditional sendmail <b>C</b>-based Milter API uses a (<i>SMFICTX</i>) pointer representing a mail connection, and a pointer to connection-specific `private’ data, requiring the Milter constructor to perform quite a few administrative tasks. While acceptable in a <b>C</b> environment these administratve tasks distract from the main task: the Milter’s mail filtering functionality. The <b>FBB::Milter</b> class hides these administrative tasks from the programmer, who is then able to concentrate on filtering mail. The main benefits of <b>Milter</b> are therefore</p>
<dl> 
<dt>o</dt> 
<dd>Basic administration is performed by the <b>Milter</b> class</dd> 
<dt>o</dt> 
<dd>The class’ interface is more <b>C++</b> like than the raw <b>C</b> interface offered by the milter API.</dd> 
<dt>o</dt> 
<dd>Administration, allocation and communicating of connection specific data is no longer required</dd> 
<dt>o</dt> 
<dd>It is not normally necessary to use connection-specific data, like a pointer identifying the connection, anymore when implementing the Milter.</dd> 
<dt>o</dt> 
<dd><b>Milter</b> uses current-day design patterns enforcing principles of reuable software, thus simplifying the construction of the actual Milter. To activate a milter from the <i>sendmail.mc</i> configuration file, use, e.g., <i>INPUT_MAIL_FILTER(`name’, `S=socket’)</i>, where <i>name</i> is the milter’s name, and <i>socket</i> is the name of the socket. See also the <i>setConnection</i> member below.</dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATIONS</h2>
<p>The class defines four (public) enumerations. One enumeration is used to indicate the callback-functions that need to be called, the second one renames the flags that can be passed to sendmail to indicate which actions the milter is allowed to perform. The third one defines status values that may be used to inform sendmail how to further process a message. The fourth one defines return values. The enumerations are:</p>
<p><b>enum CallBack</b> <br/> This enumeration holds the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>CONNECT</b>: <br/> Indicates that the milter defines (overrides) the connection-functionality. This is the first callback function that can be called by sendmail;</dd> 
<dt>o</dt> 
<dd><b>HELO</b>: <br/> Indicates that the milter defines (overrides) the helo-functionality. This indicates that the <i>helo</i> function should be called by sendmail, providing the milter with information about the connecting client;</dd> 
<dt>o</dt> 
<dd><b>SENDER</b>: <br/> Indicates that the milter defines (overrides) the sender-functionality. This indicates that the <i>sender</i> function should be called by sendmail, providing the milter with the sender’s envelope (initial <i>From ...</i> line) information;</dd> 
<dt>o</dt> 
<dd><b>RECIPIENT</b>: <br/> Indicates that the milter defines (overrides) the recipient-functionality. This indicates that the <i>recipient</i> function should be called by sendmail, providing the milter with the recipient’s envelope (<i>To: ...</i> header address) information;</dd> 
<dt>o</dt> 
<dd><b>HEADER</b>: <br/> Indicates that the milter defines (overrides) the header-functionality. This indicates that the <i>header</i> function should be called by sendmail for each mail header that is used in the current mail message;</dd> 
<dt>o</dt> 
<dd><b>EOH</b>: <br/> Indicates that the milter defines (overrides) the end-of-header-functionality. This indicates that the <i>eoh</i> function should be called by sendmail once all header lines have been processed;</dd> 
<dt>o</dt> 
<dd><b>BODY</b>: <br/> Indicates that the milter defines (overrides) the body-functionality. This indicates that the <i>body</i> function should be called by sendmail, offering the mail-body to the milter;</dd> 
<dt>o</dt> 
<dd><b>EOM</b>: <br/> Indicates that the milter defines (overrides) the end-of-message-functionality. This indicates that the <i>eom</i> function should be called by sendmail, once all elements of the e-mail message have been processed;</dd> 
<dt>o</dt> 
<dd><b>ABORT</b>: <br/> Indicates that the milter defines (overrides) the abort-functionality. The <i>abort</i> function may be called by sendmail before <i>eom</i> is called. It should reclaim all resources used by the message, but not delete any memory allocated by the milter, as this is <i>close</i>’s job;</dd> 
<dt>o</dt> 
<dd><b>CLOSE</b>: <br/> Indicates that the milter defines (overrides) the close-functionality. The <i>close</i> function should delete all (connection specific) memory allocated by the milter. It may be called `out-of-order’, i.e. even before <i>connect</i> is called and developers should anticipate this possibility when crafting their <i>close</i> code. In particular, it is incorrect to assume the private context pointer will be something other than 0 in this callback;</dd> 
<dt>o</dt> 
<dd><b>UNKNOWN</b>: <br/> Currently not used. Reserved for versions exceeding version 2 of the sendmail milter API;</dd> 
<dt>o</dt> 
<dd><b>DATA</b>: <br/> Currently not used. Reserved for versions exceeding version 3 of the sendmail milter API;</dd> 
<dt>o</dt> 
<dd><b>ALL_CALLBACKS</b>: <br/> Shortcut to indicate all callback facilities. The <i>CallBack</i> values are bit-flags. The <i>bit_or</i> operator may be used to combine them, and the <i>bit_not</i> operator may be used to remove a flag from <i>ALL_CALLBACKS</i> (e.g., <i>ALL_CALLBACKS &amp;&amp; ~ABORT</i>).  </dd>
</dl>
<p><b>enum Flags</b> <br/> This enumeration holds the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>NO_FLAGS</b>: <br/> No flags are defined;</dd> 
<dt>o</dt> 
<dd><b>ADD_HEADERS</b>: <br/> This flag indicates that the milter is allowed to add headers to the current e-mail message;</dd> 
<dt>o</dt> 
<dd><b>ADD_RECIPIENTS</b>: <br/> This flag indicates that the milter is allowed to add recipients to the current e-mail message;</dd> 
<dt>o</dt> 
<dd><b>CHANGE_BODY</b>: <br/> This flag indicates that the milter is allowed to modify the message’s body content;</dd> 
<dt>o</dt> 
<dd><b>CHANGE_HEADERS</b>: <br/> This flag indicates that the milter is allowed to change headers of the current e-mail message;</dd> 
<dt>o</dt> 
<dd><b>DELETE_RECIPIENTS</b>: <br/> This flag indicates that the milter is allowed to remove recipients from the current e-mail message;</dd> 
<dt>o</dt> 
<dd><b>QUARANTINE</b>: <br/> This flag indicates that the milter is allowed to request sendmail to quarantine the current e-mail message;</dd> 
<dt>o</dt> 
<dd><b>ALL_FLAGS</b>: <br/> Shortcut to indicate all callback facilities. The <i>Flags</i> values are bit-flags. The <i>bit_or</i> operator may be used to combine them, and the <i>bit_not</i> operator may be used to remove a flag from <i>ALL_FLAGS</i> (e.g., <i>ALL_FLAGS &amp;&amp; ~QUARANTINE</i>).  </dd>
</dl>
<p><b>Status</b> <br/> This enumeration simplifies the extended <i>SMFIS_</i> values used by the <b>C</b> API. These values may be used to return <i>sfsistat</i> values:</p>
<dl> 
<dt>o</dt> 
<dd><b>ACCEPT</b>: <br/> This value is equal to <i>SMFIS_ACCEPT</i>, indicating that Sendmail should accept the message. For a connection-oriented callback (see below at <b>PROTECTED VIRTUAL MEMBER FUNCTIONS</b>), accept this connection without further filter processing, call <i>close</i> (see below). For other callbacks: accept this message without further filtering;</dd> 
<dt>o</dt> 
<dd><b>CONTINUE</b>: <br/> This value is equal to <i>SMFIS_CONTINUE</i>, indicating that Sendmail should continue processing. This is the default for all callback functions which are not overridden by the class derived from <b>Milter</b>;</dd> 
<dt>o</dt> 
<dd><b>DISCARD</b>: <br/> This value is equal to <i>SMFIS_DISCARD</i>, indicating that Sendmail should discard the mail message. It should not be returned by a connection-oriented callback. For other callbacks: the message is accepted, but silently discarded;</dd> 
<dt>o</dt> 
<dd><b>REJECT</b>: <br/> This value is equal to <i>SMFIS_REJECT</i>, indicating that Sendmail should reject the mail message. For a connection-oriented callback, reject this connection; call <i>close</i>. For a message-oriented callback (except for <i>eom</i> or <i>abort, see below</i>), reject this message. For a recipient-oriented callback, reject the current recipient (but continue processing the current message);</dd> 
<dt>o</dt> 
<dd><b>TEMPFAIL</b>: <br/> This value is equal to <i>SMFIS_TEMPFAIL</i>, indicating that Sendmail should return a `temporary unavailable’ message to the sender of the mail message. For a message-oriented callback (except <i>sender</i>, see below), fail for this message. For a connection-oriented callback, fail for this connection and call <i>close</i>. For a recipient-oriented callback, only fail for the current recipient and continue message processing.  </dd>
</dl>
<p><b>Return</b> <br/> This enumeration simplifies the extended <i>MI_</i> values used by the <b>C</b> API. Most return values used by the <b>Milter</b> class, however, are <i>bool</i> values. The <i>Return</i> values are:</p>
<dl> 
<dt>o</dt> 
<dd><b>FAILURE</b>: <br/> This value is equal to <i>MI_FAILURE</i>, indicating that a <b>C</b>-api function failed to perform its task;</dd> 
<dt>o</dt> 
<dd><b>SUCCESS</b>: <br/> This value is equal to <i>MI_SUCCESS</i>, indicating that a <b>C</b>-api function succeeded in performing its task.  </dd>
</dl> <h2>CONSTRUCTOR/DESTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>Milter()</b>: <br/> The default constructor is available for derived classes. It performs no actions;</dd> 
<dt>o</dt> 
<dd><b>virtual ~Milter()</b>: <br/> The (public) virtual destructor performs no actions: derived classes can override the destructor to suit their own needs.  </dd>
</dl>
<p>Overloaded assignment operators are not available.</p> <h2>PUBLIC STATIC MEMBER FUNCTIONS</h2>
<p>These functions form the heart of the <b>Milter</b> base-class. They can be called to initialize, start and stop the Milter.</p>
<dl> 
<dt>o</dt> 
<dd><b>void initialize(std::string const &amp;name,</b> <b>Milter &amp;milter,</b> <b>callback_set callbacks = CONNECT,</b> <b>flag_set flags = NO_FLAGS)</b>: <br/> This function initializes the Milter’s administration. It expects the name of the mailfilter as its first argument. Its second argument is a reference to a <i>Milter</i> object. Since <b>Milter</b> is an abstract base class the actual object is always an object of a class derived from <b>Milter</b>. Its third argument specifies the callbacks to call for this milter. By default the <i>connect</i> and <i>close</i> callbacks are called. Starting <b>bobcat</b> version 6.04.00 the <i>close</i> callback is always called once a connection ends: it may be specified when specifying the <i>callbacks</i> argument, but if not then the <i>close</i> callback is still called. The last argument defines flags, specifying the Milter’s capabilities;</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;name()</b>: <br/> This function returns the milter’s name;</dd> 
<dt>o</dt> 
<dd><b>bool start()</b>: <br/> This member function calls <i>smfi_main</i>, controlling the milter’s event loop. It returns <i>true</i> if the event-loop is successfully terminated;</dd> 
<dt>o</dt> 
<dd><b>void stop()</b>: <br/> This member function terminates the milter’s event loop, after finishing all threads. Following this call <i>start</i> may be called again to continue the milter.  </dd>
</dl> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<p>The following members are non-virtual. They can be called by members of classes derived from <b>Milter</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>bool addHeader(std::string const &amp;hdrName,</b> <b>std::string const &amp;hdrValue)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>ADD_HEADERS</i> must have been specified or it will fail. The <i>hdrName</i> and <i>hdrValue</i> must be non-empty strings. Each line of the header must be under 2048 characters and should be under 998 characters. If longer headers are needed, make them multi-line. To make a multi-line header, insert a line feed (<i>\n</i>) followed by at least one whitespace character such as a space or tab (<i>\t</i>). The line feed should <i>not</i> be preceded by a carriage return. It is the filter writer’s responsibility to ensure that no standards are violated;</dd> 
<dt>o</dt> 
<dd><b>bool addRecipient(std::string const &amp;rcptName)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>ADD_RECIPIENTS</i> must have been specified or it will fail;</dd> 
<dt>o</dt> 
<dd><b>bool changeHeader(std::string const &amp;hdrName,</b> <b>size_t headerNr, std::string const &amp;hdrValue)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>CHANGE_HEADERS</i> must have been specified or it will fail. See <i>addHeader</i> for the header-requirements. The <i>headerNr</i> parameter is a 1-based header index value. A <i>headerNr</i> value of 1 will modify the first occurrence of a header named <i>hdrValue</i>. If <i>headerNr</i> is greater than the number of times <i>hdrName</i> appears, a new <i>hdrName</i>-header will be added. If <i>hdrValue</i> is empty, the header is deleted;</dd> 
<dt>o</dt> 
<dd><b>bool deleteRecipient(std::string const &amp;rcptName)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>DELETE_RECIPIENTS</i> must have been specified or it will fail. This member removes the named recipient from the current message’s envelope;</dd> 
<dt>o</dt> 
<dd><b>SMFICTX *id() const</b>: <br/> This member may be called by the Milter object to obtain a pointer identifying its sendmail-connection. Normally it should not be necessary to call this member;</dd> 
<dt>o</dt> 
<dd><b>bool insertHeader(size_t hdrIdx, std::string const &amp;hdrName,</b> <b>std::string const &amp;hdrValue)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>ADD_HEADERS</i> must have been specified or it will fail. See <i>addHeader</i> for the header-requirements. The <i>headerNr</i> parameter is a header index value. A <i>headerNr</i> value of 0 will insert this header as the first of the <i>hdrName</i> headers. If <i>headerNr</i> is greater than the number of times <i>hdrName</i> appears, a new <i>hdrName</i>-header will be added;</dd> 
<dt>o</dt> 
<dd><b>bool openSocket(bool removeIfTrue = true)</b>: <br/> This member should be called before <i>start</i> is called. This member attempts to create the socket specified by <i>setConnection</i> (see below). This allows the calling application to ensure that the socket can be created, possibly changing its protection (access rights) before the milter starts its work. If this member is not called, it will be called implicitly when <i>run</i> is started. It returns <i>true</i> if the socket could be created;</dd> 
<dt>o</dt> 
<dd><b>bool quarantine(std::string const &amp;reason)</b>: <br/> This member may only be called from <i>eom</i> and causes the MTA to quarantines the message using the given reason;</dd> 
<dt>o</dt> 
<dd><b>bool replaceBody(std::string const &amp;body)</b>: <br/> This member may only be called from <i>eom</i>, and the flag <i>CHANGE_BODY</i> must have been specified or it will fail. It may be called multiple times in which case the various body content are concatenated in the final message. Newlines should be coded as CRLF;</dd> 
<dt>o</dt> 
<dd><b>bool setBacklog(size_t backlog = 5)</b>: <br/> This member should be called before <i>start</i> is called. Sets the incoming socket backlog used by <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2). If <i>setBacklog</i> is not called, the operating system default is used. The function returns <i>false</i> if the backlog could not be set as requested. It is the responsibility of the programmer not to call this function with a 0 argument;</dd> 
<dt>o</dt> 
<dd><b>bool setConnection(std::string const &amp;name)</b>: <br/> This member should be called before <i>start</i> is called. Sets the socket through which the filter communicates with sendmail. The socket may be specified using one of the following variants: <br/> <i>{unix|local}:/path/to/file</i> - A named pipe; <br/> <i>net:port@{hostname|ip-address}</i> - An IPV4 socket; <br/> <i>inet6:port@{hostname|ip-address}</i> - An IPV6 socket.  </dd> 
 
<dd>If possible, filters should not run as root when communicating over unix/local domain sockets.</dd> 
 
<dd>Unix/local sockets should have their permissions set to 0600 (read/write permission only for the socket’s owner) or 0660 (read/write permission for the socket’s owner and group) which is useful if the sendmail RunAsUser option is used. The permissions for a unix/local domain socket are determined as usual by umask, which should be set to 007 or 077.</dd> 
 
<dd>Possible failure of this function cannot be determined from its return value. Rather, <i>run</i> will fail;</dd> 
<dt>o</dt> 
<dd><b>setReply(std::string const &amp;rcode, std::string const &amp;xcode = &quot;&quot;,</b> <b>std::string const &amp;msg = &quot;&quot;)</b>: <br/> This member sets the default SMTP error reply code. It may be called from any callback member, except <i>connect</i>. The parameter <i>rcode</i> should be a he three-digit (RFC 821/2821) SMTP reply code and it must be a valid 4XX or 5XX reply code. The parameter <i>xcode</i>, when specified, must be a extended (RFC 1893/2034) reply code. The parameter <i>msg</i> may be an additional textual message. The <b>Milter</b> class has no member comparable to the libmilter API function <i>smfi_setmlreply</i>. the <b>Milter</b> class;</dd> 
<dt>o</dt> 
<dd><b>void setTimeout(size_t seconds = 7210)</b>: <br/> This member should be called before <i>start</i> is called. Sets the number of seconds libmilter will wait for an MTA connection before timing out a socket. If <i>setTimeout</i> is not called, a default timeout of 7210 seconds is used. It is the responsibility of the programmer not to call this function with an argument equal to 0;</dd> 
<dt>o</dt> 
<dd><b>char const *symval(std::string const &amp;name) const</b>: <br/> This member returns the value of a specific sendmail macro. The <i>name</i> parameter should be set to he name of a sendmail macro . Single letter macros can optionally be enclosed in braces (<i>{</i> and <i>}</i>), longer macro names must be enclosed in braces, just as in a sendmail.cf file.0 is returned if the macro is not defined. By default, the following macros are valid in the given contexts: <br/> for <i>connect</i>: <i>daemon_name, if_name, if_addr, j, _</i>; <br/> for <i>helo</i>: <i>tls_version, cipher, cipher_bits, cert_subject,</i> <i>cert_issuer</i>; <br/> for <i>sender</i>: <i>i, auth_type, auth_authen, auth_ssf, auth_author,</i> <i>mail_mailer, mail_host, mail_addr</i>; <br/> for <i>recipient</i>: <i>rcpt_mailer, rcpt_host, rcpt_addr</i>. <br/> All macros stay in effect from the point they are received until the end of the connection for the first two sets, the end of the message for the third (<i>sender</i>), and just for each recipient for the final set (<i>recipient</i>). <br/> The following macros may be specified in the sendmail.mc configuration file: <br/> <i>define(`confMILTER_MACROS_CONNECT’, `m1’, ...)</i>, <i>define(`confMILTER_MACROS_HELO’, ...)</i>, <i>define(`confMILTER_MACROS_ENVFROM’, ...)</i>, <i>define(`confMILTER_MACROS_ENVRCPT’, ...)</i>, where <i>`m1’, ...</i> represents a comma separated list of returnable macros. Single letter macros can optionally be enclosed in braces (<i>{</i> and <i>}</i>), longer macro names must be enclosed in braces;</dd> 
<dt>o</dt> 
<dd><b>bool wait()</b>: <br/> This member may only be called from <i>eom</i> and tells the MTA that the filter is still working on a message, causing the MTA to re-start its timeouts.  </dd>
</dl> <h2>PRIVATE VIRTUAL MEMBER FUNCTIONS</h2>
<p>The remaining functionality of the class <i>Milter</i> is useful only for Milter-implementations in classes derived from <b>Milter</b>. The following members can be overridden by derived classes. Note that <i>clone</i> <i>must</i> be overridden. Except for <i>clone</i>, all the members in this sections are <i>callback</i> functions. I.e., the MTA will call them to process parts of the mail message. Recipient-, message-, and connection-oriented callbacks are distinguished.</p>
<p>The recipient-oriented callback (<i>recipient</i>, see below) may affect the processing of a single message to a single recipient. Connection-oriented callbacks (<i>connect, helo</i> and <i>close</i>) affect the processing of the entire connection (during which multiple messages may be delivered to multiple sets of recipients). The remaining callbacks are message-oriented, affecting the processing of a single message to all its recipients.</p>
<dl> 
<dt>o</dt> 
<dd><b>virtual sfsistat abort()</b>: <br/> This message-oriented member may be called at any time during message processing (i.e. between some message-oriented routine and <i>eom</i>). <i>abort</i> reclaim any resources allocated on a per-message basis (which are <i>not</i> the connection specific data, which should be handled by the derived class’ destructor), and must be tolerant of being called between any two message-oriented callbacks. <i>abort</i> is only called if the message is aborted outside the filter’s control and the filter has not completed its message-oriented processing. For example, if a filter has already returned <i>ACCEPT, REJECT</i>, or <i>DISCARD</i> from a message-oriented routine, <i>abort</i> will not be called even if the message is later aborted outside its control;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat body(unsigned char *text, size_t length)</b>: <br/> This message-oriented member is called zero or more times between <i>eoh</i> and <i>eom</i>. <i>text</i> points to a sequence of bytes. It is not necessarily a 0-terminated. Moreover, the sequence may contain 0-characters. Since message bodies can be very large, defining <i>body</i> can significantly impact filter performance. End-of-lines are represented as received from SMTP (normally CR/LF). Later filters will see body changes made by earlier ones, and message bodies may be sent in multiple chunks, with one call to <i>body</i> per chunk;</dd> 
<dt>o</dt> 
<dd><b>virtual Milter *clone() const = 0</b>: <br/> This pure virtual function must be implemented by derived classes to return a newly allocated copy of the derived object passed to the <i>initialize</i> static member. It is used by the standard `virtual constructor’ design pattern. The destruction of the allocated object is the responsibility of <i>clone</i>’s caller;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat close()</b>: <br/> This connection-oriented member is always called once at the end of each connection. It may be called &quot;out-of-order&quot;, i.e. before even the <i>connect</i> is called. After a connection is established by the MTA to the filter, if the MTA decides this connection’s traffic will be discarded (e.g. via an access_db result), no data will be passed to the filter from the MTA until the client closes down. At that time, <i>close</i> is called. It can therefore be the only callback ever used for a given connection, and developers should anticipate this possibility when crafting their <i>close</i> code. The member <i>close</i> is called on close even if the previous mail transaction was aborted. The default implementation of the member <i>close</i> is <pre>    sfsistat Milter::close()
    {
        smfi_setpriv(d_ctx, 0);         // delete this d_ctx data
     
        return CONTINUE;
    }
        </pre> By calling <i>smfi_setpriv</i> with second argumnt 0 any data associated with the current connection is deleted by the milter. Implementations overriding <i>close</i> should at least call <i>smfi_setpriv</i>, passing the value returned by the member <i>id</i> (cf. section <b>PROTECTED MEMBER FUNCTIONS</b>) as first argument and 0 as second argument. Other data managed by the milter and specifically associated with a connection should be accessed via the connection’s <i>id</i> (e.g., using a <i>std::unordered_map</i> using an <i>SMFICTX</i> <i>*</i> as key);</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat connect(char *hostname, _SOCK_ADDR *hostaddr)</b>: <br/> This connection-oriented member may be called once, at the start of each SMTP connection. The parameter <i>hostname</i> is he host name of the message sender, as determined by a reverse lookup on the host address. If the reverse lookup fails, hostname will contain the message sender’s IP address enclosed in square brackets (e.g. <i>[a.b.c.d]</i>). The parameter <i>hostaddr</i> is the host address, as determined by a <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2) call on the SMTP socket. It is 0 if the type is not supported in the current version or if the SMTP connection is made via stdin;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat data()</b>: <br/> Not yet supported. Will be available with libmilter versions beyond 3;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat eoh()</b>: <br/> This message-oriented member is called once after all headers have been processed;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat eom()</b>: <br/> This message-oriented member is called once after all calls to <i>body</i> for a given message have been completed. Note that only in this function modifications to the message headers, body, and envelope can be made (see the <i>add-, change-</i> and <i>delete-</i> members listed below);</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat header(char *headerf, char *headerv)</b>: <br/> This message-oriented member is called zero or more times between <i>recipient</i> and <i>eoh</i>, once for each e-mail header. The <i>headerf</i> parameter contains the text of the header, the <i>headerv</i> parameter contains its value. E.g., if an e-mail message contains the following headers: <pre>    From: sender &lt;f@example.com&gt;
    Subject:no
        </pre> then <i>header</i> will be called twice with the following values for, respectively <i>headerf</i> and <i>headerv</i>: <pre>    First header:   &quot;From&quot;,     &quot; sender &lt;f@example.com&gt;&quot;
    Second header:  &quot;Subject&quot;,  &quot;no&quot;
        </pre> Further details about header information is given in RFC 882;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat helo(char *helohost)</b>: <br/> This connection-oriented member is called whenever the client sends a HELO/EHLO command. It may therefore be called between zero and three times. The <i>helohost</i> parameter should be the domain name of the sending host (but is, in practice, anything the sending host wants to send);</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat recipient(char **argv)</b>: <br/> This recipient-oriented member is called once per recipient (provided by the <i>To:</i> or <i>Cc:</i> headers), hence one or more times per message, immediately after <i>sender</i>. The parameter <i>argv</i> is a 0-terminated array of pointers to SMTP command arguments; argv[0] is guaranteed to be the recipient address. Later arguments are the ESMTP arguments. TEMPFAIL may be returned indicate that sendmail should return a temporary failure for this particular recipient; further recipients may still be sent, <i>abort</i> is not called. REJECT will reject this particular recipient; further recipients may still be sent, <i>abort</i> is not called. DISCARD will accept (but discard) the message, <i>abort</i> will be called. ACCEPT will accept recipient, <i>abort</i> will not be called. More details on ESTMP responses, are described in RFC 1869;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat sender(char **argv)</b>: <br/> This message-oriented member is called once at the beginning of each message, before <i>recipient</i>. argv[0] is guaranteed to be the sender’s envelope address (provided in the e-mail’s initial <i>From ...</i> line). Later arguments are the ESMTP arguments. TEMPFAIL may be returned, indicating that sendmail should return a temporary failure for this particular message, <i>abort</i> is not called. REJECT will reject this message, <i>abort</i> is not called. DISCARD will accept (but discard) the message, <i>abort</i> will be called. ACCEPT will accept recipient, <i>abort</i> will not be called. More details on ESTMP responses, are described in RFC 1869;</dd> 
<dt>o</dt> 
<dd><b>virtual sfsistat unknown(char *ptr)</b>: <br/> Not yet supported. Will be available with libmilter versions beyond 2.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To do</p> <h2>FILES</h2>
<p><i>bobcat/milter</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <br/> <i>http://www.milter.org</i> (e.g., <i>http://www.milter.org/developers/api</i>) <br/> <i>http://sendmail.org/m4/readme.html</i> <br/> <i>http://rfc.net/rfc821.html</i> <br/> <i>http://rfc.net/rfc822.html</i> <br/> <i>http://rfc.net/rfc1869.html</i> <br/> <i>http://rfc.net/rfc1893.html</i> <br/> <i>http://rfc.net/rfc2034.html</i> <br/> <i>http://rfc.net/rfc2821.html</i> <br/> <i>/usr/include/libmilter/mfapi.h</i></p> <h2>BUGS</h2>
<p><i>-lmilter</i> must be specified before <i>-lbobcat</i>.</p> <h2>BOBCAT PROJECT FILES</h2>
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
