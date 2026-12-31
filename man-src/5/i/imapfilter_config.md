---
title: "imapfilter_config(5)"
name: "imapfilter_config"
section: "5"
letter: "i"
url: "/docs/linux/man/5-imapfilter_config/"
description: "imapfilter_config – imapfilter configuration file"
---

<p><code>imapfilter_config</code> – imapfilter configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.imapfilter/config.lua</code></pre><h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/1-imapfilter/">imapfilter</a>(1) uses the Lua programming language as a configuration and extension language, therefore, the configuration file is a Lua script.</p>
<p>Although knowledge of Lua is not required to use <a href="/docs/linux/man/1-imapfilter/">imapfilter</a>(1), it is nonetheless recommended, especially if one wants to extend it. For more information on Lua see http://www.lua.org/docs.html.</p> <h2>CONVENTIONS</h2>
<p>A brief description of the Lua values and types mentioned hereafter in the manual page follows:</p>
<ul> <li>The <var>nil</var> is the type of the value “nil”, whose main property is to be different from any other value; usually it represents the absence of a useful value.</li> <li>The <var>boolean</var> is the type of the values “true” and “false”. Both “nil” and “false” make a condition false; any other value makes it true.</li> <li>The type <var>number</var> represents real numbers.</li> <li>The type <var>string</var> represents a sequence of characters and can be defined using single quotes, double quotes or double square brackets.</li> <li>The type <var>table</var> implements associative arrays, that is, arrays that can be indexed not only with numbers, but with any value.</li> <li>A <var>function</var> is a first-class value; it can be stored in variables, passed as argument to other functions, and returned as a result.</li>
</ul> <h2>OPTIONS</h2>
<p>Program's options are set using an already initialised <var>table</var> named “options”, in the following manner:</p> <pre>options.timeout = 120
options.namespace = false
options.charset = 'ISO-8859-1'</pre> <p>Available options are:</p>
<dl> 
<dt><var>cache</var></dt> 
<dd>When this option is enabled, parts of messages are cached locally in memory to avoid being downloaded more than once. The cache is preserved for the current session only. This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>certificates</var></dt> 
<dd>When this option is enabled, the server certificate can be accepted and stored, to validate the authenticity of the server in future connections. This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>charset</var></dt> 
<dd>Indicates to the server the character set of the strings for the searching methods. This variable takes a <var>string</var> as a value. By default, no character set is set, and thus plain ASCII should be assumed by the server.</dd> 
<dt><var>create</var></dt> 
<dd>According to the IMAP specification, when trying to write a message to a non-existent mailbox, the server must send a hint to the client, whether it should create the mailbox and try again or not. However, some IMAP servers don't follow the specification and don't send the correct response code to the client. By enabling this option the client tries to create the mailbox, despite of the server's response. This variable takes a <var>boolean</var> as a value. Default is “false”.</dd> 
<dt><var>close</var></dt> 
<dd>This option controls whether the currently selected mailbox is implicitly closed at the end of each performed operation, thus removing all messages that are marked deleted. This variable takes a <var>boolean</var> as a value. Default is “false”.</dd> 
<dt><var>expunge</var></dt> 
<dd>Normally, messages are marked for deletion and are actually deleted when the mailbox is closed. When this option is enabled, messages are expunged immediately after being marked deleted. This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>hostnames</var></dt> 
<dd>When this option is enabled, the server hostname is validated, in order to verify the client is talking to the correct server. This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>info</var></dt> 
<dd>When this option is enabled, a summary of the program's actions is printed, while processing mailboxes. This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>keepalive</var></dt> 
<dd>The time in minutes before terminating and re-issuing the IDLE command, in order to keep alive the connection, by resetting the inactivity timeout of the server. A standards compliant server must have an inactivity timeout of at least 30 minutes. But some IMAP servers might not respect that, or some intermediary network device has a shorter timeout. By setting this option the above problem can be worked around. This variable takes a <var>number</var> as a value. Default is “29” minutes.</dd> 
<dt><var>limit</var></dt> 
<dd>Some servers have problems handling very long requests, but some of the requests that need to be sent can become quite long because they apply an action for many messages at once. When this option is set, the client will try to break up these requests into smaller requests, that each operates on fewer messages at a time. A good value for this would be “50”. This variable takes a <var>number</var> as a value. Default is “0”. See also the <var>range</var> option which is related.</dd> 
<dt><var>namespace</var></dt> 
<dd>When enabled, the program gets the namespace of the user's personal mailboxes, and applies automatically the prefix and hierarchy delimiter to any mailboxes residing on the mail server; the user must use the ‘/’ character as the delimiter and “” (i.e. nothing) as the prefix, regardless of the folder format of the mail server. This must be disabled, if the user wants to manually specify mailbox names (e.g. because they are not part of the user's personal namespace mailboxes). This variable takes a <var>boolean</var> as a value. Default is “true”.</dd> 
<dt><var>range</var></dt> 
<dd>Some servers have problems handling long sequence number ranges, and by setting this option, the number of messages included in each range can be limited. A good value for this would be “50”. This variable takes a <var>number</var> as a value. By default, no such limit is imposed. See also the <var>limit</var> option which is related.</dd> 
<dt><var>starttls</var></dt> 
<dd>When this option is enabled and the server supports the IMAP STARTTLS extension, a TLS connection will be negotiated with the mail server in the beginning of the session. This variable takes a <var>boolean</var> as value. Default is “true”.</dd> 
<dt><var>subscribe</var></dt> 
<dd>By enabling this option new mailboxes that were automatically created, get also subscribed; they are set active in order for IMAP clients to recognize them. This variable takes a <var>boolean</var> as a value. Default is “false”.</dd> 
<dt><var>timeout</var></dt> 
<dd>The time in seconds for the program to wait for a mail server's response. If set to 0, the client will block indefinitely. This variable takes a <var>number</var> as a value. Default is “60” seconds.</dd> 
<dt><var>wakeonany</var></dt> 
<dd>By enabling this option, the IDLE command will return on any event that is received from the server, and not just on the “RECENT” and “EXISTS” events, that normally indicate the arrival of a new message. Examples of other events are “FETCH”, which indicates that the details of a message (e.g. its flags) have been modified, or “EXPUNGE”, which indicates that a message has been deleted. This variable takes a <var>boolean</var> as a value. Default is “false”.</dd>
</dl> <h2>ACCOUNTS</h2>
<p>Accounts are initialized using the <code>IMAP</code>() function, and the details of the connection are defined using an account <var>table</var>:</p> <pre>myaccount = IMAP {
    server = 'imap.mail.server',
    username = 'me',
    password = 'secret',
    ssl = 'auto'
}</pre> <p>An account <var>table</var> must have the following elements:</p>
<dl> 
<dt><var>server</var></dt> 
<dd>The hostname of the IMAP server to connect to. It takes a <var>string</var> as a value.</dd> 
<dt><var>username</var></dt> 
<dd>User's name. It takes a <var>string</var> as a value.</dd>
</dl>
<p>An account <var>table</var> can also have the following optional elements:</p>
<dl> 
<dt><var>password</var></dt> 
<dd>User's secret keyword. If a password wasn't supplied, the user will be asked to enter one interactively the first time it will be needed (unless <var>oauth2</var> has been set). It takes a <var>string</var> as a value. <p>Passwords can also be extracted during execution time from an encrypted password vault. The samples/extend.lua file contains such an example.</p> <p>Note that due to Lua using backslash ‘\’ as an escape character for its strings, one has to use double backslashes in order to insert a single backslash, and thus a backslash character inside a password might require four backslashes.</p> </dd> 
<dt><var>oauth2</var></dt> 
<dd>The OAuth2 string to use to authenticate if the server supports the XOAUTH2 authentication mechanism. If the server does not support it and a <var>password</var> has also been set, authentication will be attempted using the <var>password</var>. It takes a <var>string</var> as a value. <p>Note that this requires that an OAuth client ID and client secret have been obtained, an OAuth2 token has been generated and authorized, a new access token has been generated using the refresh token if the last access token has expired, and an OAuth2 string has been generated from the access token. The aforementioned OAuth2 string is a Base64 encoded string that should be set here. For more information, see https://developers.google.com/gmail/xoauth2_protocol.</p> <p>The samples/extend.lua file contains an example of authentication using OAuth2.</p> </dd> 
<dt><var>port</var></dt> 
<dd>The port to connect to. It takes a <var>number</var> as a value. Default is “143” for imap and “993” for imaps.</dd> 
<dt><var>ssl</var></dt> 
<dd>Forces an imaps connection and specifies the SSL/TLS protocol/version to be used. It takes a <var>string</var> as a value, specifically one of: “auto”, “tls1.2”, “tls1.1”, “tls1”, “ssl3”. <p>Note that the latest versions of the OpenSSL library have deprecated version specific methods, and the actual protocol version used, will be negotiated to be the highest version mutually supported by the client and the server. This is also what the “auto” value does.</p> </dd>
</dl> <h3>LISTING</h3>
<p>The following methods can be used on an account to list mailboxes in a folder of an account:</p>

