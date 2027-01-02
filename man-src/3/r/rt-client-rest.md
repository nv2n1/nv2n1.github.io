---
title: "RT::Client::REST(3)"
name: "rt-client-rest"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest/"
description: "RT::Client::REST – Client for RT using REST API"
---

<p>RT::Client::REST – Client for RT using REST API</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  use Try::Tiny;
  use RT::Client::REST;
  my $rt = RT::Client::REST-&gt;new(
    server =&gt; 'http://example.com/rt',
    timeout =&gt; 30,
  );
  try {
    $rt-&gt;login(username =&gt; $user, password =&gt; $pass);
  }
  catch {
    if ($_-&gt;isa('Exception::Class::Base') {
      die "problem logging in: ", shift-&gt;message;
    }
  };
  try {
    # Get ticket #10
    $ticket = $rt-&gt;show(type =&gt; 'ticket', id =&gt; 10);
  }
  catch {
    if ($_-&gt;isa('RT::Client::REST::UnauthorizedActionException')) {
      print "You are not authorized to view ticket #10\n";
    }
    if ($_-&gt;isa('RT::Client::REST::Exception')) {
      # something went wrong.
    }
  };</code></pre><h2>DESCRIPTION</h2>
<p><b>RT::Client::REST</b> is <b>/usr/bin/rt</b> converted to a Perl module. I needed to implement some RT interactions from my application, but did not feel that invoking a shell command is appropriate. Thus, I took <b>rt</b> tool, written by Abhijit Menon-Sen, and converted it to an object-oriented Perl module.</p> <h2>USAGE NOTES</h2>
<p>This API mimics that of 'rt'. For a more OO-style APIs, please use RT::Client::REST::Object-derived classes: RT::Client::REST::Ticket and RT::Client::REST::User. not implemented yet).</p> <h2>METHODS</h2>
<dl> 
<dt>new ()</dt> 
<dd>The constructor can take these options (note that these can also be called as their own methods):</dd>
</dl> <dl> 
<dt><b>server</b></dt> 
<dd><b>server</b> is a URI pointing to your RT installation. <p>If you have already authenticated against RT in some other part of your program, you can use <b>_cookie</b> parameter to supply an object of type <b>HTTP::Cookies</b> to use for credentials information.</p> </dd> 
<dt><b>timeout</b></dt> 
<dd><b>timeout</b> is the number of seconds HTTP client will wait for the server to respond. Defaults to LWP::UserAgent's default timeout, which is 180 seconds (please check LWP::UserAgent's documentation for accurate timeout information).</dd> 
<dt><b>basic_auth_cb</b></dt> 
<dd>This callback is to provide the HTTP client (based on LWP::UserAgent) with username and password for basic authentication. It takes the same arguments as get_basic_credentials() of LWP::UserAgent and returns username and password:  <pre>  $rt-&gt;basic_auth_cb( sub {
    my ($realm, $uri, $proxy) = @_;
    # do some evil things
    return ($username, $password);
  }
    </pre> </dd> 
<dt><b>user_agent_args</b></dt> 
<dd>A hashref which will be passed to the user agent's constructor for maximum flexibility.</dd> 
<dt><b>user_agent</b></dt> 
<dd>Accessor to the user_agent object.</dd> 
<dt><b>logger</b></dt> 
<dd>A logger object. It should be able to <b>debug()</b>, <b>info()</b>, <b>warn()</b> and <b>error()</b>. It is not widely used in the code (yet), and so it is mostly useful for development. <p>Something like this will get you started:</p>  <pre>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
    outputs =&gt; [ [ 'Screen', min_level =&gt; 'debug' ] ],
  );
  my $rt = RT::Client::REST-&gt;new(
    server =&gt; ... etc ...
    logger =&gt; $log
  );
    </pre> </dd> 
<dt><b>verbose_errors</b></dt> 
<dd>On user-agent errors, report some more information about what is going wrong. Defaults are pretty laconic about the &quot;Malformed RT response&quot;.</dd>
</dl> 
<dl> 
<dt>login (username =&gt; 'root', password =&gt; 'password') =item login (my_userfield =&gt; 'root', my_passfield =&gt; 'password')</dt> 
<dd>Log in to RT. Throws an exception on error. <p>Usually, if the other side uses basic HTTP authentication, you do not have to log in, but rather provide HTTP username and password instead. See <b>basic_auth_cb</b> above.</p> </dd> 
<dt>show (type =&gt; $type, id =&gt; $id)</dt> 
<dd>Return a reference to a hash with key-value pair specifying object $id of type $type. The keys are the names of RT's fields. Keys for custom fields are in the form of &quot;CF.{CUST_FIELD_NAME}&quot;.</dd> 
<dt>edit (type =&gt; $type, id =&gt; $id, set =&gt; { status =&gt; 1 })</dt> 
<dd>Set fields specified in parameter <b>set</b> in object $id of type $type.</dd> 
<dt>create (type =&gt; $type, set =&gt; \%params, text =&gt; $text)</dt> 
<dd>Create a new object of type <b>$type</b><b></b> and set initial parameters to <b></b><b>%params</b><b></b>. For a ticket object, 'text' parameter can be supplied to set the initial text of the ticket. Returns numeric ID of the new object. If numeric ID cannot be parsed from the response, <b>RT::Client::REST::MalformedRTResponseException</b> is thrown.</dd> 
<dt>search (type =&gt; $type, query =&gt; $query, format =&gt; $format, %opts)</dt> 
<dd>Search for object of type $type by using query $query. For example:  <pre>  # Find all stalled tickets
  my @ids = $rt-&gt;search(
    type =&gt; 'ticket',
    query =&gt; &quot;Status = 'stalled'&quot;,
  );
    </pre> <p>%opts is a list of key-value pairs:</p> </dd>
