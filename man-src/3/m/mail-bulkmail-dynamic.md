---
title: "Mail::Bulkmail::Dynamic(3)"
name: "mail-bulkmail-dynamic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-bulkmail-dynamic/"
description: "Mail::Bulkmail::Dynamic – platform independent mailing list module for mail merges and dynamically built messages"
---

<p>Mail::Bulkmail::Dynamic – platform independent mailing list module for mail merges and dynamically built messages</p> <h2>AUTHOR</h2>
<p>Jim Thomason, jim@jimandkoka.com</p> <h2>SYNOPSIS</h2>
<pre><code> my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        "merge_keys"            =&gt; [qw(BULK_EMAIL name id address city state zip)],
        "merge_delimiter"       =&gt; "::",
        "LIST"                          =&gt; "~/my.list.txt",
        "From"                          =&gt; "'Jim Thomason'&lt;jim@jimandkoka.com&gt;",
        "Subject"                       =&gt; "This is a test message",
        "Message"                       =&gt; "Here is my test message"
 ) || die Mail::Bulkmail-&gt;error();
 $bulk-&gt;bulkmail() || die $bulk-&gt;error;</code></pre><p>Don't forget to set up your conf file!</p><h2>DESCRIPTION</h2>
<p>Mail::Bulkmail 1.00 had a thing called &quot;filemapping&quot;, it was to allow you to dynamically populate certain variables into your message. Put in people's names, or the like.</p>
<p>2.00 renamed &quot;filemapping&quot; to the correct term - &quot;mail merging&quot;, and also added in the ability to dynamically create your message, if so desired. So you could very easily send out completely different messages to everyone on your list, if so desired. But 2.00 also added a *lot* of processing overhead, most of which was unfortunately in the form of voodoo. i.e., I seem to recall lots of testing, debugging, etc. until I finally reached a point where the code worked and I sent it off. Not quite sure how it worked, mind you, but happy with the fact that it worked nonetheless.</p>
<p>3.00 strips that ability out of Mail::Bulkmail, cleans it up, and places it here. This has a few advantages. For one thing, if you're not doing any mailmerging, then you don't have to worry about any of the overhead of building hashes, doing checks, internally handling things, and so on. There wasn't a tremendous amount of useless work done in that case, but it was enough to be noticed. So now use Mail::Bulkmail if you're not doing mail merges, and Mail::Bulkmail::Dynamic if you are.</p>
<p>And the other thing is that the code is cleaned up a <b>lot</b>. I actually know and understand how it all works now, and it functions much better than previous versions did. Faster, more efficient, and so on.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>log_all_data</dt> 
<dd>boolean flag, 1/0. <p>Mail::Bulkmail has an easy job logging its list items - they're always guaranteed to be single email addresses. Mail::Bulkmail::Dynamic has a harder time, since it's usually an email address and some other data.</p>  <pre> 'jim@jimandkoka.com::Jim Thomason::24'
 or
 ['jim@jimandkoka.com', &quot;Jim Thomason&quot;, &quot;24&quot;]
 or
 {
        &quot;BULK_EMAIL&quot; =&gt; 'jim@jimandkoka.com',
        &quot;name&quot;           =&gt; &quot;Jim Thomason&quot;,
        &quot;age&quot;            =&gt; &quot;24&quot;
 }
    </pre> <p>Most of that is obviously not simple scalar data and needs to be logged differently. If log_all_data is set to 0, then only the email address will be logged and everything is fine. However, if log_all_data is 1, then a hashref containing all of the data is returned (regardless of the type of data structure you initially handed in). Obviously, you will then need to deal with logging yourself, either by logging to an arrayref or (better) to a function call. Logging to a file with log_all_data set to 1 will just give you a useless list of &quot;HASH(0x7482)&quot; and the like.</p> <p>All pieces may be used simultaneously. So in one mailing, you can use merge_keys, dynamic_message_data, dynamic_header_data, and global_merge.</p> </dd> 
