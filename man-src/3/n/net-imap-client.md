---
title: "Net::IMAP::Client(3)"
name: "net-imap-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-client/"
description: "Net::IMAP::Client – Not so simple IMAP client library"
---

<p>Net::IMAP::Client – Not so simple IMAP client library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::IMAP::Client;
    my $imap = Net::IMAP::Client-&gt;new(
        server =&gt; 'mail.you.com',
        user   =&gt; 'USERID',
        pass   =&gt; 'PASSWORD',
        ssl    =&gt; 1,                              # (use SSL? default no)
        ssl_verify_peer =&gt; 1,                     # (use ca to verify server, default yes)
        ssl_ca_file =&gt; '/etc/ssl/certs/certa.pm', # (CA file used for verify server) or
      # ssl_ca_path =&gt; '/etc/ssl/certs/',         # (CA path used for SSL)
        port   =&gt; 993                             # (but defaults are sane)
    ) or die "Could not connect to IMAP server";
    # everything's useless if you can't login
    $imap-&gt;login or
      die('Login failed: ' . $imap-&gt;last_error);
    # let's see what this server knows (result cached on first call)
    my $capab = $imap-&gt;capability;
       # or
    my $knows_sort = $imap-&gt;capability( qr/^sort/i );
    # get list of folders
    my @folders = $imap-&gt;folders;
    # get total # of messages, # of unseen messages etc. (fast!)
    my $status = $imap-&gt;status(@folders); # hash ref!
    # select folder
    $imap-&gt;select('INBOX');
    # get folder hierarchy separator (cached at first call)
    my $sep = $imap-&gt;separator;
    # fetch all message ids (as array reference)
    my $messages = $imap-&gt;search('ALL');
    # fetch all ID-s sorted by subject
    my $messages = $imap-&gt;search('ALL', 'SUBJECT');
       # or
    my $messages = $imap-&gt;search('ALL', [ 'SUBJECT' ]);
    # fetch ID-s that match criteria, sorted by subject and reverse date
    my $messages = $imap-&gt;search({
        FROM    =&gt; 'foo',
        SUBJECT =&gt; 'bar',
    }, [ 'SUBJECT', '^DATE' ]);
    # fetch message summaries (actually, a lot more)
    my $summaries = $imap-&gt;get_summaries([ @msg_ids ]);
    foreach (@$summaries) {
        print $_-&gt;uid, $_-&gt;subject, $_-&gt;date, $_-&gt;rfc822_size;
        print join(', ', @{$_-&gt;from}); # etc.
    }
    # fetch full message
    my $data = $imap-&gt;get_rfc822_body($msg_id);
    print $$data; # it's reference to a scalar
    # fetch full messages
    my @msgs = $imap-&gt;get_rfc822_body([ @msg_ids ]);
    print $$_ for (@msgs);
    # fetch single attachment (message part)
    my $data = $imap-&gt;get_part_body($msg_id, '1.2');
    # fetch multiple attachments at once
    my $hash = $imap-&gt;get_parts_bodies($msg_id, [ '1.2', '1.3', '2.2' ]);
    my $part1_2 = $hash-&gt;{'1.2'};
    my $part1_3 = $hash-&gt;{'1.3'};
    my $part2_2 = $hash-&gt;{'2.2'};
    print $$part1_2;              # need to dereference it
    # copy messages between folders
    $imap-&gt;select('INBOX');
    $imap-&gt;copy(\@msg_ids, 'Archive');
    # delete messages ("Move to Trash")
    $imap-&gt;copy(\@msg_ids, 'Trash');
    $imap-&gt;add_flags(\@msg_ids, '\\Deleted');
    $imap-&gt;expunge;</code></pre><h2>DESCRIPTION</h2>