</dl> <dl> 
<dt><b>orderby</b></dt> 
<dd>The value is the name of the field you want to sort by. Plus or minus sign in front of it signifies ascending order (plus) or descending order (minus). For example:  <pre>  # Get all stalled tickets in reverse order:
  my @ids = $rt-&gt;search(
    type =&gt; 'ticket',
    query =&gt; &quot;Status = 'stalled'&quot;,
    orderby =&gt; '-id',
  );
    </pre> </dd>
</dl> <p>By default, &quot;search&quot; returns the list of numeric IDs of objects that matched your query. You can then use these to retrieve object information using show() method:</p>

<pre>  my @ids = $rt-&gt;search(
    type =&gt; 'ticket',
    query =&gt; &quot;Status = 'stalled'&quot;,
  );
  for my $id (@ids) {
    my ($ticket) = $rt-&gt;show(type =&gt; 'ticket', id =&gt; $id);
    say &quot;Subject: &quot;, $ticket-&gt;{Subject}
  }
</pre>
<p>&quot;search&quot; can return a list of lists of ID and Subject when asked for format 's'.</p>

<pre>  my @results = $rt-&gt;search(
    type =&gt; 'ticket',
    query =&gt; &quot;Status = 'stalled'&quot;,
    format =&gt; 's',
  );
  for my $result (@results) {
    say &quot;ID: $result[0], Subject: $result[1]&quot;
  }
</pre> <dl> 
<dt>comment (ticket_id =&gt; $id, message =&gt; $message, %opts)</dt> 
<dd>Comment on a ticket with ID <b>$id</b><b></b>. <p>Optionally takes arguments:</p> </dd>
</dl> <dl> 
<dt><b>cc</b> and <b>bcc</b></dt> 
<dd>References to lists of e-mail addresses</dd> 
<dt><b>attachments</b></dt> 
<dd>A list of filenames to be attached to the ticket</dd> 
<dt><b>html</b></dt> 
<dd>When true, indicates to RT that the message is html</dd>
</dl> 
<pre>  $rt-&gt;comment(
    ticket_id   =&gt; 5,
    message     =&gt; &quot;Wild thing, you make my heart sing&quot;,
    cc          =&gt; [qw(dmitri@localhost some@otherdude.com)],
  );
  $rt-&gt;comment(
    ticket_id   =&gt; 5,
    message     =&gt; &quot;&lt;b&gt;Wild thing&lt;/b&gt;, you make my &lt;i&gt;heart sing&lt;/i&gt;&quot;,
    html        =&gt; 1
  );
</pre> <dl> 
<dt>correspond (ticket_id =&gt; $id, message =&gt; $message, %opts)</dt> 
<dd>Add correspondence to ticket ID <b>$id</b><b></b>. Takes optional <b>cc</b>, <b>bcc</b>, and <b>attachments</b> parameters (see &quot;comment&quot; above).</dd> 
<dt>get_attachment_ids (id =&gt; $id)</dt> 
<dd>Get a list of numeric attachment IDs associated with ticket $id.</dd> 
<dt>get_attachments_metadata (id =&gt; $id)</dt> 
<dd>Get a list of the metadata related to every attachment of the ticket &lt;$id&gt; Every member of the list is a hashref with the shape:  <pre>  {
    id       =&gt; $attachment_id,
    Filename =&gt; $attachment_filename,
    Type     =&gt; $attachment_type,
    Size     =&gt; $attachment_size,
  }
    </pre> </dd> 