<dt>merge_keys</dt> 
<dd>This should be much easier to use and understand than it was in prior versions. <p>Okay, let's start off with the simple case, you have a file that contains a list of email addresses:</p>  <pre> foo@bar.com
 bob@hope.com
 john@junior.com
    </pre> <p>And you set up a list with Mail::Bulkmail to mail to them. Your message is something like this:</p>  <pre> &quot;Hi there. Things are great in my world, how's yours?&quot;
    </pre> <p>This works fine for a while, people are happy, everything's dandy. But then, you decide that it would be nice to personalize your email messages in some fashion. So you switch to Mail::Bulkmail::Dynamic. You'll need more information in your list of addresses now.</p>  <pre> foo@bar.com::Mr. Foo
 me@there.com::Bob Hope
 john@junior.com::John Jr.
    </pre> <p>And then you'll need to define your merge_keys. merge_keys is an arrayref that defines how the data in your file is structured:</p>  <pre> merge_keys =&gt; [qw(BULK_EMAIL &lt;&lt;NAME&gt;&gt;)]
    </pre> <p>That tells Mail::Bulkmail::Dynamic that the first item in your list is the email address, and the second one is your name. Please note that the email address <b>MUST</b> be called &quot;BULK_EMAIL&quot;, that's the keyword that the module looks for to find the address to send to. The rest of your keys may be named anything you'd like, but avoid naming keys starting with &quot;BULK_&quot;, because those are reserved for my use internally and I may add more special keys like that in the future.</p> <p>(You'll also need to make sure that your merge_delimiter is set to &quot;::&quot;, see merge_delimiter, below).</p> <p>Now you can change your message to the following:</p>  <pre> &quot;Hi there, &lt;&lt;NAME&gt;&gt;. Things are great in my world, how's yours?&quot;
    </pre> <p>This will send out the messages, respectively:</p>  <pre> Hi there, Mr. Foo. Things are great in my world, how's yours?
 Hi there, Bob Hope. Things are great in my world, how's yours?
 Hi there, John Junior. Things are great in my world, how's yours?
    </pre> <p>And voila. Customization. you may include as much data as you'd like:</p>  <pre> merge_keys = [qw(&lt;&lt;NAME&gt;&gt; BULK_EMAIL &lt;&lt;STATE&gt;&gt; &lt;&lt;AGE&gt;&gt; &lt;&lt;HOBBY&gt;&gt; &lt;&lt;PREFERRED COMPUTER&gt;&gt;)]
 #in your list:
 Jim Thomason::jim@jimandkoka.com::IL::24::Programming Perl::titanium powerbook
 #and then your message.
 Dear &lt;&lt;NAME&gt;&gt;,
 How've you been? I see that your email address is still BULK_EMAIL.
 Are you still living in &lt;&lt;STATE&gt;&gt;? And you're still &lt;&lt;AGE&gt;&gt;, right?
 Do you still enjoy &lt;&lt;HOBBY&gt;&gt;?
 Well, email me back a message from your &lt;&lt;PREFERRED COMPUTER&gt;&gt;.
    </pre> <p>And that's all there is to it. Just be sure to remember that any keys you define will get clobbered *anywhere* in the message.</p>  <pre> merge_keys =&gt; [qw(BULK_EMAIL name)]
 LIST =&gt; [qw(jim@jimandkoka.com::Jim)]
 &quot;Hi there, name. I've always liked your name.&quot;
    </pre> <p>You *probably* want that message to populate as:</p>  <pre> &quot;Hi there, Jim. I've always liked your name.&quot;
    </pre> <p>But it will populate as:</p>  <pre> &quot;Hi there, Jim. I've always liked your Jim.&quot;
    </pre> <p>Which doesn't make sense. So just make sure your keys aren't anywhere else in your message. For example,</p>  <pre> merge_keys =&gt; [qw(BULK_EMAIL &lt;name&gt;)]
 LIST =&gt; [qw(jim@jimandkoka.com::Jim)]
 &quot;Hi there, &lt;name&gt;. I've always liked your name.&quot;
    </pre> <p>Your list data may be a delimited scalar, as we've been using in our examples:</p>  <pre> jim@jimandkoka.com::Jim::24
    </pre> <p>Or an arrayref:</p>  <pre> ['jim@jimandkoka.com', 'Jim', '24']
    </pre> <p>In both of those cases, the order of the data is important. Each data element matches up to a particular key. So be sure that your data is actually in the same order as defined in your merge_keys array.</p> <p>Alternatively, you can also just store your data in a hash and pass that in:</p>  <pre> {
        'BULK_EMAIL'    =&gt; 'jim@jimandkoka.com',
        '&lt;name&gt;'                =&gt; 'Jim',
        '&lt;age&gt;'                 =&gt; '24'
 }
    </pre> <p>This is the one case where your merge_keys values will be ignored, and a mailmerge will be done with the key/value pairs passed in that hashtable.</p> <p>Passing in a hashtable is the fastest in terms of internal processing, but there may be additional work on your end to generate the hash. When reading from a file, you should always use delimited strings (since that's what'd be in your file anyway), but from other sources you can experiment with hashrefs or arrayrefs and see which is faster for your uses.</p> <p>mail merges apply to <b>both</b> message <b>and</b> header information. So it's valid to do:</p>  <pre> $dynamic-&gt;Subject(&quot;Hello there, &lt;name&gt;&quot;);
    </pre> <p>And have the mail merge pick that up.</p> <p>Note that the merge will be performed in an arbitrary order, independent of what's specified in merge_keys. So don't expect to have one piece of the merge populate into your message before another one.</p> </dd> 
<dt>merge_delimiter</dt> 
<dd>If you're reading in from a file, you can't have arrayrefs, hashrefs, whatever. They don't store nicely in text. So your data will probably be a delimited string. In that case, you need to know the delimiter. Set it with merge_delimiter.  <pre> #in your list
 jim@jimandkoka.com::Jim
 #then
 $dynamic-&gt;merge_delimiter(&quot;::&quot;);
 #in your list
 jim@jimandkoka.com-+-Jim
 #then
 $dynamic-&gt;merge_delimiter('-+-');
 #in your list
 jim@jimandkoka.com,Jim
 #then
 $dynamic-&gt;merge_delimiter(',');
    </pre> <p>Just be sure that your delimiting string occurs *only* as the delimiter and is never embedded in your data. No escaping of a delimiter is possible.</p> </dd> 
<dt>global_merge</dt> 
<dd>It can be useful to to do a mail merge with non-address specific data. For example, you may want to put today's date in your subject. But it's silly (if not impossible) to populate that data out to all of your addresses. This is where the global_merge comes in.  <pre> $dynamic-&gt;global_merge(
        {
                &quot;&lt;DATE&gt;&quot; =&gt; scalar localtime
        }
 );
 or, at creation:
 my $dynamic = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;global_merge&quot; =&gt; {
                &quot;&lt;DATE&gt;&quot; =&gt; scalar localtime
        }
 );
    </pre> <p>&lt;DATE&gt; will now change to today's date in your message.</p>  <pre> &quot;Hello, list member. This is the list for &lt;DATE&gt;&quot;
    </pre> <p>This is a hash table that populates merge data <b>before</b> individual mail merge items. There is no way to use the same key for both a global_merge and a per-address merge. The global merge will always pick it up and the individual merge will miss it. So, as always, use different keys.</p> </dd> 