<p>Net::IMAP::Client provides methods to access an IMAP server. It aims to provide a simple and clean API, while employing a rigorous parser for IMAP responses in order to create Perl data structures from them. The code is simple, clean and extensible.</p>
<p>It started as an effort to improve Net::IMAP::Simple but then I realized that I needed to change a lot of code and API so I started it as a fresh module. Still, the design is influenced by Net::IMAP::Simple and I even stole a few lines of code from it ;-) (very few, honestly).</p>
<p>This software was developed for creating a web-based email (IMAP) client: www.xuheki.com. Xhueki uses Net::IMAP::Client.</p> <h2>API REFERENCE</h2>
<p>Unless otherwise specified, if a method fails it returns <i>undef</i> and you can inspect the error by calling $imap-&gt;last_error. For a successful call most methods will return a meaningful value but definitely not <i>undef</i>.</p> <h3>new(%args) # constructor</h3>
<pre>    my $imap = Net::IMAP::Client-&gt;new(%args);
</pre>
<p>Pass to the constructor a hash of arguments that can contain:</p>
<dl> 
<dt>- <b>server</b> (STRING)</dt> 
<dd>Host name or IP of the IMAP server.</dd> 
<dt>- <b>user</b> (STRING)</dt> 
<dd>User ID (<i>only &quot;clear&quot; login is supported for now!</i>)</dd> 
<dt>- <b>pass</b> (STRING)</dt> 
<dd>Password</dd> 
<dt>- <b>ssl</b> (BOOL, optional, default FALSE)</dt> 
<dd>Pass a true value if you want to use IO::Socket::SSL You may not set both &quot;ssl&quot; and &quot;tls&quot; at the same time.</dd> 
<dt>- <b>tls</b> (BOOL, optional, default FALSE)</dt> 
<dd>Pass a true value if you want to use connect without SSL and then use &quot;STARTTLS&quot; to upgrade the connection to an encrypted session using IO::Socket::SSL. The other &quot;ssl_*&quot; options also apply. <p>You may not set both &quot;ssl&quot; and &quot;tls&quot; at the same time.</p> </dd> 
<dt>- <b>ssl_verify_peer</b> (BOOL, optional, default TRUE)</dt> 
<dd>Pass a false value if you do not want to use SSL CA to verify server <p>only need when you set ssl to true</p> </dd> 
<dt>- <b>ssl_ca_file</b> (STRING, optional)</dt> 
<dd>Pass a file path which used as CA file to verify server <p>at least one of ssl_ca_file and ssl_ca_path is needed for ssl verify <br/> server</p> </dd> 
<dt>-<b>ssl_ca_path</b> (STRING, optional)</dt> 
<dd>Pass a dir which will be used as CA file search dir, found CA file will be used to verify server <p>On linux, by default is '/etc/ssl/certs/'</p> <p>at least one of ssl_ca_file and ssl_ca_path is needed for ssl verify <br/> server</p> </dd> 
<dt>- <b>ssl_options</b> (HASHREF, optional)</dt> 
<dd>Optional arguments to be passed to the IO::Socket::SSL object.</dd> 
<dt>- <b>uid_mode</b> (BOOL, optional, default TRUE)</dt> 
<dd>Whether to use UID command (see RFC3501). Recommended.</dd> 
<dt>- <b>socket</b> (IO::Handle, optional)</dt> 
<dd>If you already have a socket connected to the IMAP server, you can pass it here.</dd>
</dl>
<p>The <b>ssl_ca_file</b> and <b>ssl_ca_path</b> only need when you set <b>ssl_verify_peer</b> to TRUE.</p>
<p>If you havn't apply an <b>ssl_ca_file</b> and <b>ssl_ca_path</b>, on linux, the <b>ssl_ca_path</b> will use the value '/etc/ssl/certs/', on other platform <b>ssl_verify_peer</b> will be disabled.</p>
<p>The constructor doesn't login to the IMAP server -- you need to call $imap-&gt;login for that.</p> <h3>last_error</h3>
<p>Returns the last error from the IMAP server.</p> <h3>login($user, $pass)</h3>
<p>Login to the IMAP server. You can pass $user and $pass here if you wish; if not passed, the values used in constructor will be used.</p>
<p>Returns <i>undef</i> if login failed.</p> <h3>logout / quit</h3>
<p>Send EXPUNGE and LOGOUT then close connection. &quot;quit&quot; is an alias for &quot;logout&quot;.</p> <h3>noop</h3>
<p>&quot;Do nothing&quot; method that calls the IMAP &quot;NOOP&quot; command. It returns a true value upon success, <i>undef</i> otherwise.</p>
<p>This method fetches any notifications that the server might have for us and you can get them by calling $imap-&gt;notifications. See the &quot;<b>notifications()</b>&quot; method.</p> <h3><b>capability()</b> / capability(qr/^SOMETHING/)</h3>
<p>With no arguments, returns an array of all capabilities advertised by the server. If you're interested in a certain capability you can pass a RegExp. E.g. to check if this server knows 'SORT', you can do this:</p>

<pre>    if ($imap-&gt;capability(/^sort$/i)) {
        # speaks it
    }
