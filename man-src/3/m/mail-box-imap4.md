---
title: "Mail::Box::IMAP4(3)"
name: "mail-box-imap4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-imap4/"
description: "Mail::Box::IMAP4 – handle IMAP4 folders as client"
---

<p>Mail::Box::IMAP4 – handle IMAP4 folders as client</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::IMAP4
   is a Mail::Box::Net
   is a Mail::Box
   is a Mail::Reporter
 Mail::Box::IMAP4 is extended by
   Mail::Box::IMAP4s
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $url = 'imap4://user:passwd@host:port/INBOX';
  my $url = 'imap://user:passwd@host:port/INBOX';
  use Mail::Box::IMAP4;
  my $folder = Mail::Box::IMAP4-&gt;new(folder =&gt; $url, ...);
  use Mail::Box::Manager;
  my $mgr    = Mail::Box::Manager-&gt;new;
  my $folder = $msg-&gt;open($url, retry =&gt; 3, interval =&gt; 5);</code></pre><h2>DESCRIPTION</h2>
<p>Maintain a folder which has its messages stored on a remote server. The communication between the client application and the server is implemented using the IMAP4 protocol. See also Mail::Server::IMAP4.</p>
<p><b>Be aware:</b> This module versions 4.0 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read <i>https://github.com/markov2/perl5-Mail-Box/wiki/</i> <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>This class uses Mail::Transport::IMAP4 to hide the transport of information, and focusses solely on the correct handling of messages within a IMAP4 folder. More than one IMAP4 folder can be handled by one single IMAP4 connection.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Net.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Box::Net.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>@{}</b> use as ARRAY</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Box</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Net.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>The &quot;new&quot; can have many %options. Not only the ones listed here below, but also all the %options for <b>Mail::Transport::IMAP4::new()</b> can be passed. <p>The default depends on the value of new(cache_head).</p> <p>Without folder name, no folder is selected. Only few methods are available now, for instance <b>listSubFolders()</b> to get the top-level folder names. Usually, the folder named &quot;INBOX&quot; will be present. Improves base, see &quot;Constructors&quot; in Mail::Box</p>  <pre> -Option           --Defined in     --Default
  access             Mail::Box        'r'
  body_delayed_type  Mail::Box        Mail::Message::Body::Delayed
  body_type          Mail::Box        Mail::Message::Body::Lines
  cache_body                          NO
  cache_head                          NO or DELAY
  cache_labels                        NO or DELAY
  coerce_options     Mail::Box        +[]
  create             Mail::Box        false
  extract            Mail::Box        10240
  field_type         Mail::Box        undef
  fix_headers        Mail::Box        false
  folder             Mail::Box        /
  folderdir          Mail::Box        &lt;network location&gt;
  head_delayed_type  Mail::Box        Mail::Message::Head::Delayed
  head_type          Mail::Box        Mail::Box::IMAP4::Head or Mail::Message::Head::Complete
  join_connection                     true
  keep_dups          Mail::Box        false
  lock_file          Mail::Box        undef
  lock_timeout       Mail::Box        1 hour
  lock_type          Mail::Box        'NONE'
  lock_wait          Mail::Box        10 seconds
  locker             Mail::Box        undef
  manager            Mail::Box        undef
  message_type       Mail::Box        Mail::Box::IMAP4::Message
  multipart_type     Mail::Box        Mail::Message::Body::Multipart
  password           Mail::Box::Net   undef
  remove_when_empty  Mail::Box        &lt;false&gt;
  save_on_exit       Mail::Box        true
  server_name        Mail::Box::Net   undef
  server_port        Mail::Box::Net   143
  transporter                         Mail::Transport::IMAP4
  trusted            Mail::Box        &lt;false&gt;
  username           Mail::Box::Net   undef
    </pre> </dd>
</dl> <dl> 
<dt>access =&gt; $mode</dt> 
 
<dt>body_delayed_type =&gt; CLASS</dt> 
 
<dt>body_type =&gt; CLASS|CODE</dt> 
 
<dt>cache_body =&gt; 'NO'|'YES'|'DELAY'</dt> 
<dd>Body objects are immutable, but may still cached or not. In common case, the body of a message is requested via <b>Mail::Message::body()</b> or <b>Mail::Message::decoded()</b>. This returns a handle to a body object. You may decide whether that body object can be reused or not. &quot;NO&quot; means: retrieve the data each time again, &quot;YES&quot; will cache the body data, &quot;DELAY&quot; will send the whole message when the folder is closed.  <pre>  [local cache]  [write]
 NO         no           no
 YES        yes          no
 DELAY      yes          yes
    </pre> </dd> 