<dt>dynamic_message_data</dt> 
<dd>Mail merges are all well and good, they store unique information about a unique email address. But sometimes you want to group together several users and send them the same information based upon some other criteria. That's where dynamic_message_data comes in handy. <p>This is probably easiest explained via examples. dynamic_message_data is a hashref of hashrefs, such as this:</p>  <pre> $dynamic-&gt;dynamic_message_data(
        {
                '&lt;agegroup&gt;' =&gt; {
                        'over70'        =&gt; 'napping',
                        '40-50'         =&gt; 'amassing wealth',
                        '20-40'         =&gt; 'working',
                        'under20'       =&gt; 'playing'
                },
                '&lt;animallover&gt;' =&gt; {
                        'hates_animals' =&gt; &quot;I see you hate animals.&quot;,
                        &quot;likes_animals&quot; =&gt; &quot;I see you like animals.&quot;,
                        &quot;loves_animals&quot; =&gt; &quot;I see you love animals.&quot;
                },
                '&lt;personalized&gt;' =&gt; {
                        'yes'   =&gt; 'Hi there, &lt;name&gt;',
                        'no'    =&gt; 'Hi there'
                }
        }
 );
    </pre> <p>Now then, your merge keys could be defined as such:</p>  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; &lt;age&gt; BULK_DYNAMIC_MESSAGE)]);
    </pre> <p>Your list would be:</p>  <pre> foo@bar.com::Mr. Foo::23::&lt;agegroup&gt;=20-40;&lt;animallover&gt;=hates_animals;&lt;personalized&gt;=yes
 me@there.com::Bob Hope::78::&lt;agegroup&gt;=over70;&lt;animallover&gt;=likes_animals;&lt;personalized&gt;=no
 john@junior.com::John Jr.::14::&lt;agegroup&gt;=under20;&lt;animallover&gt;=likes_animals;&lt;personalized&gt;=yes
    </pre> <p>And finally, your message would be:</p>  <pre> &lt;personalized&gt;. Judging by your age, which is &lt;age&gt;, you should enjoy &lt;agegroup&gt;.
 Oh, and &lt;animallover&gt;
    </pre> <p>The messages sent out would be, respectively:</p>  <pre> Hi there, Mr. Foo. Judging by your age, which is 23, you should enjoy working.
 Oh, and I see you hate animals.
 Hi there. Judging by your age, which is 78, you should enjoy napping.
 Oh, and I see you like animals.
 Hi there, John Jr.. Judging by your age, which is 14, you should enjoy playing.
 Oh, and I see you like animals.
    </pre> <p>See? easy as pie. Your dynamic message should be specified in your merge_keys as BULK_DYNAMIC_MESSAGE, and should be a delimited string (in this case).</p>  <pre> agegroup=20-40;&lt;animallover&gt;=hates_animals;&lt;personilized&gt;=yes
    </pre> <p>You can specify what delimiters you'd like to use. In this case, your dynamic_message_delimiter is ';', and your dynamic_message_value_delimiter is '='.</p> <p>More clearly, this information translates to the following:</p>  <pre> &lt;agegroup&gt;             =&gt; 20-40
 &lt;animallover&gt;  =&gt; hates_animals
 &lt;personilized&gt; =&gt; yes
    </pre> <p>Please note that angle brackets are not required, they're just useful for clarity in our example. This is also perfectly acceptable:</p>  <pre> $dynamic-&gt;dynamic_message_data(
        {
                'agegroup' =&gt; {
                        'over70'        =&gt; 'napping',
                        '40-50'         =&gt; 'amassing wealth',
                        '20-40'         =&gt; 'working',
                        'under20'       =&gt; 'playing'
                }
        }
 );
  me@there.com::Bob Hope::78::agegroup=over70
    </pre> <p>As long as you use the same keys, you're fine.</p> <p>So you should be able to easily see that we'll look up the message associated with being in the agegroup of 20-40, the animallover that hates_animals, and then personilized with a choice of 'yes'.</p> <p>Dynamic message creation is done before mail merging, so you are more than welcome to put mail merge tokens inside your dynamic message, as we did above with the &quot;&lt;personalized&gt;&quot; token, which may include the mail merge token of &quot;&lt;name&gt;&quot;.</p> <p>Don't use the same tokens for mailmerges and dynamic messages, since the system may get confused.</p> <p>Alternatively, instead of a delimited string, you may pass in an arrayref of strings:</p>  <pre> [qw(agegroup=20-40 &lt;animallover&gt;=hates_animals &lt;personilized&gt;=yes)]
    </pre> <p>or an arrayref of arrayrefs:</p>  <pre> [[qw(agegroup 20-40)], [qw(&lt;animallover&gt; hates_animals)], [qw(&lt;personlized&gt; yes)]]
    </pre> <p>or a hashref:</p>  <pre> {
         agegroup               =&gt; 20-40
         animallover    =&gt; hates_animals
         personilized   =&gt; yes
 }
    </pre> <p>Passing in a hashtable is the fastest in terms of internal processing, but there may be additional work on your end to generate the hash. When reading from a file, you should always use delimited strings (since that's what'd be in your file anyway), but from other sources you can experiment with hashrefs or arrayrefs and see which is faster for your uses.</p> <p>dynamic messages apply to <b>only</b> message information. use dynamic_header_data for dynamic pieces in headers.</p> <p>Note that the dynamic message creation will be performed in an arbitrary order. So don't expect to have one piece of the dynamic message populate into your message before another one.</p> <p>There is one special key for dynamic_message_data, &quot;_default&quot;.</p>  <pre> $dynamic-&gt;dynamic_message_data(
        {
                '&lt;agegroup&gt;' =&gt; {
                        'over70'        =&gt; 'napping',
                        '40-50'         =&gt; 'amassing wealth',
                        '20-40'         =&gt; 'working',
                        'under20'       =&gt; 'playing',
                        '_default'      =&gt; 'You have not specified an age group'
                },
                '&lt;animallover&gt;' =&gt; {
                        'hates_animals' =&gt; &quot;I see you hate animals.&quot;,
                        &quot;likes_animals&quot; =&gt; &quot;I see you like animals.&quot;,
                        &quot;loves_animals&quot; =&gt; &quot;I see you love animals.&quot;,
                        &quot;_default&quot;              =&gt; &quot;I don't know how you feel about animals&quot;
                },
                '&lt;personalized&gt;' =&gt; {
                        'yes'   =&gt; 'Hi there, &lt;name&gt;',
                        'no'    =&gt; 'Hi there',
                }
        }
 );
    </pre> <p>It should be fairly obvious - if that key is not specified, then the _default value is used. Using our earlier example, with the following list:</p>  <pre> foo@bar.com::Mr. Foo::23::&lt;agegroup&gt;=20-40
    </pre> <p>And the same message of:</p>  <pre> &lt;personalized&gt;. Judging by your age, which is &lt;age&gt;, you should enjoy &lt;agegroup&gt;.
 Oh, and &lt;animallover&gt;
    </pre> <p>The messages sent out would be, respectively:</p>  <pre> . Judging by your age, which is 23, you should enjoy working.
 Oh, and I don't know how you feel about animals.
    </pre> <p>Note that since &lt;agegroup&gt; was specified, we used that value. Since &lt;animallover&gt; was not specified, the default was used, and since &lt;personalized&gt; was not specified and has no default, it was simply wiped out.</p> </dd> 