<dl> 
<dt><code>list_all</code>(<var>folder</var>)</dt> 
<dd>Lists all the available mailboxes in the <var>folder</var> (<var>string</var>), and returns a <var>table</var> that contains <var>strings</var>, the available mailboxes, and a <var>table</var> that contains <var>strings</var>, the available folders.  </dd> 
<dt><code>list_subscribed</code>(<var>folder</var>)</dt> 
<dd>Lists all the subscribed mailboxes in the <var>folder</var> (<var>string</var>), and returns a <var>table</var> that contains <var>strings</var>, the subscribed mailboxes, and a <var>table</var> that contains <var>strings</var>, the subscribed folders.</dd>
</dl>
<p>The following methods can be used on an account to list mailboxes, using wildcards, in a folder of an account. The ‘*’ wildcard, matches any character and the ‘%’ matches any character except the folder delimiter, i.e. non-recursively:</p>

<dl> 
<dt><code>list_all</code>(<var>folder</var>, <var>mailbox</var>)</dt> 
<dd>Lists all the available mailboxes in the <var>folder</var> (<var>string</var>) with the name <var>mailbox</var> (<var>string</var>), and returns a <var>table</var> that contains <var>strings</var>, the available mailboxes, and a <var>table</var> that contains <var>strings</var>, the available folders. Wildcards may only be used in the <var>mailbox</var> argument.  </dd> 
<dt><code>list_subscribed</code>(<var>folder</var>, <var>mailbox</var>)</dt> 
<dd>Lists all the subscribed mailboxes in the <var>folder</var> (<var>string</var>) with the name <var>mailbox</var> (<var>string</var>), and returns a <var>table</var> that contains <var>strings</var>, the subscribed mailboxes, and a <var>table</var> that contains <var>strings</var>, the subscribed folders. Wildcards may only be used in the <var>mailbox</var> argument.</dd>
</dl>
<p>Examples:</p> <pre>mailboxes, folders = myaccount:list_subscribed('myfolder')
mailboxes, folders = myaccount:list_all('myfolder/mysubfolder', '*')</pre> <h3>MANIPULATING</h3>
<p>The following methods can be used to manipulate mailboxes in an account:</p>