<dt>cache_head =&gt; 'NO'|'PARTIAL'|'DELAY'</dt> 
<dd>For a read-only folder, &quot;DELAY&quot; is the default, otherwise &quot;NO&quot; is chosen. The four configuration parameter have subtile consequences. To start with a table:  <pre>  [local cache]  [write]  [default head_type]
 NO         no           no     Mail::Box::IMAP4::Head
 PARTIAL    yes          no     Mail::Box::IMAP4::Head
 DELAY      yes          yes    Mail::Message::Head::Complete
    </pre> <p>The default &quot;head_type&quot; is Mail::Box::IMAP4::Head, the default &quot;cached_head_type&quot; is Mail::Message::Head::Complete.</p> <p>Having a local cache means that a lookup for a field is first done in a local data-structure (which extends Mail::Message::Head::Partial), and only on the remote server if it was not found. This is dangerous, because your locally cached data can be out-of-sync with the server. However, it may give you a nice performance benefit.</p> <p>&quot;DELAY&quot; will always collect the whole header for you. This is required when you want to look for Resent Groups (See Mail::Message::Head::ResentGroup) or other field order dependent header access. A Mail::Message::Head::Delayed will be created first.</p> </dd> 
<dt>cache_labels =&gt; 'NO'|'WRITE'|'DELAY'</dt> 
<dd>When labels from a message are received, these values can be kept. However, this imposes dangers where the server's internal label storage may get out of sync with your data. <p>With &quot;NO&quot;, no caching will take place (but the performance will be worse). With &quot;WRITE&quot;, all label access will be cached, but written to the server as well. Both &quot;NO&quot; and &quot;WRITE&quot; will update the labels on the served, even when the folder was opened read-only. &quot;DELAY&quot; will not write the changed information to the server, but delay that till the moment that the folder is closed. It only works when the folder is opened read/write or write is enforced.</p> <p>The default is &quot;DELAY&quot; for folders which where opened read-only. This means that you still can force an update with close(write). For folders which are opened read-write, the default is the safeset setting, which is &quot;NO&quot;.</p> </dd> 
<dt>coerce_options =&gt; ARRAY</dt> 
 
<dt>create =&gt; BOOLEAN</dt> 
 
<dt>extract =&gt; INTEGER|CODE|METHOD|'LAZY'|'ALWAYS'</dt> 
 
<dt>field_type =&gt; CLASS</dt> 
 
<dt>fix_headers =&gt; BOOLEAN</dt> 
 
<dt>folder =&gt; $name</dt> 
 
<dt>folderdir =&gt; $directory</dt> 
 
<dt>head_delayed_type =&gt; CLASS</dt> 
 
<dt>head_type =&gt; CLASS</dt> 
 
<dt>join_connection =&gt; BOOLEAN</dt> 
<dd>Within this Mail::Box::IMAP4 class is registered which transporters are already in use, i.e. which connections to the IMAP server are already in established. When this option is set, multiple folder openings on the same server will try to reuse one connection.</dd> 
<dt>keep_dups =&gt; BOOLEAN</dt> 
 
<dt>lock_file =&gt; $file</dt> 
 
<dt>lock_timeout =&gt; $seconds</dt> 
 
<dt>lock_type =&gt; CLASS|STRING|ARRAY</dt> 
 
<dt>lock_wait =&gt; $seconds</dt> 
 
<dt>locker =&gt; OBJECT</dt> 
 
<dt>manager =&gt; $manager</dt> 
 
<dt>message_type =&gt; CLASS</dt> 
 
<dt>multipart_type =&gt; CLASS</dt> 
 
<dt>password =&gt; $password</dt> 
 
<dt>remove_when_empty =&gt; BOOLEAN</dt> 
 
<dt>save_on_exit =&gt; BOOLEAN</dt> 
 
<dt>server_name =&gt; $host</dt> 
 
<dt>server_port =&gt; $number</dt> 
 
<dt>transporter =&gt; $object|$class</dt> 
<dd>The name of the $class which will interface with the connection. When you implement your own extension to Mail::Transport::IMAP4, you can either specify a fully instantiated transporter $object, or the name of your own $class. When an $object is given, most other options will be ignored.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
 
<dt>username =&gt; $username</dt> 

</dl> <p>» example:</p>