<dt>dynamic_message_delimiter</dt> 
<dd>If you're reading in from a file, you can't have arrayrefs, hashrefs, whatever. They don't store nicely in text. So your data will probably be a delimited string. In that case, you need to know the delimiter. Set it with dynamic_message_delimiter. Note that your dynamic message data is just an entry in your merge data. We'll assume a merge_delimiter of '::' and a dynamic_message_value_delimiter of '=' for these examples  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; BULK_DYNAMIC_MESSAGE)]);
 #in your list
 jim@jimandkoka.com::Jim::agegroup=20-40;animallover=yes
 #then
 $dynamic-&gt;dynamic_message_delimiter(&quot;;&quot;);
 #in your list
 jim@jimandkoka.com::Jim::agegroup=20-40&amp;animallover=yes
 #then
 $dynamic-&gt;dynamic_message_delimiter('&amp;');
 #in your list
 jim@jimandkoka.com::Jim::agegroup=20-40,,animallover=yes
 #then
 $dynamic-&gt;dynamic_message_delimiter(',,');
    </pre> <p>Just be sure that your delimiting string occurs *only* as the delimiter and is never embedded in your data. No escaping of a delimiter is possible.</p> </dd> 
<dt>dynamic_message_value_delimiter</dt> 
<dd>If you're reading in from a file, you can't have arrayrefs, hashrefs, whatever. They don't store nicely in text. So your data will probably be a delimited string. In that case, you need to know the delimiter. Set it with dynamic_message_delimiter. Note that your dynamic message data is just an entry in your merge data. We'll assume a merge_delimiter of '::' and a dynamic_message_delimiter of ';' for these examples  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; BULK_DYNAMIC_MESSAGE)]);
 #in your list
 jim@jimandkoka.com::Jim::agegroup=20-40;animallover=yes
 #then
 $dynamic-&gt;dynamic_message_value_delimiter(&quot;=&quot;);
 #in your list
 jim@jimandkoka.com::Jim::agegroup:=20-40;animallover:=yes
 #then
 $dynamic-&gt;dynamic_message_value_delimiter(':=');
 #in your list
 jim@jimandkoka.com::Jim::agegroup--20-40;animallover--yes
 #then
 $dynamic-&gt;dynamic_message_value_delimiter('--');
    </pre> <p>Just be sure that your delimiting string occurs *only* as the delimiter and is never embedded in your data. No escaping of a delimiter is possible.</p> </dd> 