</pre>
<p>This data is cached, the server will be only hit once.</p> <h3>select($folder)</h3>
<p>Selects the current IMAP folder. On success this method also records some information about the selected folder in a hash stored in $self-&gt;{FOLDERS}{$folder}. You might want to use Data::Dumper to find out exactly what, but at the time of this writing this is:</p>
<dl> 
<dt>- <b>messages</b></dt> 
<dd>Total number of messages in this folder</dd> 
<dt>- <b>flags</b></dt> 
<dd>Flags available for this folder (as array ref)</dd> 
<dt>- <b>recent</b></dt> 
<dd>Total number of recent messages in this folder</dd> 
<dt>- <b>sflags</b></dt> 
<dd>Various other flags here, such as PERMANENTFLAGS of UIDVALIDITY. You might want to take a look at RFC3501 at this point. :-p</dd>
</dl>
<p>This method is basically stolen from Net::IMAP::Simple.</p> <h3>examine($folder)</h3>
<p>Selects the current IMAP folder in read-only (EXAMINE) mode. Otherwise identical to select.</p> <h3>status($folder), status(\@folders)</h3>
<p>Returns the status of the given folder(s).</p>
<p>If passed an array ref, the return value is a hash ref mapping folder name to folder status (which are hash references in turn). If passed a single folder name, it returns the status of that folder only.</p>

<pre>    my $inbox = $imap-&gt;status('INBOX');
    print $inbox-&gt;{UNSEEN}, $inbox-&gt;{MESSAGES};
    print Data::Dumper::Dumper($inbox);
    my $all = $imap-&gt;status($imap-&gt;folders);
    while (my ($name, $status) = each %$all) {
        print &quot;$name : $status-&gt;{MESSAGES}/$status-&gt;{UNSEEN}\n&quot;;
    }
</pre>
<p>This method is designed to be very fast when passed multiple folders. It's <i>a lot</i> faster to call:</p>

<pre>    $imap-&gt;status(\@folders);
</pre>
<p>than:</p>

<pre>    $imap-&gt;status($_) foreach (@folders);
</pre>
<p>because it sends all the STATUS requests to the IMAP server before it starts receiving the answers. In my tests with my remote IMAP server, for 40 folders this method takes 0.6 seconds, compared to 6+ seconds when called individually for each folder alone.</p> <h3>separator</h3>
<p>Returns the folder hierarchy separator. This is provided as a result of the following IMAP command:</p>

<pre>    FETCH &quot;&quot; &quot;*&quot;
</pre>
<p>I don't know of any way to change this value on a server so I have to assume it's a constant. Therefore, this method caches the result and it won't hit the server a second time on subsequent calls.</p> <h3>folders</h3>
<p>Returns a list of all folders available on the server. In scalar context it returns a reference to an array, i.e.:</p>

<pre>    my @a = $imap-&gt;folders;
    my $b = $imap-&gt;folders;
    # now @a == @$b;
</pre> <h3>folders_more</h3>
<p>Returns an hash reference containing more information about folders. It maps folder name to an hash ref containing the following:</p>

<pre>  - flags -- folder flags (array ref; i.e. [ '\\HasChildren' ])
  - sep   -- one character containing folder hierarchy separator
  - name  -- folder name (same as the key -- thus redundant)
</pre> <h3>namespace</h3>
<p>Returns an hash reference containing the namespaces for this server (see RFC 2342). Since the RFC defines 3 possible types of namespaces, the hash contains the following keys:</p>