<dl> 
<dt><code>create_mailbox</code>(<var>name</var>)</dt> 
<dd>Creates the <var>name</var> (<var>string</var>) mailbox.  </dd> 
<dt><code>delete_mailbox</code>(<var>name</var>)</dt> 
<dd>Deletes the <var>name</var> (<var>string</var>) mailbox.  </dd> 
<dt><code>rename_mailbox</code>(<var>oldname</var>, <var>newname</var>)</dt> 
<dd>Renames the <var>oldname</var> (<var>string</var>) mailbox to <var>newname</var> (<var>string</var>).  </dd> 
<dt><code>subscribe_mailbox</code>(<var>name</var>)</dt> 
<dd>Subscribes the <var>name</var> (<var>string</var>) mailbox.  </dd> 
<dt><code>unsubscribe_mailbox</code>(<var>name</var>)</dt> 
<dd>Unsubscribes the <var>name</var> (<var>string</var>) mailbox.</dd>
</dl>
<p>Examples:</p> <pre>myaccount:create_mailbox('mymailbox')
myaccount:subscribe_mailbox('mymailbox')
myaccount:unsubscribe_mailbox('myfolder/mymailbox')
myaccount:delete_mailbox('myfolder/mymailbox')</pre> <h2>MAILBOXES</h2>
<p>After an IMAP account has been initialized, mailboxes residing in that account can be accessed simply as elements of the account <var>table</var>:</p> <pre>myaccount.mymailbox</pre> <p>If mailbox names don't only include letters, digits and underscores, or begin with a digit, an alternative form must be used:</p> <pre>myaccount['mymailbox']</pre> <p>A mailbox inside a folder can be only accessed by using the alternative form:</p> <pre>myaccount['myfolder/mymailbox']</pre> <p>The methods that are available for an account (e.g. <code>list_all</code>(), <code>create_mailbox</code>(), etc.) , are considered keywords and must not be used as mailbox names, and the same also applies for any string starting with an underscore, as they are considered reserved.</p> <h3>CHECKING</h3>
<p>The following methods can be used to check the status of a mailbox:</p>