<dt>dynamic_header_data</dt> 
<dd>Mail merges are all well and good, they store unique information about a unique email address. But sometimes you want to group together several users and send them the same information based upon some other criteria. That's where dynamic_message_data comes in handy. dynamic_header_data is virtually identical to dynamic_message_data in terms of behavior, but it operates on the message header instead of the message instelf. <p>This is probably easiest explained via examples. dynamic_header_data is a hashref of hashrefs, such as this:</p>  <pre> $dynamic-&gt;dynamic_header_data(
        {
                'Subject' =&gt; {
                        'polite'        =&gt; &quot;Hello, sir&quot;,
                        &quot;impolite&quot;      =&gt; &quot;Hello&quot;,
                        &quot;rude&quot;          =&gt; &quot;Hey, jerk-off&quot;
                },
                'Reply-To' =&gt; {
                        'useful'                =&gt; 'return@myaddress.com',
                        'semiuseful'    =&gt; 'filteredreturn@myaddress.com',
                        'useless'               =&gt; 'nowhere@noemail.com'
                },
                'X-Type' =&gt; {
                        'premium'               =&gt; &quot;All Services are available&quot;,
                        &quot;gold&quot;                  =&gt; &quot;Most servies are available&quot;,
                        &quot;none&quot;                  =&gt; &quot;No services are available&quot;
                }
        }
 );
    </pre> <p>Now then, your merge keys could be defined as such:</p>  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; &lt;age&gt; BULK_DYNAMIC_MESSAGE BULK_DYNAMIC_HEADERS)]);
    </pre> <p>Your list would be:</p>  <pre> foo@bar.com::Mr. Foo::23::agegroup=20-40;animallover=hates_animals;personalized=yes::Subject=polite;Reply-To:useful;X-Type:gold
 me@there.com::Bob Hope::78::agegroup=over70;animallover=likes_animals;personalized=no::Subject=rude;Reply-To:useful;X-Type:premium
 john@junior.com::John Jr.::14::agegroup=under20;animallover=likes_animals;personalized=yes::Subject=impolite;Reply-To:useless;X-Type:none
    </pre> <p>The messages sent out would have the following headers, respectively:</p>  <pre> Subject : Hello, sir
 Reply-To: return@myaddress.com
 X-Type  : Most services are available
 Subject : Hey, jerk-off
 Reply-To: return@myaddress.com
 X-Type  : All Services are available
 Subject : Hello
 Reply-To: nowhere@noemail.com
 X-Type  : No services are available
    </pre> <p>See? easy as pie. Your dynamic headers should be specified in your merge_keys as BULK_DYNAMIC_HEADERS, and should be a delimited string (in this case).</p> <p>Subject=polite;Reply-To=useful;X-Type=gold</p> <p>You can specify what delimiters you'd like to use. In this case, your dynamic_header_delimiter is ';', and your dynamic_header_value_delimiter is '='.</p> <p>More clearly, this information translates to the following:</p>  <pre> Subject                =&gt; polite
 Reply-To               =&gt; useful
 X-Type                 =&gt; gold
    </pre> <p>Note that unlike dynamic_message_data, the key in this case is not used to substitute out a string in your headers (or message), the key is used to name the header that is appended on the message.</p> <p>Dynamic header creation is done before mail merging, so you are more than welcome to put mail merge tokens inside your dynamic headers.</p> <p>Don't use the same tokens for mailmerges and dynamic headers, since the system may get confused.</p> <p>Alternatively, instead of a delimited string, you may pass in an arrayref of strings:</p>  <pre> [qw(Subject=polite Reply-To=useful X-Type:gold)]
    </pre> <p>or an arrayref of arrayrefs:</p>  <pre> [[qw(Subject polite)], [qw(Reply-To useful)], [qw(X-Type gold)]]
    </pre> <p>or a hashref:</p>  <pre> {
         Subject                =&gt; polite
         Reply-To               =&gt; useful
         X-Type                 =&gt; gold
 }
    </pre> <p>Passing in a hashtable is the fastest in terms of internal processing, but there may be additional work on your end to generate the hash. When reading from a file, you should always use delimited strings (since that's what'd be in your file anyway), but from other sources you can experiment with hashrefs or arrayrefs and see which is faster for your uses.</p> <p>dynamic headers apply to <b>only</b> header information. use dynamic_message_data for dynamic pieces in messages.</p> <p>Note that the dynamic header creation will be performed in an arbitrary order. So don't expect to have one piece of the dynamic header populate into your message before another one.</p> <p>There is one special key for dynamic_header_data, &quot;_default&quot;.</p>  <pre> $dynamic-&gt;dynamic_message_data(
        {
                'Subject' =&gt; {
                        'polite'        =&gt; &quot;Hello, sir&quot;,
                        &quot;impolite&quot;      =&gt; &quot;Hello&quot;,
                        &quot;rude&quot;          =&gt; &quot;Hey, jerk-off&quot;,
                        '_default'      =&gt; &quot;Default subject&quot;,
                },
                'Reply-To' =&gt; {
                        'useful'                =&gt; 'return@myaddress.com',
                        'semiuseful'    =&gt; 'filteredreturn@myaddress.com',
                        'useless'               =&gt; 'nowhere@noemail.com',
                        '_default&quot;              =&gt; 'reply@to.com'
                },
                'X-Type' =&gt; {
                        'premium'               =&gt; &quot;All Services are available&quot;,
                        &quot;gold&quot;                  =&gt; &quot;Most servies are available&quot;,
                        &quot;none&quot;                  =&gt; &quot;No services are available&quot;
                }
        }
 );
    </pre> <p>Behavior is similar to that of _default in dynamic_message_data. If a header is specified, it is used. If no value is specified, it will attempt to use the _default value. But, in this case, if there is no value passed and no default, then the header just won't be set. Unless it is one of the speciality headers, such as From. In that case, it will attempt a specific dynamic_message_data value for From, then the &quot;_default&quot; value in dynamic_message_data for from, and then finally the -&gt;From value itself.</p> <p>If there's a header specified in -&gt;dynamic_header_data, it will be preferred to use over one set via -&gt;header.</p> <p>i.e., the order that a header will be checked is:</p>  <pre> 1) Is there a specific header key for the header? (Subject =&gt; polite)
 2) Is there a default header key for the header? (Subject =&gt; _default)
 3) Is this a specialty header (i.e., -&gt;From), and is that set? ($bulk-&gt;From())
 4) Is there a generic, non-dynamic header set? (-&gt;header('Foo'))
    </pre> <p>Headers will not be set more than once, no matter how many places you specify them.</p> </dd> 