<pre>  my $imap   = Mail::Box::IMAP4-&gt;new(username =&gt; 'myname',
     password =&gt; 'mypassword', server_name =&gt; 'imap.xs4all.nl');
  my $url    = 'imap4://user:password@imap.xs4all.nl';
  my $imap   = $mgr-&gt;open($url);
  my $client = Mail::IMAPClient-&gt;new(...);
  my $imap   = Mail::Box::IMAP4-&gt;new(imap_client =&gt; $client);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>fixHeaders</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>folderdir</b>( [$directory] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>isTrusted</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>removeEmpty</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box</dd>
</dl> <h3>The folder</h3>
<p>Extends &quot;The folder&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>addMessage</b>($message, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>addMessages</b>(@messages)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$class-&gt;<b>appendMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>close</b>(%options)</dt> 
<dd>Close the folder. In the case of IMAP, more than one folder can use the same connection, therefore, closing a folder does not always close the connection to the server. Only when no folder is using the connection anymore, a logout will be invoked by <b>Mail::Transport::IMAP4::DESTROY()</b> Improves base, see &quot;The folder&quot; in Mail::Box  <pre> -Option      --Defined in     --Default
  force         Mail::Box        false
  save_deleted  Mail::Box        false
  write         Mail::Box        'MODIFIED'
    </pre> </dd>
</dl> <dl> 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>save_deleted =&gt; BOOLEAN</dt> 
 
<dt>write =&gt; 'ALWAYS'|'NEVER'|'MODIFIED'</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>copyTo</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>delete</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>update</b>(%options)</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>url</b>()</dt> 
<dd>Inherited, see &quot;The folder&quot; in Mail::Box</dd>
</dl> <h3>Folder flags</h3>
<p>Extends &quot;Folder flags&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>access</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>writable</b>()</dt> 
<dd>Inherited, see &quot;Folder flags&quot; in Mail::Box</dd>
</dl> <h3>The messages</h3>
<p>Extends &quot;The messages&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>current</b>( [$number|$message|$message_id] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>find</b>($message_id)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>findFirstLabeled</b>( $label, [BOOLEAN, [\@msgs]] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>message</b>( $index, [$message] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageId</b>( $message_id, [$message] )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messageIds</b>()</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>messages</b>( &lt;'ALL'|$range|'ACTIVE'|'DELETED'|$label| !$label|$filter&gt; )</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>nrMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>scanForMessages</b>($message, $message_ids, $timespan, $window)</dt> 
<dd>Inherited, see &quot;The messages&quot; in Mail::Box</dd>
</dl> <h3>Sub-folders</h3>
<p>Extends &quot;Sub-folders&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$any-&gt;<b>listSubFolders</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>nameOfSubFolder</b>( $subname, [$parentname] )</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openRelatedFolder</b>(%options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>openSubFolder</b>($subname, %options)</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>topFolderWithMessages</b>()</dt> 
<dd>Inherited, see &quot;Sub-folders&quot; in Mail::Box</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>body</b>( [$body] )</dt> 
 
<dt>$obj-&gt;<b>coerce</b>($message, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$any-&gt;<b>create</b>($folder, %options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Box::Net</dd> 
<dt>$obj-&gt;<b>createTransporter</b>($class, %options)</dt> 
<dd>Create a transporter object (an instance of Mail::Transport::IMAP4), where $class defines the exact object type. As %options, everything which is acceptable to a transporter initiation can be used (see <b>Mail::Transport::IMAP4::new()</b>.  <pre> -Option         --Default
  join_connection  true
    </pre> </dd>
</dl> <dl> 
<dt>join_connection =&gt; BOOLEAN</dt> 
<dd>See new(join_connection). When &quot;false&quot;, the connection will never be shared with other IMAP mail boxes.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>determineBodyType</b>($message, $head)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>fetch</b>( &lt;$messages|$selection&gt;, $info )</dt> 
<dd>Low-level data retreival about one or more messages via IMAP4 from the remote server. Some of this data may differ from the information which is stored in the message objects which are created by MailBox, so you should avoid the use of this method for your own purposes. The IMAP implementation provides some wrappers around this, providing the correct behavior. <p>An ARRAY of $messages may be specified or some message $selection, acceptable to <b>Mail::Box::messages()</b>. Examples of the latter are 'ALL', 'DELETED', or &quot;spam&quot; (messages labelled to contain spam).</p> <p>The $info contains one or more attributes as defined by the IMAP protocol. You have to read the full specs of the related RFCs to see these.</p> </dd> 
<dt>$class-&gt;<b>foundIn</b>( [$foldername], %options )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>getHead</b>($message)</dt> 
<dd>Read the header for the specified message from the remote server. &quot;undef&quot; is returned in case the message disappeared.</dd> 
<dt>$obj-&gt;<b>getHeadAndBody</b>($message)</dt> 
<dd>Read all data for the specified message from the remote server. Return head and body of the mesasge as list, or an empty list if the $message disappeared from the server.</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>( [&lt;STRING|'CR'|'LF'|'CRLF'&gt;] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>locker</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>read</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>readMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>storeMessage</b>($message)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>toBeThreaded</b>($messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>toBeUnthreaded</b>($messages)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>transporter</b>( [$object] )</dt> 
<dd>Returns the object which is the interface to the IMAP4 protocol handler. The IMAP4 handler has the current folder selected. When an $object is specified, it is set to be the transporter from that moment on. The $object must extend Mail::Transport::IMAP4.</dd> 
<dt>$obj-&gt;<b>updateMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box</dd> 
<dt>$obj-&gt;<b>write</b>(%options)</dt> 
<dd>The IMAP protocol usually writes the data immediately to the remote server, because that's what the protocol wants. However, some options to <b>new()</b> may delay that to boost performance. This method will, when the folder is being closed, write that info after all. Improves base, see &quot;Internals&quot; in Mail::Box  <pre> -Option      --Defined in     --Default
  force         Mail::Box        false
  save_deleted  Mail::Box        false
    </pre> </dd>
</dl> <dl> 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>save_deleted =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>writeMessages</b>(%options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Box  <pre> -Option     --Defined in     --Default
  messages     Mail::Box        &lt;required&gt;
  transporter                   &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>messages =&gt; ARRAY</dt> 
 
<dt>transporter =&gt; OBJECT</dt> 

</dl>  <h3>Other methods</h3>
<p>Extends &quot;Other methods&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$any-&gt;<b>timespan2seconds</b>($time)</dt> 
<dd>Inherited, see &quot;Other methods&quot; in Mail::Box</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Net.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Box::Net.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: cannot find head back for $id in $folder.</dt> 
<dd>The header was read before, but now seems empty: the IMAP4 server does not produce the header lines anymore. Cast by getHeadAndBody()</dd> 
<dt>Warning: cannot read body for $id in $folder.</dt> 
<dd>The header of the message was retrieved from the IMAP4 server, but the body is not read, for an unknown reason. Cast by getHeadAndBody()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: copying failed for one message.</dt> 
<dd>For some reason, for instance disk full, removed by external process, or read-protection, it is impossible to copy one of the messages. Copying will proceed for the other messages. Cast by copyTo()</dd> 
<dt>Error: couldn't select IMAP4 folder $name.</dt> 
<dd>Cast by transporter()</dd> 
<dt>Error: destination folder $name is not writable.</dt> 
<dd>The folder where the messages are copied to is not opened with write access (see new(access)). This has no relation with write permission to the folder which is controlled by your operating system. Cast by copyTo()</dd> 
<dt>Warning: different messages with id $msgid.</dt> 
<dd>The message id is discovered more than once within the same folder, but the content of the message seems to be different. This should not be possible: each message must be unique. Cast by messageId()</dd> 
<dt>Warning: folder $name not deleted: not writable.</dt> 
<dd>The folder must be opened with write access via new(access), otherwise removing it will be refused. So, you may have write-access according to the operating system, but that will not automatically mean that this &quot;delete&quot; method permits you to. The reverse remark is valid as well. Cast by delete()</dd> 
<dt>Notice: impossible to keep deleted messages in IMAP folder $name.</dt> 
<dd>Some folder type have a 'deleted' flag which can be stored in the folder to be performed later. The folder keeps that knowledge even when the folder is rewritten. Well, IMAP4 cannot play that trick. Cast by write()</dd> 
<dt>Error: invalid timespan '$span'.</dt> 
<dd>The string does not follow the strict rules of the time span syntax which is permitted as parameter. Cast by timespan2seconds()</dd> 
<dt>Warning: message $id disappeared from $folder.</dt> 
<dd>Trying to get the specific message from the server, but it appears to be gone. Cast by getHeadAndBody()</dd> 
<dt>Warning: message {id} disappeared from {folder}.</dt> 
<dd>Trying to get the specific message from the server, but it appears to be gone. Cast by getHead()</dd> 
<dt>Warning: message-id '$msgid' does not contain a domain.</dt> 
<dd>According to the RFCs, message-ids need to contain a unique random part, then an &quot;@&quot;, and then a domain name. This is made to avoid the creation of two messages with the same id. The warning emerges when the &quot;@&quot; is missing from the string. Cast by messageId()</dd> 
<dt>Error: no IMAP4 transporter configured.</dt> 
<dd>Cast by transporter()</dd> 
<dt>Error: you cannot add a message which is already part of a folder to a new one. Please use moveTo or copyTo.</dt> 
<dd>Cast by addMessage()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