<dl> 
<dt><code>check_status</code>()</dt> 
<dd> <p>The <code>check_status</code>() method gets the current status of a mailbox, and returns four values of <var>number</var> type: the total number of messages, the number of recent messages, the number of unseen messages in the mailbox, and the next UID to be assigned to a new message in the mailbox.</p>  </dd> 
<dt><code>enter_idle</code>()</dt> 
<dd>The <code>enter_idle</code>() method implements the IMAP IDLE (RFC 2177) extension. By using this extension it's not necessary to poll the server for changes to the selected mailbox (i.e. using the <code>check_status</code>() method), but instead the server sends an update when there is a change in the mailbox (e.g. in case of new mail). When the <code>enter_idle</code>() method has been called no more commands in the configuration file are executed until an update is received, at which point the <code>enter_idle</code>() method returns. For the <code>enter_idle</code>() to work, the IDLE extension has to be supported by the IMAP server. <p>The <code>enter_idle</code>() method returns a value of type <var>boolean</var>: “true” if the IDLE extension is supported and there was an update in the mailbox, and “false” if the IDLE extension is not supported, in which case the method returns immediately. When the aforementioned return value was “true”, an additional second value of type <var>string</var> is also returned, indicating the event received from the server, which is useful when the <var>wakeonany</var> option has been enabled.</p> <p>Apart from an event received by the server, the SIGUSR1 or SIGUSR2 signals can also interrupt the IDLE mode at any time, and the execution of the configuration file will then continue from the next line after the <code>enter_idle</code>(). In this case, only the value “true” is returned.</p> </dd>
</dl>
<p>Examples:</p> <pre>exist, unread, unseen, uidnext = myaccount.mymailbox:check_status()
update = myaccount.mymailbox:enter_idle()
update, event = myaccount.mymailbox:enter_idle()</pre> <h3>SEARCHING</h3>
<p>The searching methods in this subsection can be applied to any mailbox. They return a special form of <var>table</var>, that contains the messages that match the searching method. This <var>table</var> can be combined with other <var>tables</var> using logic theory. There are three available operations, that implement logical “or”, logical “and” and logical “not”.</p>
<p>The logical “or” is implemented using the ‘+’ operator:</p> <pre>results = myaccount.mymailbox:is_unseen() +
          myaccount.mymailbox:is_larger(100000)</pre> <p>The logical “and” is implemented using the ‘*’ operator:</p> <pre>results = myaccount.mymailbox:is_unseen() *
          myaccount.mymailbox:is_larger(100000)</pre> <p>The logical “not” is implemented using the ‘-’ operator:</p> <pre>results = myaccount.mymailbox:is_unseen() -
          myaccount.mymailbox:is_larger(100000)</pre> <p>The three logical operators can be combined in the same expression. The logical “and” has higher precedence than the logical “or” and the logical “not”, with the latter two having the same precedence, and parentheses may be used to change this behaviour:</p> <pre>results = myaccount.mymailbox:is_unseen() +
          myaccount.mymailbox:is_larger(100000) *
          myaccount.mymailbox:contain_subject('test')

results = ( myaccount.mymailbox:is_unseen() +
            myaccount.mymailbox:is_larger(100000) ) *
            myaccount.mymailbox:contain_subject('test')</pre> <p>The returned <var>tables</var> of the searching methods can also be stored in variables and then further processed:</p> <pre>unseen = myaccount.mymailbox:is_unseen()
larger = myaccount.mymailbox:is_larger(100000)
subject = myaccount.mymailbox:contain_subject('test')
results = unseen + larger * subject</pre> <p>A composite filter that includes one or more simple rules can be defined:</p> <pre>myfilter = function ()
	       return myaccount.mymailbox:is_unseen() +
	              myaccount.mymailbox:is_larger(100000) *
                      myaccount.mymailbox:contain_subject('test')
           end

results = myfilter()</pre> <p>Composite filters can may be more dynamic by adding arguments:</p> <pre>myfilter = function (mailbox, size, subject)
	       return mailbox:is_unseen() +
                      mailbox:is_larger(size) *
                      mailbox:contain_subject(subject)
           end

results = myfilter(myaccount.mailbox, 100000, 'test')</pre> <p>It is also possible to combine the searching methods in different mailboxes, either at the same or different accounts, for example when the same actions will be executed on messages residing in different mailboxes or accounts.</p> <pre>results = myaccount.mymailbox:is_unseen() +
	  myaccount.myothermailbox:is_larger(100000) +
	  myotheraccount.myothermailbox:contain_subject('test')</pre> <p>And for those that want to know more about the return values of the following methods, it is a <var>table</var> which contains <var>tables</var> with two values: the mailbox (<var>table</var>) the message belongs to, and the message UID (<var>number</var>) which points to the matching message. For examples on iterating these returned tables, or creating new tables of this format (they are actually metatables implementing sets), see the <var>samples/extend.lua</var> file.</p> <pre>{
    { &lt;myaccount.mymailbox&gt;, 1 },
    { &lt;myaccount.mymailbox&gt;, 3 },
    { &lt;myaccount.myothermailbox&gt;, 5 },
    { &lt;myothermailbox.myothermailbox&gt;, 7},
    { ... },
    ...
}</pre> <p>The following method can be used to get all messages in a mailbox:</p>

<dl> 
<dt><code>select_all</code>()</dt> 
<dd>All messages.</dd>
</dl>
<p>The following methods can be used to search for messages that are in a specific state:</p>