<dt>dynamic_header_delimiter</dt> 
<dd>If you're reading in from a file, you can't have arrayrefs, hashrefs, whatever. They don't store nicely in text. So your data will probably be a delimited string. In that case, you need to know the delimiter. Set it with dynamic_header_delimiter. Note that your dynamic header data is just an entry in your merge data. We'll assume a merge_delimiter of '::' and a dynamic_header_value_delimiter of '=' for these examples  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; BULK_DYNAMIC_HEADERS)]);
 #in your list
 jim@jimandkoka.com::Jim::Subject=polite;Reply-To=useful
 #then
 $dynamic-&gt;dynamic_message_delimiter(&quot;;&quot;);
 #in your list
 jim@jimandkoka.com::Jim::Subject=polite&amp;Reply-To=useful
 #then
 $dynamic-&gt;dynamic_message_delimiter('&amp;');
 #in your list
 jim@jimandkoka.com::Jim::Subject=polite,,Reply-To=useful
 #then
 $dynamic-&gt;dynamic_message_delimiter(',,');
    </pre> <p>Just be sure that your delimiting string occurs *only* as the delimiter and is never embedded in your data. No escaping of a delimiter is possible.</p> </dd> 
<dt>dynamic_header_value_delimiter</dt> 
<dd>If you're reading in from a file, you can't have arrayrefs, hashrefs, whatever. They don't store nicely in text. So your data will probably be a delimited string. In that case, you need to know the delimiter. Set it with dynamic_header_delimiter. Note that your dynamic header data is just an entry in your merge data. We'll assume a merge_delimiter of '::' and a dynamic_header_delimiter of ';' for these examples  <pre> -&gt;merge_keys([qw(BULK_EMAIL &lt;name&gt; BULK_DYNAMIC_HEADERS)]);
 #in your list
 jim@jimandkoka.com::Jim::Subject=polite;Reply-To=useful
 #then
 $dynamic-&gt;dynamic_message_value_delimiter(&quot;=&quot;);
 #in your list
 jim@jimandkoka.com::Jim::Subject:=polite;Reply-To:=useful
 #then
 $dynamic-&gt;dynamic_message_value_delimiter(':=');
 #in your list
 jim@jimandkoka.com::Jim::Subject--polite;Reply-To--useful
 #then
 $dynamic-&gt;dynamic_message_value_delimiter('--');
    </pre> <p>Just be sure that your delimiting string occurs *only* as the delimiter and is never embedded in your data. No escaping of a delimiter is possible.</p> </dd> 
<dt>quotemeta</dt> 
<dd>boolean flag. 1/0 <p>While mailmerging, you can specify keys that would contain regex meta data.</p> <p>For example:</p>  <pre> -&gt;merge_keys [qw(*name* BULK_EMAIL)]
    </pre> <p>Would generate an error, because the * character has special meaning to a regex. With quotemeta turned on, you can use that as a token because it will be quoted when used in the regex.</p> <p>It is <b>highly</b> recommended that you leave quotemeta set to 1. Set it to 0 only if you really know what you're doing.</p> </dd> 
<dt>use_envelope</dt> 
<dd>In this subclass, use_envelope is a method that will always return 0. <p>For Dynamic messages, it's impossible to use the envelope. Sorry, gang, if you want to use mail merges, then you can't use the added speed that the envelope provides you with.</p> <p>And it only makes sense, because envelope sending sends the exact same message to multiple people. If you're doing a mail merge, then you're customizing each message, so it wouldn't make sense to send that thing to multiple people.</p> <p>For raw speed, use Mail::Bulkmail and use_envelope =&gt; 1. For mail merges, use this.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>extractEmail</dt> 
<dd>extractEmail is an overridden method from Mail::Bulkmail. Most of the time when you're in Mail::Bulkmail::Dynamic, the data structure that's passed around internally is a hashref, and the email address is at the key BULK_EMAIL. <p>This extracts that key and returns it. Again, this method is used internally and is not something you need to worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD001 - no BULK_EMAIL defined
    </pre> </dd> 
<dt>extractSender</dt> 
<dd>extractSender is an overridden method from Mail::Bulkmail. Most of the time when you're in Mail::Bulkmail::Dynamic, the data structure that's passed around internally is a hashref, and the sender is at the key BULK_SENDER. <p>This extracts that key and returns it. Again, this method is used internally and is not something you need to worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD015 - no BULK_SENDER defined
    </pre> </dd> 
<dt>extractReplyTo</dt> 
<dd>extractReplyTo is an overridden method from Mail::Bulkmail. Most of the time when you're in Mail::Bulkmail::Dynamic, the data structure that's passed around internally is a hashref, and the email address is at the key BULK_REPLYTO. <p>This extracts that key and returns it. Again, this method is used internally and is not something you need to worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD016 - no BULK_REPLYTO defined
    </pre> </dd> 