<dt>get_attachment (parent_id =&gt; $parent_id, id =&gt; $id, undecoded =&gt; $bool)</dt> 
<dd>Returns reference to a hash with key-value pair describing attachment $id of ticket $parent_id. (parent_id because -- who knows? -- maybe attachments won't be just for tickets anymore in the future). <p>If the option undecoded is set to a true value, the attachment will be returned verbatim and undecoded (this is probably what you want with images and binary data).</p> </dd> 
<dt>get_links (type =&gt; $type, id =&gt; $id)</dt> 
<dd>Get link information for object of type $type whose id is $id. If type is not specified, 'ticket' is used.</dd> 
<dt>get_transaction_ids (parent_id =&gt; $id, %opts)</dt> 
<dd>Get a list of numeric IDs associated with parent ID $id. %opts have the following options:</dd>
</dl> <dl> 
<dt><b>type</b></dt> 
<dd>Type of the object transactions are associated with. Defaults to &quot;ticket&quot; (I do not think server-side supports anything else). This is designed with the eye on the future, as transactions are not just for tickets, but for other objects as well.</dd> 
<dt><b>transaction_type</b></dt> 
<dd>If not specified, IDs of all transactions are returned. If set to a scalar, only transactions of that type are returned. If you want to specify more than one type, pass an array reference. <p>Transactions may be of the following types (case-sensitive):</p> </dd>
</dl> <dl> 
<dt>AddLink</dt> 
 
<dt>AddWatcher</dt> 
 
<dt>Comment</dt> 
 
<dt>Correspond</dt> 
 
<dt>Create</dt> 
 
<dt>CustomField</dt> 
 
<dt>DeleteLink</dt> 
 
<dt>DelWatcher</dt> 
 
<dt>EmailRecord</dt> 
 
<dt>Give</dt> 
 
<dt>Set</dt> 
 
<dt>Status</dt> 
 
<dt>Steal</dt> 
 
<dt>Take</dt> 
 
<dt>Told</dt> 

</dl>  
<dl> 
<dt>get_transaction (parent_id =&gt; $id, id =&gt; $id, %opts)</dt> 
<dd>Get a hashref representation of transaction $id associated with parent object $id. You can optionally specify parent object type in %opts (defaults to 'ticket').</dd> 
<dt>merge_tickets (src =&gt; $id1, dst =&gt; $id2)</dt> 
<dd>Merge ticket <b>$id1</b><b></b> into ticket <b></b><b>$id2</b><b></b>.</dd> 
<dt>link_tickets (src =&gt; $id1, dst =&gt; $id2, link_type =&gt; $type)</dt> 
<dd>Create a link between two tickets. A link type can be one of the following:</dd>
</dl> <ul> <li>DependsOn</li> <li>DependedOnBy</li> <li>RefersTo</li> <li>ReferredToBy</li> <li>HasMember</li> <li>MemberOf</li>
</ul> 
<dl> 
<dt>unlink_tickets (src =&gt; $id1, dst =&gt; $id2, link_type =&gt; $type)</dt> 
<dd>Remove a link between two tickets (see <b>link_tickets()</b>)</dd> 
<dt>take (id =&gt; $id)</dt> 
<dd>Take ticket $id. This will throw &quot;RT::Client::REST::AlreadyTicketOwnerException&quot; if you are already the ticket owner.</dd> 
<dt>untake (id =&gt; $id)</dt> 
<dd>Untake ticket $id. This will throw &quot;RT::Client::REST::AlreadyTicketOwnerException&quot; if Nobody is already the ticket owner.</dd> 
<dt>steal (id =&gt; $id)</dt> 
<dd>Steal ticket $id. This will throw &quot;RT::Client::REST::AlreadyTicketOwnerException&quot; if you are already the ticket owner.</dd>
</dl> <h2>EXCEPTIONS</h2>
<p>When an error occurs, this module will throw exceptions. I recommend using Try::Tiny or Syntax::Keyword::Try <b>try{}</b> mechanism to catch them, but you may also use simple <b>eval{}</b>.</p>
<p>Please see RT::Client::REST::Exception for the full listing and description of all the exceptions.</p> <h2>LIMITATIONS</h2>
<p>Beginning with version 0.14, methods edit() and show() only support operating on a single object. This is a conscious departure from semantics offered by the original tool, as I would like to have a precise behavior for exceptions. If you want to operate on a whole bunch of objects, please use a loop.</p> <h2>DEPENDENCIES</h2>
<p>The following modules are required:</p>
<ul> <li>Exception::Class</li> <li>LWP</li> <li>HTTP::Cookies</li> <li>HTTP::Request::Common</li>
</ul> <h2>SEE ALSO</h2>
<p>LWP::UserAgent, RT::Client::REST::Exception</p> <h2>BUGS</h2>
<p>Most likely. Please report.</p> <h2>VARIOUS NOTES</h2>
<p><b>RT::Client::REST</b> does not (at the moment, see TODO file) retrieve forms from RT server, which is either good or bad, depending how you look at it.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Abhijit Menon-Sen &lt;ams@wiw.org&gt;</li> <li>belg4mit &lt;belg4mit&gt;</li> <li>bobtfish &lt;bobtfish@bobtfish.net&gt;</li> <li>Byron Ellacott &lt;code@bje.id.au&gt;</li> <li>Dean Hamstead &lt;djzort@cpan.org&gt;</li> <li>DJ Stauffer &lt;dj@djstauffer.com&gt;</li> <li>dkrotkine &lt;dkrotkine@gmail.com&gt;</li> <li>Dmitri Tikhonov &lt;dmitri@cpan.org&gt;</li> <li>Marco Pessotto &lt;melmothx@gmail.com&gt;</li> <li>pplusdomain &lt;pplusdomain@gmail.com&gt;</li> <li>Sarvesh D &lt;sarveshd@openmailbox.org&gt;</li> <li>Søren Lund &lt;soren@lund.org&gt;</li> <li>Tom Harrison &lt;tomh@apnic.net&gt;</li>
</ul>