<dl> 
<dt><code>is_answered</code>()</dt> 
<dd>Messages that have been answered.  </dd> 
<dt><code>is_deleted</code>()</dt> 
<dd>Messages that are marked for later removal.  </dd> 
<dt><code>is_draft</code>()</dt> 
<dd>Messages that have not completed composition.  </dd> 
<dt><code>is_flagged</code>()</dt> 
<dd>Messages that are flagged for urgent/special attention.  </dd> 
<dt><code>is_new</code>()</dt> 
<dd>Messages that are recently arrived (this session is the first to have been notified about these messages) and have not been read.  </dd> 
<dt><code>is_old</code>()</dt> 
<dd>Messages that are not recently arrived (this session is not the first to have been notified about these messages) and have not been read.  </dd> 
<dt><code>is_recent</code>()</dt> 
<dd>Messages that are recently arrived (this session is the first to have been notified about these messages).  </dd> 
<dt><code>is_seen</code>()</dt> 
<dd>Messages that have been read.  </dd> 
<dt><code>is_unanswered</code>()</dt> 
<dd>Messages that have not been answered.  </dd> 
<dt><code>is_undeleted</code>()</dt> 
<dd>Messages that are not marked for later removal.  </dd> 
<dt><code>is_undraft</code>()</dt> 
<dd>Messages that have completed composition.  </dd> 
<dt><code>is_unflagged</code>()</dt> 
<dd>Messages that are not flagged for urgent/special attention.  </dd> 
<dt><code>is_unseen</code>()</dt> 
<dd>Messages that have not been read.</dd>
</dl>
<p>The following method can be used to search for messages that have a specific keyword flag set:</p>

<dl> 
<dt><code>has_keyword</code>(<var>flag</var>)</dt> 
<dd>Messages with the specified keyword flag (<var>string</var>) set.</dd> 
<dt><code>has_unkeyword</code>(<var>flag</var>)</dt> 
<dd>Messages without the specified keyword flag (<var>string</var>) set.</dd>
</dl>
<p>The following methods can be used to search for messages based on their size:</p>

<dl> 
<dt><code>is_larger</code>(<var>size</var>)</dt> 
<dd>Messages that are larger than the size (<var>number</var>) in octets (bytes).  </dd> 
<dt><code>is_smaller</code>(<var>size</var>)</dt> 
<dd>Messages that are smaller than the size (<var>number</var>) in octets (bytes).</dd>
</dl>
<p>The following methods can be used to search for messages based on their age:</p>

<dl> 
<dt><code>is_newer</code>(<var>age</var>)</dt> 
<dd>Messages that are newer than the <var>age</var> (<var>number</var>) in days.  </dd> 
<dt><code>is_older</code>(<var>age</var>)</dt> 
<dd>Messages that are older than the <var>age</var> (<var>number</var>) in days.</dd>
</dl>
<p>The following methods can be used to search for messages based on their arrival or sent date, in the “day-month-year” form, where day is the day of the month as a decimal number (01-31), month is the abbreviated month ( “Jan”, “Feb”, “Mar”, “Apr”, “May”, “Jun”, “Jul”, “Aug”, “Sep”, “Oct”, “Nov”, “Dec”) and year is the year as decimal number including the century (e.g. 2007):</p>

<dl> 
<dt><code>arrived_before</code>(<var>date</var>)</dt> 
<dd>messages that have arrived earlier than the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.  </dd> 
<dt><code>arrived_on</code>(<var>date</var>)</dt> 
<dd>Messages that have arrived within the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.  </dd> 
<dt><code>arrived_since</code>(<var>date</var>)</dt> 
<dd>Messages that have arrived within or later than the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.  </dd> 
<dt><code>sent_before</code>(<var>date</var>)</dt> 
<dd>Messages that have been sent earlier than the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.  </dd> 
<dt><code>sent_on</code>(<var>date</var>)</dt> 
<dd>Messages that have been sent within the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.  </dd> 
<dt><code>sent_since</code>(<var>date</var>)</dt> 
<dd>Messages that have been sent within or later than the <var>date</var> (<var>string</var>), where <var>date</var> is in the “day-month-year” form.</dd>
</dl>
<p>The following methods can be used to do case-insensitive searching, for messages that contain a specific word or phrase:</p>