<dt>buildHeaders</dt> 
<dd>Another overridden method from Mail::Bulkmail. This one constructs headers and also includes any dynamic headers, if they have been specified in BULK_DYNAMIC_HEADERS. <p>And, finally, it will do a mail merge on all headers (first global, then individual).</p> <p>Still called internally and still something you don't need to worry about.</p> <p>This -&gt;buildHeaders cannot accept the optional second headers_hash parameter</p> <p>This method is known to be able to return:</p>  <pre> MBD013 - cannot bulkmail w/o From
 MBD014 - cannot bulkmail w/o To
    </pre> </dd> 
<dt>buildMessage</dt> 
<dd>Another overridden method from Mail::Bulkmail. This one constructs the message and also includes any dynamic message content, if it has been specified in BULK_DYNAMIC_MESSAGE. <p>And, finally, it will do a mail merge on the message (first global, then individual).</p> <p>Still called internally and still something you don't need to worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD012 - cannot build message w/o message
    </pre> </dd> 
<dt>preprocess</dt> 
<dd>Overridden from Mail::Bulkmail, preprocesses the data returned from getNextLine($bulk-&gt;LIST) and makes sure that Mail::Bulkmail::Dynamic knows how to work with it. Constructs the internal data structures to handle mail merges, dynamic messages, and dynamic headers, for any of those items that are in use. <p>Still called internally and still not something you need to worry about.</p> </dd> 
<dt>buildMessageHash</dt> 
<dd>Given a delimited string, arrayref, or hashref, formats it according to the information contained in merge_keys and returns it. <p>Called internally, and not something you should worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD002 - no merge_delimiter
 MBD003 - different number of keys and values
 MBD004 - cannot build merge hash
    </pre> </dd> 
<dt>buildDynamicMessageHash</dt> 
<dd>Given a delimited string, arrayref, or hashref, formats it according to the information contained in dynamic_message_data and returns it. <p>Called internally, and not something you should worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD005 - cannot split w/o dynamic_message_delimiter
 MBD006 - cannot split w/o dynamic_message_value_delimiter
 MBD007 - invalid dynamic message key
 MBD008 - cannot build dynamic message hash
    </pre> </dd> 
<dt>buildDynamicHeaderHash</dt> 
<dd>Given a delimited string, arrayref, or hashref, formats it according to the information contained in dynamic_header_data and returns it. <p>Called internally, and not something you should worry about.</p> <p>This method is known to be able to return:</p>  <pre> MBD008 - cannot split w/o dynamic_header_delimiter
 MBD009 - cannot split w/o dynamic_header_value_delimiter
 MBD010 - invalid dynamic header key
 MBD011 - cannot build dynamic header hash
    </pre> </dd> 
<dt>convert_to_scalar</dt> 
<dd>convert_to_scalar is still used exclusively internally here, and you still don't need to worry about it. The difference is that this time, our data passed in is not just a simple email address - it's a hash. If log_all_data is set to true, then you get back the data in the form that you had originally passed it, arrayref, hashref, or delimited string. <p>Alternatively, the user can decide to just log the email address, if the dynamic and merge information are not important.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>#simple mailing with a list called &quot;./list.txt&quot;. Note that this is inefficient, since we're not merging we #could just use Mail::Bulkmail instead.</p>

<pre> my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;LIST&quot;          =&gt; &quot;./list.txt&quot;,
        &quot;Subject&quot;       =&gt; &quot;A test message&quot;,
        &quot;Message&quot;       =&gt; &quot;This is my test message&quot;,
        &quot;From&quot;          =&gt; 'me@mydomain.com',
        &quot;Reply-To&quot;      =&gt; 'replies@mydomain.com'
 ) || die Mail::Bulkmail::Dynamic-&gt;error();
 $bulk-&gt;bulkmail || die $bulk-&gt;error;
</pre>
<p>#simple merge example. Assume that this is your list file:</p>

<pre> test1@yourdomain.com::Person #1
 test2@yourdomain.com::Person #2
 test3@yourdomain.com::Person #3
 my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;LIST&quot;          =&gt; &quot;./list.txt&quot;,
        &quot;Subject&quot;       =&gt; &quot;A test message&quot;,
        &quot;Message&quot;       =&gt; &quot;This is my test message just for you. And your name is NAME.&quot;,
        &quot;From&quot;          =&gt; 'me@mydomain.com',
        &quot;Reply-To&quot;      =&gt; 'replies@mydomain.com',
        &quot;merge_keys&quot; =&gt; [qw(BULK_EMAIL NAME)]
 ) || die Mail::Bulkmail::Dynamic-&gt;error();
 $bulk-&gt;bulkmail || die $bulk-&gt;error;
</pre>
<p>#simple dynamic message example. Assume that this is your list file:</p>