<pre> - `personal' -- the personal namespace
 - `other' -- &quot;other users&quot; namespace
 - `shared' -- shared namespace
</pre>
<p>Each one can be <i>undef</i> if the server returned &quot;NIL&quot;, or an array reference. If an array reference, each element is in the form:</p>

<pre> {
    sep    =&gt; '.',
    prefix =&gt; 'INBOX.'
 }
</pre>
<p>(<i>sep</i> is the separator for this hierarchy, and <i>prefix</i> is the prefix).</p> <h3>seq_to_uid(@sequence_ids)</h3>
<p>I recommend usage of UID-s only (see &quot;uid_mode&quot;) but this isn't always possible. Even when &quot;uid_mode&quot; is on, the server will sometimes return notifications that only contain message sequence numbers. To convert these to UID-s you can use this method.</p>
<p>On success it returns an hash reference which maps sequence numbers to message UID-s. Of course, on failure it returns <i>undef</i>.</p> <h3>search($criteria, $sort, $charset)</h3>
<p>Executes the &quot;SEARCH&quot; or &quot;SORT&quot; IMAP commands (depending on wether $sort is <i>undef</i>) and returns the results as an array reference containing message ID-s.</p>
<p>Note that if you use $sort and the IMAP server doesn't have this capability, this method will fail. Use &quot;capability&quot; to investigate.</p>
<dl> 
<dt>- <b>$criteria</b><b></b></dt> 
<dd>Can be a string, in which case it is passed literally to the IMAP command (which can be &quot;SEARCH&quot; or &quot;SORT&quot;). <p>It can also be an hash reference, in which case keys =&gt; values are collected into a string and values are properly quoted, i.e.:</p>  <pre>   { subject =&gt; 'foo',
     from    =&gt; 'bar' }
    </pre> <p>will translate to:</p>  <pre>   'SUBJECT &quot;foo&quot; FROM &quot;bar&quot;'
    </pre> <p>which is a valid IMAP SEARCH query.</p> <p>If you want to retrieve all messages (no search criteria) then pass 'ALL' here.</p> </dd> 
<dt>- <b>$sort</b><b></b></dt> 
<dd>Can be a string or an array reference. If it's an array, it will simply be joined with a space, so for instance passing the following is equivalent:  <pre>    'SUBJECT DATE'
    [ 'SUBJECT', 'DATE' ]
    </pre> <p>The SORT command in IMAP allows you to prefix a sort criteria with 'REVERSE' which would mean descending sorting; this module will allow you to prefix it with '^', so again, here are some equivalent constructs:</p>  <pre>    'SUBJECT REVERSE DATE'
    'SUBJECT ^DATE'
    [ 'SUBJECT', 'REVERSE', 'DATE' ]
    [ 'subject', 'reverse date' ]
    [ 'SUBJECT', '^DATE' ]
    </pre> <p>It'll also uppercase whatever you passed here.</p> <p>If you omit $sort (or pass <i>undef</i>) then this method will use the SEARCH command. Otherwise it uses the SORT command.</p> </dd> 
<dt>- <b>$charset</b><b></b></dt> 
<dd>The IMAP SORT recommendation [2] requires a charset declaration for SORT, but not for SEARCH. Interesting, huh? <p>Our module is a bit more paranoid and it will actually add charset for both SORT and SEARCH. If $charset is omitted (or <i>undef</i>) the it will default to &quot;UTF-8&quot;, which, supposedly, is supported by all IMAP servers.</p> </dd>
</dl> <h3>get_rfc822_body($msg_id)</h3>
<p>Fetch and return the full RFC822 body of the message. <b>$msg_id</b><b></b> can be a scalar but also an array of ID-s. If it's an array, then all bodies of those messages will be fetched and the return value will be a list or an array reference (depending how you call it).</p>
<p>Note that the actual data is returned as a reference to a scalar, to speed things up.</p>
<p>Examples:</p>

<pre>    my $data = $imap-&gt;get_rfc822_body(10);
    print $$data;   # need to dereference it
    my @more = $imap-&gt;get_rfc822_body([ 11, 12, 13 ]);
    print $$_ foreach @more;
        or
    my $more = $imap-&gt;get_rfc822_body([ 11, 12, 13 ]);
    print $$_ foreach @$more;
</pre> <h3>get_part_body($msg_id, $part_id)</h3>
<p>Fetches and returns the body of a certain part of the message. Part ID-s look like '1' or '1.1' or '2.3.1' etc. (see RFC3501 [1], &quot;FETCH Command&quot;).</p>
<p><i>Scalar reference</i></p>
<p>Note that again, this data is returned as a reference to a scalar rather than the scalar itself. This decision was taken purely to save some time passing around potentially large data from Perl subroutines.</p>
<p><i>Undecoded</i></p>
<p>One other thing to note is that the data is not decoded. One simple way to decode it is use Email::MIME::Encodings, i.e.:</p>

<pre>    use Email::MIME::Encodings;
    my $summary = $imap-&gt;get_summaries(10)-&gt;[0];
    my $part = $summary-&gt;get_subpart('1.1');
    my $body = $imap-&gt;get_part_body('1.1');
    my $cte = $part-&gt;transfer_encoding;  # Content-Transfer-Encoding
    $body = Email::MIME::Encodings::decode($cte, $$body);
    # and now you should have the undecoded (perhaps binary) data.
</pre>
<p>See get_summaries below.</p> <h3>get_parts_bodies($msg_id, \@part_ids)</h3>
<p>Similar to get_part_body, but this method is capable to retrieve more parts at once. It's of course faster than calling get_part_body for each part alone. Returns an hash reference which maps part ID to part body (the latter is a reference to a scalar containing the actual data). Again, the data is not unencoded.</p>

<pre>    my $parts = $imap-&gt;get_parts_bodies(10, [ '1.1', '1.2', '2.1' ]);
    print ${$parts-&gt;{'1.1'}};
</pre> <h3>get_summaries($msg, $headers) / get_summaries(\@msgs, $headers)</h3>
<p>($headers is optional).</p>
<p>Fetches, parses and returns &quot;message summaries&quot;. $msg can be an array ref, or a single id. The return value is always an array reference, even if a single message is queried.</p>
<p>If $headers is passed, it must be a string containing name(s) of the header fields to fetch (space separated). Example:</p>

<pre>    $imap-&gt;get_summaries([1, 2, 3], 'References X-Original-To')
</pre>
<p>The result contains Net::IMAP::Client::MsgSummary objects. The best way to understand the result is to actually call this function and use Data::Dumper to see its structure.</p>
<p>Following is the output for a pretty complicated message, which contains an HTML part with an embedded image and an attached message. The attached message in turn contains an HTML part and an embedded message.</p>

<pre>  bless( {
    'message_id' =&gt; '&lt;48A71D17.1000109@foobar.com&gt;',
    'date' =&gt; 'Sat, 16 Aug 2008 21:31:51 +0300',
    'to' =&gt; [
        bless( {
            'at_domain_list' =&gt; undef,
            'name' =&gt; undef,
            'mailbox' =&gt; 'kwlookup',
            'host' =&gt; 'foobar.com'
        }, 'Net::IMAP::Client::MsgAddress' )
    ],
    'cc' =&gt; undef,
    'from' =&gt; [
        bless( {
            'at_domain_list' =&gt; undef,
            'name' =&gt; 'Mihai Bazon',
            'mailbox' =&gt; 'justme',
            'host' =&gt; 'foobar.com'
        }, 'Net::IMAP::Client::MsgAddress' )
    ],
    'flags' =&gt; [
        '\\Seen',
        'NonJunk',
        'foo_bara'
    ],
    'uid' =&gt; '11',
    'subject' =&gt; 'test with message attachment',
    'rfc822_size' =&gt; '12550',
    'in_reply_to' =&gt; undef,
    'bcc' =&gt; undef,
    'internaldate' =&gt; '16-Aug-2008 21:29:23 +0300',
    'reply_to' =&gt; [
        bless( {
            'at_domain_list' =&gt; undef,
            'name' =&gt; 'Mihai Bazon',
            'mailbox' =&gt; 'justme',
            'host' =&gt; 'foobar.com'
        }, 'Net::IMAP::Client::MsgAddress' )
    ],
    'sender' =&gt; [
        bless( {
            'at_domain_list' =&gt; undef,
            'name' =&gt; 'Mihai Bazon',
            'mailbox' =&gt; 'justme',
            'host' =&gt; 'foobar.com'
        }, 'Net::IMAP::Client::MsgAddress' )
    ],
    'parts' =&gt; [
        bless( {
            'part_id' =&gt; '1',
            'parts' =&gt; [
                bless( {
                    'parameters' =&gt; {
                        'charset' =&gt; 'UTF-8'
                    },
                    'subtype' =&gt; 'html',
                    'part_id' =&gt; '1.1',
                    'encoded_size' =&gt; '365',
                    'cid' =&gt; undef,
                    'type' =&gt; 'text',
                    'description' =&gt; undef,
                    'transfer_encoding' =&gt; '7bit'
                }, 'Net::IMAP::Client::MsgSummary' ),
                bless( {
                    'disposition' =&gt; {
                        'inline' =&gt; {
                            'filename' =&gt; 'someimage.png'
                        }
                    },
                    'language' =&gt; undef,
                    'encoded_size' =&gt; '4168',
                    'description' =&gt; undef,
                    'transfer_encoding' =&gt; 'base64',
                    'parameters' =&gt; {
                        'name' =&gt; 'someimage.png'
                    },
                    'subtype' =&gt; 'png',
                    'part_id' =&gt; '1.2',
                    'type' =&gt; 'image',
                    'cid' =&gt; '&lt;part1.02030404.05090202@foobar.com&gt;',
                    'md5' =&gt; undef
                }, 'Net::IMAP::Client::MsgSummary' )
            ],
            'multipart_type' =&gt; 'related'
        }, 'Net::IMAP::Client::MsgSummary' ),
        bless( {
            'message_id' =&gt; '&lt;48A530CE.3050807@foobar.com&gt;',
            'date' =&gt; 'Fri, 15 Aug 2008 10:31:26 +0300',
            'encoded_size' =&gt; '6283',
            'to' =&gt; [
                bless( {
                    'at_domain_list' =&gt; undef,
                    'name' =&gt; undef,
                    'mailbox' =&gt; 'kwlookup',
                    'host' =&gt; 'foobar.com'
                }, 'Net::IMAP::Client::MsgAddress' )
            ],
            'subtype' =&gt; 'rfc822',
            'cc' =&gt; undef,
            'from' =&gt; [
                bless( {
                    'at_domain_list' =&gt; undef,
                    'name' =&gt; 'Mihai Bazon',
                    'mailbox' =&gt; 'justme',
                    'host' =&gt; 'foobar.com'
                }, 'Net::IMAP::Client::MsgAddress' )
            ],
            'subject' =&gt; 'Test with images',
            'in_reply_to' =&gt; undef,
            'description' =&gt; undef,
            'transfer_encoding' =&gt; '7bit',
            'parameters' =&gt; {
                'name' =&gt; 'Attached Message'
            },
            'bcc' =&gt; undef,
            'part_id' =&gt; '2',
            'sender' =&gt; [
                bless( {
                    'at_domain_list' =&gt; undef,
                    'name' =&gt; 'Mihai Bazon',
                    'mailbox' =&gt; 'justme',
                    'host' =&gt; 'foobar.com'
                }, 'Net::IMAP::Client::MsgAddress' )
            ],
            'reply_to' =&gt; [
                bless( {
                    'at_domain_list' =&gt; undef,
                    'name' =&gt; 'Mihai Bazon',
                    'mailbox' =&gt; 'justme',
                    'host' =&gt; 'foobar.com'
                }, 'Net::IMAP::Client::MsgAddress' )
            ],
            'parts' =&gt; [
                bless( {
                    'parameters' =&gt; {
                        'charset' =&gt; 'UTF-8'
                    },
                    'subtype' =&gt; 'html',
                    'part_id' =&gt; '2.1',
                    'encoded_size' =&gt; '344',
                    'cid' =&gt; undef,
                    'type' =&gt; 'text',
                    'description' =&gt; undef,
                    'transfer_encoding' =&gt; '7bit'
                }, 'Net::IMAP::Client::MsgSummary' ),
                bless( {
                    'disposition' =&gt; {
                        'inline' =&gt; {
                            'filename' =&gt; 'logo.png'
                        }
                    },
                    'language' =&gt; undef,
                    'encoded_size' =&gt; '4578',
                    'description' =&gt; undef,
                    'transfer_encoding' =&gt; 'base64',
                    'parameters' =&gt; {
                        'name' =&gt; 'logo.png'
                    },
                    'subtype' =&gt; 'png',
                    'part_id' =&gt; '2.2',
                    'type' =&gt; 'image',
                    'cid' =&gt; '&lt;part1.02060209.09080406@foobar.com&gt;',
                    'md5' =&gt; undef
                }, 'Net::IMAP::Client::MsgSummary' )
            ],
            'cid' =&gt; undef,
            'type' =&gt; 'message',
            'multipart_type' =&gt; 'related'
        }, 'Net::IMAP::Client::MsgSummary' )
    ],
    'multipart_type' =&gt; 'mixed'
  }, 'Net::IMAP::Client::MsgSummary' );
</pre>
<p>As you can see, the parser retrieves all data, including from the embedded messages.</p>
<p>There are many other modules you can use to fetch such information. Email::Simple and Email::MIME are great. The only problem is that you have to have fetched already the full (RFC822) body of the message, which is impractical over IMAP. When you want to quickly display a folder summary, the only practical way is to issue a FETCH command and retrieve only those headers that you are interested in (instead of full body). &quot;get_summaries&quot; does exactly that (issues a FETCH (FLAGS INTERNALDATE RFC822.SIZE ENVELOPE BODYSTRUCTURE)). It's acceptably fast even for huge folders.</p> <h3>fetch($msg_id, $attributes)</h3>
<p>This is a low level interface to FETCH. It calls the imap FETCH command and returns a somewhat parsed hash of the results.</p>
<p>$msg_id can be a single message ID or an array of IDs. If a single ID is given, the return value will be a hash reference containing the requested values. If $msg_id is an array, even if it contains a single it, then the return value will be an array of hashes.</p>
<p>$attributes is a string of attributes to FETCH, separated with a space, or an array (ref) of attributes.</p>
<p>Examples:</p>
<p># retrieve the UID of the most recent message</p>

<pre>    my $last_uid = $imap-&gt;fetch('*', 'UID')-&gt;{UID};
</pre>
<p># fetch the flags of the first message</p>

<pre>    my $flags = $imap-&gt;fetch(1, 'FLAGS')-&gt;{FLAGS};
</pre>
<p># fetch flags and some headers (Subject and From)</p>

<pre>    my $headers = 'BODY[HEADER.FIELDS (Subject From)]';
    my $results = $imap-&gt;fetch([1, 2, 3], &quot;FLAGS $headers&quot;);
    foreach my $hash (@$results) {
        print join(&quot; &quot;, @{$hash-&gt;{FLAGS}}), &quot;\n&quot;;
        print $hash-&gt;{$headers}, &quot;\n&quot;;
    }
</pre> <h3><b>notifications()</b></h3>
<p>The IMAP server may send various notifications upon execution of commands. They are collected in an array which is returned by this method (returns an array ref in scalar context, or a list otherwise). It clears the notifications queue so on second call it will return an empty array (unless new notifications were collected in the meantime).</p>
<p>Each element in this array (notification) is a hash reference containing one or more or the following:</p>

<pre>  - seq       : the *sequence number* of the changed message
  - uid       : UID of the changed message (NOT ALWAYS available!)
  - flags     : new flags for this message
  - deleted   : when the \Deleted flag was set for this message
  - messages  : new number of messages in this folder
  - recent    : number of recent messages in this folder
  - flags     : new flags of this folder (seq is missing)
  - destroyed : when this message was expunged
  - folder    : the name of the selected folder
</pre>
<p>&quot;folder&quot; is always present. &quot;seq&quot; is present when a message was changed some flags (in which case you have &quot;flags&quot;) or was expunged (in which case &quot;destroyed&quot; is true). When &quot;flags&quot; were changed and the <b>\Deleted</b> flag is present, you also get &quot;deleted&quot; true.</p>
<p>&quot;seq&quot; is a message sequence number. Pretty dumb, I think it's preferable to work with UID-s, but that's what the IMAP server reports. In some cases the UID <i>might</i> be readily available (i.e. my IMAP server sends notifications in the same body as a response to, say, a FETCH BODY command), but when it's not, you have to rely on <b>seq_to_uid()</b>. <b>Note</b> that when &quot;destroyed&quot; is true, the message has been <b>expunged</b>; there is no way in this case to retrieve the UID so you have to rely solely on &quot;seq&quot; in order to update your caches.</p>
<p>When &quot;flags&quot; is present but no &quot;seq&quot;, it means that the list of available flags for the &quot;folder&quot; has changed.</p>
<p>You get &quot;messages&quot; upon an &quot;EXISTS&quot; notification, which usually means &quot;you have new mail&quot;. It indicates the total number of messages in the folder, not just &quot;new&quot; messages. I've yet to come up with a good way to measure the number of new/unseen messages, other than calling status($folder).</p>
<p>I rarely got &quot;recent&quot; from my IMAP server in my tests; if more clients are simultaneously logged in as the same IMAP user, only one of them will receive &quot;RECENT&quot; notifications; others will have to rely on &quot;EXISTS&quot; to tell when new messages have arrived. Therefore I can only say that &quot;RECENT&quot; is useless and I advise you to ignore it.</p> <h3>append($folder, \$rfc822, $flags, $date)</h3>
<p>Appends a message to the given $folder. You must pass the full RFC822 body in $rfc822. $flags and $date are optional. If you pass $flags, it must be an array of strings specifying the initial flags of the appended message. If <i>undef</i>, the message will be appended with an empty flag set, which amongst other things means that it will be regarded as an &quot;\Unseen&quot; message.</p>
<p>$date specifies the INTERNALDATE of the appended messge. If <i>undef</i> it will default to the current date/time. <b>NOTE:</b> this functionality is not tested; $date should be in a format understood by IMAP.</p> <h3>get_flags($msg_id) / get_flags(\@msg_ids)</h3>
<p>Returns the flags of one or more messages. The return value is an array (reference) if one message ID was passed, or a hash reference if an array (of one or more) message ID-s was passed.</p>
<p>When an array was passed, the returned hash will map each message UID to an array of flags.</p> <h3>store($msg, $flag) / store(\@msgs, \@flags)</h3>
<p>Resets FLAGS of the given message(s) to the given flag(s). $msg can be an array of ID-s (or UID-s), or a single (U)ID. $flags can be a single string, or an array reference as well.</p>
<p>Note that the folder where these messages reside must have been already selected.</p>
<p>Examples:</p>

<pre>    $imap-&gt;store(10, '\\Seen');
    $imap-&gt;store([11, 12], '\\Deleted');
    $imap-&gt;store(13, [ '\\Seen', '\\Answered' ]);
</pre>
<p>The IMAP specification defines certain reserved flags (they all start with a backslash). For example, a message with the flag &quot;\Deleted&quot; should be regarded as deleted and will be permanently discarded by an EXPUNGE command. Although, it is possible to &quot;undelete&quot; a message by removing this flag.</p>
<p>The following reserved flags are defined by the IMAP spec:</p>

<pre>    \Seen
    \Answered
    \Flagged
    \Deleted
    \Draft
    \Recent
</pre>
<p>The &quot;\Recent&quot; flag is considered &quot;read-only&quot; -- you cannot add or remove it manually; the server itself will do this as appropriate.</p> <h3>add_flags($msg, $flag) / add_flags(\@msgs, \@flags)</h3>
<p>Like <b>store()</b> but it doesn't reset all flags -- it just specifies which flags to <b>add</b> to the message.</p> <h3>del_flags($msg, $flag) / del_flags(\@msgs, \@flags)</h3>
<p>Like <b>store()</b> / <b>add_flags()</b> but it <b>removes</b> flags.</p> <h3>delete_message($msg) / delete_message(\@msgs)</h3>
<p>Stores the \Deleted flag on the given message(s). Equivalent to:</p>

<pre>    $imap-&gt;add_flags(\@msgs, '\\Deleted');
</pre> <h3><b>expunge()</b></h3>
<p>Permanently removes messages that have the &quot;\Deleted&quot; flag set from the current folder.</p> <h3>copy($msg, $folder) / copy(\@msg_ids, $folder)</h3>
<p>Copies message(s) from the selected folder to the given $folder. You can pass a single message ID, or an array of message ID-s.</p> <h3>create_folder($folder)</h3>
<p>Creates the folder with the given name.</p> <h3>delete_folder($folder)</h3>
<p>Deletes the folder with the given name. This works a bit different from the IMAP specs. The IMAP specs says that any subfolders should remain intact. This method actually deletes subfolders recursively. Most of the time, this is What You Want.</p>
<p>Note that all messages in $folder, as well as in any subfolders, are permanently lost.</p> <h3>get_threads($algorithm, $msg_id)</h3>
<p>Returns a &quot;threaded view&quot; of the current folder. Both arguments are optional.</p>
<p>$algorithm should be <i>undef</i>, &quot;REFERENCES&quot; or &quot;SUBJECT&quot;. If undefined, &quot;REFERENCES&quot; is assumed. This selects the threading algorithm, as per IMAP THREAD AND SORT extensions specification. I only tested &quot;REFERENCES&quot;.</p>
<p>$msg_id can be undefined, or a message ID. If it's undefined, then a threaded view of the whole folder will be returned. If you pass a message ID, then this method will return the top-level thread that contains the message.</p>
<p>The return value is an array which actually represents threads. Elements of this array are message ID-s, or other arrays (which in turn contain message ID-s or other arrays, etc.). The first element in an array will represent the start of the thread. Subsequent elements are child messages or subthreads.</p>
<p>An example should help (FIXME).</p> <h2>TODO</h2>
<dl> 
<dt>- authentication schemes other than plain text (<b>help wanted</b>)</dt> 
 
<dt>- better error handling?</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::IMAP::Simple, Mail::IMAPClient, Mail::IMAPTalk</p>
<p>Email::Simple, Email::MIME</p>
<p>RFC3501 [1] is a must read if you want to do anything fancier than what this module already supports.</p> <h2>REFERENCES</h2>
<p>[1] http://ietfreport.isoc.org/rfc/rfc3501.txt</p>
<p>[2] http://ietfreport.isoc.org/all-ids/draft-ietf-imapext-sort-20.txt</p> <h2>AUTHOR</h2>
<p>Mihai Bazon, &lt;mihai.bazon@gmail.com&gt; <br/> http://www.xuheki.com/ <br/> http://www.dynarchlib.com/ <br/> http://www.bazon.net/mishoo/</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mihai Bazon 2008. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