<dl> 
<dt><code>contain_bcc</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the “Bcc” header field.  </dd> 
<dt><code>contain_cc</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the “Cc” header field.  </dd> 
<dt><code>contain_from</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the “From” header field.  </dd> 
<dt><code>contain_subject</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the “Subject” header field.  </dd> 
<dt><code>contain_to</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the “To” header field.  </dd> 
<dt><code>contain_field</code>(<var>field</var>, <var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the <var>field</var> (<var>string</var>) header field.  </dd> 
<dt><code>contain_body</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the message body.  </dd> 
<dt><code>contain_message</code>(<var>string</var>)</dt> 
<dd>Messages that contain the <var>string</var> (<var>string</var>) in the message.</dd>
</dl>
<p>The following methods can be used to do case-sensitive searching, for messages that match a specific regular expression pattern. The matching mechanism that is used to support this is based on the Perl-compatible regular expressions (PCRE), and more information about the patterns and modifiers that can be used, is available in the relevant documentation at http://pcre.org/original/doc/html/.</p>
<p>This way of searching is not supported by the IMAP protocol, and this means that what actually happens under the hood, is that the relevant parts of all the messages are downloaded and matched locally. It is therefore recommended to use these methods with meta-searching (see following section), in order to narrow down the set of messages that should be searched, and thus minimize what will be downloaded.</p>
<p>Note that due to Lua using backslash ‘\’ as an escape character for its strings, one has to use double backslashes in order to insert a single backslash inside a regular expression pattern:</p>

<dl> 
<dt><code>match_bcc</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the “Bcc” header field.  </dd> 
<dt><code>match_cc</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the “Cc” header field.  </dd> 
<dt><code>match_from</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the “From” header field.  </dd> 
<dt><code>match_subject</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the “Subject” header field.  </dd> 
<dt><code>match_to</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the “To” header field.  </dd> 
<dt><code>match_field</code>(<var>field</var>, <var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the <var>field</var> (<var>string</var>) header field.  </dd> 
<dt><code>match_header</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the message header.  </dd> 
<dt><code>match_body</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the message body.  </dd> 
<dt><code>match_message</code>(<var>pattern</var>)</dt> 
<dd>Messages that match the regular expression <var>pattern</var> (<var>string</var>) in the message.</dd>
</dl>
<p>The following method can be used to search for messages using user queries based on the IMAP specification (RFC 3501 Section 6.4.4):</p>

<dl> 
<dt><code>send_query</code>(<var>criteria</var>)</dt> 
<dd>Searches messages by sending an IMAP search query as described in the search <var>criteria</var> (<var>string</var>).</dd>
</dl>
<p>Examples:</p> <pre>results = myaccount.mymailbox:select_all()
results = myaccount.mymailbox:is_new()
results = myaccount.mymailbox:is_recent()
results = myaccount.mymailbox:is_larger(100000)
results = myaccount.mymailbox:is_older(10)
results = myaccount.mymailbox:has_keyword('MyFlag')
results = myaccount.mymailbox:arrived_before('01-Jan-2007')
results = myaccount.mymailbox:sent_since('01-Jan-2007')
results = myaccount.mymailbox:contain_subject('test')
results = myaccount.mymailbox:contain_field('Sender', 'user@host')
results = myaccount.mymailbox:contain_body('hello world')
results = myaccount.mymailbox:match_from('.*(user1|user2)@host')
results = myaccount.mymailbox:send_query('ALL')

results = myaccount['mymailbox']:is_new()
results = myaccount['myfolder/mymailbox']:is_recent()</pre> <h2>RESULTS</h2>
<p>After one of more searching methods have been applied to one or more mailboxes, the result contains all the necessary information, such as which messages matched in which mailboxes. Using this result these messages can be either searched further or processed in various way.</p> <h3>META-SEARCHING</h3>
<p>The results of the searching methods can be searched further on in the same way as searching is done in mailboxes. The difference is that instead of doing the search in the whole mailbox, ie. in all the messages, it is instead done only to those messages that were returned in a previous search.</p>
<p>Examples:</p> <pre>results:match_message('^[Hh]ello world!?$')
myaccount.mymailbox:is_new():match_body('^[Ww]orld, hello!?$')</pre> <h3>PROCESSING</h3>
<p>The processing methods are applied to the results that searching returned.</p>
<p>The following method can be used to delete messages in a mailbox:</p>

<dl> 
<dt><code>delete_messages</code>()</dt> 
<dd>Deletes the messages that matched.</dd>
</dl>
<p>The following methods can be used to copy and move messages in a mailbox at the same or different accounts. If the destination mailbox is in a different account than the source mailbox, then the messages are downloaded and then uploaded to the destination:</p>

<dl> 
<dt><code>copy_messages</code>(<var>destination</var>)</dt> 
<dd>Copies the messages to the <var>destination</var>, which is a mailbox at an account.  </dd> 
<dt><code>move_messages</code>(<var>destination</var>)</dt> 
<dd>Moves the messages to the <var>destination</var>, which is a mailbox at an account.</dd>
</dl>
<p>The following methods can be used to mark messages in a mailbox:</p>

<dl> 
<dt><code>mark_answered</code>()</dt> 
<dd>Marks the messages as answered.  </dd> 
<dt><code>mark_deleted</code>()</dt> 
<dd>Marks the messages for later removal.  </dd> 
<dt><code>mark_draft</code>()</dt> 
<dd>Marks the messages as draft.  </dd> 
<dt><code>mark_flagged</code>()</dt> 
<dd>Marks the messages for urgent/special attention.  </dd> 
<dt><code>mark_seen</code>()</dt> 
<dd>Marks the messages as read.  </dd> 
<dt><code>unmark_answered</code>()</dt> 
<dd>Unmarks the messages that have been marked as answered.  </dd> 
<dt><code>unmark_deleted</code>()</dt> 
<dd>Unmarks the messages that have been marked for later removal.  </dd> 
<dt><code>unmark_draft</code>()</dt> 
<dd>Unmarks the messages that have been marked as draft.  </dd> 
<dt><code>unmark_flagged</code>()</dt> 
<dd>Unmarks the messages that have been marked for urgent/special attention.  </dd> 
<dt><code>unmark_seen</code>()</dt> 
<dd>Unmarks the messages that have been marked as read.</dd>
</dl>
<p>The following methods can be used to flag messages in a mailbox. The standard system flags are “\Answered”, “\Deleted”, “\Draft”, “\Flagged”, “\Seen”, while, if the server supports it, new user keywords may be defined:</p>

<dl> 
<dt><code>add_flags</code>(<var>flags</var>)</dt> 
<dd>Adds the <var>flags</var> (<var>table</var> that contains <var>strings</var>) to the messages.  </dd> 
<dt><code>remove_flags</code>(<var>flags</var>)</dt> 
<dd>Removes the <var>flags</var> (<var>table</var> that contains <var>strings</var>) from the messages.  </dd> 
<dt><code>replace_flags</code>(<var>flags</var>)</dt> 
<dd>Replaces the <var>flags</var> (<var>table</var> that contains <var>strings</var>) of the messages.</dd>
</dl>
<p>Examples:</p> <pre>results:delete_messages()
results:copy_messages(myaccount.myothermailbox)
results:move_messages(myotheraccount.mymailbox)
results:mark_seen()
results:unmark_flagged()
results:add_flags({ 'MyFlag', '\\Seen' })
results:remove_flags({ '\\Seen' })

results:move_messages(myotheraccount['myfolder/mymailbox'])</pre> <h2>MESSAGES</h2>
<p>The messages that are residing in any mailbox can also be accessed, as a whole or in parts. Messages can be accessed using their unique identifier (UID):</p> <pre>myaccount.mymailbox[22]</pre> <p>The UIDs of messages the user is interested in, are gained from the results of searching:</p> <pre>results = account.INBOX:is_unseen()
for _, message in ipairs(results) do
    mailbox, uid = table.unpack(message)
    header = mailbox[uid]:fetch_header()
end</pre> <h3>FETCHING</h3>
<p>The following methods can be used to fetch parts of messages. The methods return a <var>string</var>. The downloaded message parts are cached locally, so they can be reused inside the same program session:</p>

<dl> 
<dt><code>fetch_message</code>()</dt> 
<dd>Fetches the header and body of the message.  </dd> 
<dt><code>fetch_header</code>()</dt> 
<dd>Fetches the header of the message.  </dd> 
<dt><code>fetch_body</code>()</dt> 
<dd>Fetches the body of the messages.  </dd> 
<dt><code>fetch_field</code>(<var>field</var>)</dt> 
<dd>Fetches the specified header <var>field</var> (<var>string</var>) of the message.  </dd> 
<dt><code>fetch_part</code>(<var>part</var>)</dt> 
<dd>Fetches the specified <var>part</var> (<var>string</var>) of the message.</dd>
</dl>
<p>The following methods can be used to fetch details about the state of a message:</p>

<dl> 
<dt><code>fetch_flags</code>()</dt> 
<dd>Fetches the flags of the message. Returns a <var>table</var> of <var>strings</var>.  </dd> 
<dt><code>fetch_date</code>()</dt> 
<dd>Fetches the internal date of the message. Returns a <var>string</var>.  </dd> 
<dt><code>fetch_size</code>()</dt> 
<dd>Fetches the size of the message. Returns a <var>number</var>.  </dd> 
<dt><code>fetch_structure</code>()</dt> 
<dd>Fetches the body structure of the message. Returns a <var>table</var> that has as keys the parts of the message, and as values a <var>table</var> that has one mandatory element, the type (<var>string</var>) of the part, and three optional elements, the size (<var>number</var>), name (<var>string</var>) and encoding (<var>string</var>) of the part.</dd>
</dl> <h3>APPENDING</h3>
<p>The following methods can be used to append a message to a mailbox:</p>

<dl> 
<dt><code>append_message</code>(<var>message</var>)</dt> 
<dd>Appends the <var>message</var> (<var>string</var>) to the mailbox.  </dd> 
<dt><code>append_message</code>(<var>message</var>, <var>flags</var>, <var>date</var>)</dt> 
<dd>Appends the <var>message</var> (<var>string</var>) to the mailbox, setting the specified <var>flags</var> (<var>table</var> of <var>strings</var>), as returned by <code>fetch_flags</code>(), and <var>date</var> (<var>string</var>), as returned by <code>fetch_date</code>().</dd>
</dl>
<p>Examples:</p> <pre>myaccount.mymailbox[2]:fetch_message()
myaccount.mymailbox[3]:fetch_field('subject')
myaccount.mymailbox[5]:fetch_part('1.1')

myaccount['mymailbox'][7]:fetch_message()
myaccount['myfolder/mymailbox'][11]:fetch_message()

myaccount.mymailbox:append_message(message)</pre> <h2>FUNCTIONS</h2>
<p>The following auxiliary functions are also available for convenience:</p>

<dl> 
<dt><code>form_date</code>(<var>days</var>)</dt> 
<dd>Forms a date in “day-month-year” format that the system had before the number of <var>days</var> (<var>number</var>), and returns it as a <var>string</var>.  </dd> 
<dt><code>get_password</code>(<var>prompt</var>)</dt> 
<dd>Displays the specified <var>prompt</var> (<var>string</var>), and reads a password, while character echoing is turned off. Returns that password as a <var>string</var>.  </dd> 
<dt><code>become_daemon</code>(<var>interval</var>, <var>commands</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>become_daemon</code>(<var>interval</var>, <var>commands</var>, <var>nochdir</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>become_daemon</code>(<var>interval</var>, <var>commands</var>, <var>nochdir</var>, <var>noclose</var>)</dt> 
<dd>Detaches the program from the controlling terminal and runs it in the background as system daemon. The program will then repeatedly poll at the specified <var>interval</var> (<var>number</var>) in seconds. Each time the program wakes up, the <var>commands</var> (<var>function</var>) are executed. <p>If <var>nochdir</var> (<var>boolean</var>) is “true”, the current working directory is not changed to the root directory (/).</p> <p>If <var>noclose</var> (<var>boolean</var>) is “true”, the standard input, standard output and standard error are not redirected to /dev/null.</p>  </dd> 
<dt><code>pipe_to</code>(<var>command</var>, <var>data</var>)</dt> 
<dd>Executes the system's <var>command</var> (<var>string</var>) and sends the <var>data</var> (<var>string</var>) to the standard input channel of the subprocess. Returns a <var>number</var>, the exit status of the child process.  </dd> 
<dt><code>pipe_from</code>(<var>command</var>)</dt> 
<dd>Executes the system's <var>command</var> (<var>string</var>) and retrieves the data from the standard output channel of the subprocess. Returns a <var>number</var>, the exit status of the child process, and a <var>string</var>, the output of the child process.  </dd> 
<dt><code>regex_search</code>(<var>pattern</var>, <var>string</var>)</dt> 
<dd>Implements Perl-compatible regular expressions (PCRE). The <var>pattern</var> (<var>string</var>) is a PCRE pattern. The <var>string</var> (<var>string</var>) is the subject string in which the pattern is matched against. Returns at least a <var>boolean</var>, that denotes if the match was successful, and any captures which are of <var>string</var> type. Note that due to Lua using backslash ‘\’ as an escape character for its strings, one has to use double backslashes in order to insert a single backslash inside a regular expression pattern. For more information on PCRE see http://pcre.org/original/doc/html/.  </dd> 
<dt><code>sleep</code>(<var>interval</var>)</dt> 
<dd>Delay for the specified <var>interval</var> (<var>number</var>) in seconds.  </dd> 
<dt><code>recover</code>(<var>commands</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>recover</code>(<var>commands</var>, <var>retries</var>)</dt> 
<dd>Protects the <var>commands</var> (<var>function</var>) executed from raising an error. Whenever an error is raised, it sleeps for a few seconds (using exponential backoff up to some upper limit), and then re-executes the <var>commands</var> (<var>function</var>) from start. <p>If the maximum count of <var>retries</var> (<var>number</var>) is specified, it will retry up to the specified number of times, otherwise it will never give up.</p> <p>Returns the status code of the execution as the first result, “true” if it succeeded or “false” if it failed. If it succeeded, it returns all values the <var>commands</var> (<var>function</var>) returned as additional results. If it failed, it returns the error as an additional result.</p> </dd>
</dl>
<p>Examples:</p> <pre>date = form_date(14)
password = get_password('Enter password: ')
become_daemon(600, myfunction)
status = pipe_to('mycommandline', 'mydata')
status, data = pipe_from('mycommandline')
success, capture = regex_search('^(?i)pcre: (\\w)$', 'mystring')
sleep(300)
recover(myfunction, 5)

</pre><p>For more examples, see the samples/extend.lua file.</p><h2>EXAMPLES</h2>
<p>See samples/config.lua and samples/extend.lua in the source code distribution.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>HOME</code></dt> 
<dd>User's home directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-imapfilter/">imapfilter</a>(1)</p>