<pre> test1@yourdomain.com::Person #1::personal_message=mess1
 test2@yourdomain.com::Person #2::personal_message=mess2
 test3@yourdomain.com::Person #3::personal_message=mess3
 my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;LIST&quot;          =&gt; &quot;./list.txt&quot;,
        &quot;Subject&quot;       =&gt; &quot;A test message&quot;,
        &quot;Message&quot;       =&gt; &quot;This is my test message. And here's something personalized for you : personal_message&quot;,
        &quot;From&quot;          =&gt; 'me@mydomain.com',
        &quot;Reply-To&quot;      =&gt; 'replies@mydomain.com',
        &quot;merge_keys&quot; =&gt; [qw(BULK_EMAIL NAME)],
        &quot;dynamic_message_data&quot; =&gt; {
                &quot;message&quot; =&gt; {
                        &quot;mess1&quot; =&gt; &quot;Greetings, NAME&quot;,
                        &quot;mess2&quot; =&gt; &quot;Hello there, &quot;NAME&quot;,
                        &quot;mess3&quot; =&gt; &quot;Hiya, NAME&quot;
                }
        }
 ) || die Mail::Bulkmail::Dynamic-&gt;error();
 $bulk-&gt;bulkmail || die $bulk-&gt;error;
</pre>
<p>#simple dynamic message example with two dynamic components. Assume that this is your list file:</p>

<pre> test1@yourdomain.com::Person #1::personal_message=mess1;addendum=one
 test2@yourdomain.com::Person #2::personal_message=mess2;addendum=two
 test3@yourdomain.com::Person #3::personal_message=mess3;addendum=three
 my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;LIST&quot;          =&gt; &quot;./list.txt&quot;,
        &quot;Subject&quot;       =&gt; &quot;A test message&quot;,
        &quot;Message&quot;       =&gt; &quot;This is my test message. And here's something personalized for you : personal_message. addendum&quot;,
        &quot;From&quot;          =&gt; 'me@mydomain.com',
        &quot;Reply-To&quot;      =&gt; 'replies@mydomain.com',
        &quot;merge_keys&quot; =&gt; [qw(BULK_EMAIL NAME)],
        &quot;dynamic_message_data&quot; =&gt; {
                &quot;message&quot; =&gt; {
                        &quot;mess1&quot; =&gt; &quot;Greetings, NAME&quot;,
                        &quot;mess2&quot; =&gt; &quot;Hello there, &quot;NAME&quot;,
                        &quot;mess3&quot; =&gt; &quot;Hiya, NAME&quot;
                },
                'addendum' =&gt; {
                        'one'   =&gt; 'You have received addendum #1',
                        'two'   =&gt; &quot;You're getting addendum number two&quot;,
                        &quot;three&quot; =&gt; &quot;3 is what you get&quot;
                }
        }
 ) || die Mail::Bulkmail::Dynamic-&gt;error();
 $bulk-&gt;bulkmail || die $bulk-&gt;error;
</pre>
<p>#simple dynamic message example with a dynamic message, and a dynamic header component. Assume that this is your list file:</p>

<pre> test1@yourdomain.com::Person #1::personal_message=mess1;addendum=one::Subject=subject1
 test2@yourdomain.com::Person #2::personal_message=mess2;addendum=two::Subject=subject1
 test3@yourdomain.com::Person #3::personal_message=mess3;addendum=three::Subject=subject3
 my $bulk = Mail::Bulkmail::Dynamic-&gt;new(
        &quot;LIST&quot;          =&gt; &quot;./list.txt&quot;,
        &quot;Subject&quot;       =&gt; &quot;A test message&quot;,
        &quot;Message&quot;       =&gt; &quot;This is my test message. And here's something personalized for you : personal_message. addendum&quot;,
        &quot;From&quot;          =&gt; 'me@mydomain.com',
        &quot;Reply-To&quot;      =&gt; 'replies@mydomain.com',
        &quot;merge_keys&quot; =&gt; [qw(BULK_EMAIL NAME)],
        &quot;dynamic_message_data&quot; =&gt; {
                &quot;message&quot; =&gt; {
                        &quot;mess1&quot; =&gt; &quot;Greetings, NAME&quot;,
                        &quot;mess2&quot; =&gt; &quot;Hello there, &quot;NAME&quot;,
                        &quot;mess3&quot; =&gt; &quot;Hiya, NAME&quot;
                },
                'addendum' =&gt; {
                        'one'   =&gt; 'You have received addendum #1',
                        'two'   =&gt; &quot;You're getting addendum number two&quot;,
                        &quot;three&quot; =&gt; &quot;3 is what you get&quot;
                }
        },
        &quot;dynamic_header_data&quot; =&gt; {
                &quot;Subject&quot; =&gt; {
                        &quot;subject1&quot; =&gt; &quot;you're getting test message #1&quot;,
                        &quot;subject2&quot; =&gt; &quot;you're getting test message #2&quot;,
                        &quot;subject3&quot; =&gt; &quot;you're getting test message #3&quot;
                }
        }
 ) || die Mail::Bulkmail::Dynamic-&gt;error();
 $bulk-&gt;bulkmail || die $bulk-&gt;error;
</pre> <h2>SEE ALSO</h2>
<p>Mail::Bulkmail, Mail::Bulkmail::Server</p> <h2>COPYRIGHT (again)</h2>
<p>Copyright and (c) 1999, 2000, 2001, 2002, 2003 James A Thomason III (jim@jimandkoka.com). All rights reserved. Mail::Bulkmail::Dynamic is distributed under the terms of the Perl Artistic License.</p> <h2>CONTACT INFO</h2>
<p>So you don't have to scroll all the way back to the top, I'm Jim Thomason (jim@jimandkoka.com) and feedback is appreciated. Bug reports/suggestions/questions/etc. Hell, drop me a line to let me know that you're using the module and that it's made your life easier. :-)</p>
