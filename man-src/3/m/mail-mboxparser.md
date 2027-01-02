---
title: "Mail::MboxParser(3)"
name: "mail-mboxparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mboxparser/"
description: "Mail::MboxParser – read-only access to UNIX-mailboxes"
---

<p>Mail::MboxParser – read-only access to UNIX-mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::MboxParser;
    my $parseropts = {
        enable_cache    =&gt; 1,
        enable_grep     =&gt; 1,
        cache_file_name =&gt; 'mail/cache-file',
    };
    my $mb = Mail::MboxParser-&gt;new('some_mailbox', 
                                    decode     =&gt; 'ALL',
                                    parseropts =&gt; $parseropts);
    # -----------
    
    # slurping
    for my $msg ($mb-&gt;get_messages) {
        print $msg-&gt;header-&gt;{subject}, "\n";
        $msg-&gt;store_all_attachments(path =&gt; '/tmp');
    }
    # iterating
    while (my $msg = $mb-&gt;next_message) {
        print $msg-&gt;header-&gt;{subject}, "\n";
        # ...
    }
    # we forgot to do something with the messages
    $mb-&gt;rewind;
    while (my $msg = $mb-&gt;next_message) {
        # iterate again
        # ...
    }
    # subscripting one message after the other
    for my $idx (0 .. $mb-&gt;nmsgs - 1) {
        my $msg = $mb-&gt;get_message($idx);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module attempts to provide a simplified access to standard UNIX-mailboxes. It offers only a subset of methods to get 'straight to the point'. More sophisticated things can still be done by invoking any method from MIME::Tools on the appropriate return values.</p>
<p>Mail::MboxParser has not been derived from Mail::Box and thus isn't acquainted with it in any way. It, however, incorporates some invaluable hints by the author of Mail::Box, Mark Overmeer.</p> <h2>METHODS</h2>
<p>See also the section ERROR-HANDLING much further below.</p>
<p>More to that, see the relevant manpages of Mail::MboxParser::Mail, Mail::MboxParser::Mail::Body and Mail::MboxParser::Mail::Convertable for a description of the methods for these objects.</p>
<dl> 
<dt><b>new(mailbox, options)</b></dt> 
 
<dt><b>new(scalar-ref, options)</b></dt> 
 
<dt><b>new(array-ref, options)</b></dt> 
 
<dt><b>new(filehandle, options)</b></dt> 
<dd>This creates a new MboxParser-object opening the specified 'mailbox' with either absolute or relative path. <p><b>new()</b> can also take a reference to a variable containing the mailbox either as one string (reference to a scalar) or linewise (reference to an array), or a filehandle from which to read the mailbox.</p> <p>The following option(s) may be useful. The value in brackets below the key is the default if none given.</p>  <pre>    key:      | value:     | description:
    ==========|============|===============================
    decode    | 'NEVER'    | never decode transfer-encoded
    (NEVER)   |            | data
              |------------|-------------------------------
              | 'BODY'     | will decode body into a human-
              |            | readable format
              |------------|-------------------------------
              | 'HEADER'   | will decode header fields if
              |            | any is encoded
              |------------|-------------------------------
              | 'ALL'      | decode any data
    ==========|============|===============================
    uudecode  | 1          | enable extraction of uuencoded
    (0)       |            | attachments in MIME::Parser
              |------------|-------------------------------
              | 0          | uuencoded attachments are
              |            | treated as plain body text
    ==========|============|===============================
    newline   | 'UNIX'     | UNIXish line-endings 
    (AUTO)    |            | (&quot;\n&quot; aka \012)
              |------------|-------------------------------
              | 'WIN'      | Win32 line-endings
              |            | (&quot;\n\r&quot; aka \012\015)
              |------------|-------------------------------
              | 'AUTO'     | try to do autodetection
              |------------|-------------------------------
              | custom     | a user-given value for totally
              |            | borked mailboxes
    ==========|============|===============================
    oldparser | 1          | uses the old (and slower) 
    (0)       |            | parser (but guaranteed to show
              |            | the old behaviour)
              |------------|-------------------------------
              | 0          | uses Mail::Mbox::MessageParser
    ==========|============|===============================
    parseropts|            | see &quot;Specifying parser opts&quot;
              |            | below
    ==========|============|===============================
    </pre> <p>The <i>newline</i> option comes in handy if you have a mbox-file that happens to not conform to the rules of your operating-system's character semantics one way or another. One such scenario: You are using the module under Win but deliberately have mailboxes with UNIX-newlines (or the other way round). If you do not give this option, 'AUTO' is assumed and some basic tests on the mailbox are performed. This autoedection is of course not capable of detecting cases where you use something like '#DELIMITER' as line-ending. It can as to yet only distinguish between UNIX and Win32ish newlines. You may be lucky and it even works for Macintoshs. If you have more extravagant wishes, pass a costum value:</p>  <pre>    my $mb = new Mail::MboxParser (&quot;mbox&quot;, newline =&gt; '#DELIMITER');
    </pre> <p>You can't use regexes here since internally this relies on the $/ var ($INPUT_RECORD_SEPERATOR, that is).</p> <p>When passing either a scalar-, array-ref or \*STDIN as first-argument, an anonymous tmp-file is created to hold the data. This procedure is hidden away from the user so there is no need to worry about it. Since a tmp-file acts just like an ordinary mailbox-file you don't need to be concerned about loss of data or so once you have been walking through the mailbox-data. No data will be lost and it'll all be fine and smooth.</p> </dd>
</dl> <h3>Specifying parser options</h3>
<p>When available, the module will use &quot;Mail::Mbox::MessageParser&quot; to do the parsing. To get the most speed out of it, you can tweak some of its options. Arguably, you even have to do that in order to make it use caching. Options for the parser are given via the <i>parseropts</i> switch that expects a reference to a hash as values. The values you can specify are:</p>
<dl> 
<dt>enable_cache</dt> 
<dd>When set to a true value, caching is used <b>but only</b> if you gave <i>cache_file_name</i>. There is no default value here!</dd> 
<dt>cache_file_name</dt> 
<dd>The file used for caching. This option is mandatory if <i>enable_cache</i> is true.</dd> 
<dt>enable_grep</dt> 
<dd>When set to a true value (which is the default), the extern <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) is used to speed up parsing. If your system does not provide a usable grep implementation, it silently falls back to the pure Perl parser.</dd>
</dl>
<p>When the module was unable to create a &quot;Mail::Mbox::MessageParser&quot; object, it will fall back to the old parser in the hope that the construction of the object then succeeds.</p>
<dl> 
<dt><b>open(source, options)</b></dt> 
<dd>Takes exactly the same arguments as <b>new()</b> does just that it can be used to change the characteristics of a mailbox on the fly.</dd> 
<dt><b>get_messages</b></dt> 
<dd>Returns an array containing all messages in the mailbox respresented as Mail::MboxParser::Mail objects. This method is _minimally_ quicker than iterating over the mailbox using &quot;next_message&quot; but eats much more memory. Memory-usage will grow linearly for each new message detected since this method creates a huge array containing all messages. After creating this array, it will be returned.</dd> 
<dt><b>get_message(n)</b></dt> 
<dd>Returns the n-th message (first message has index 0) in a mailbox. Examine &quot;$mb-&gt;error&quot; which contains an error-string if the message does not exist. In this case, &quot;get_message&quot; returns undef.</dd> 
<dt><b>next_message</b></dt> 
<dd>This lets you iterate over a mailbox one mail after another. The great advantage over &quot;get_messages&quot; is the very low memory-comsumption. It will be at a constant level throughout the execution of your script. Secondly, it almost instantly begins spitting out Mail::MboxParser::Mail-objects since it doesn't have to slurp in all mails before returing them.</dd> 
<dt><b>set_pos(n)</b></dt> 
 
<dt><b>rewind</b></dt> 
 
<dt><b>current_pos</b></dt> 
<dd>These three methods deal with the position of the internal filehandle backening the mailbox. Once you have iterated over the whole mailbox using &quot;next_message&quot; MboxParser has reached the end of the mailbox and you have to do repositioning if you want to iterate again. You could do this with either &quot;set_pos&quot; or &quot;rewind&quot;.  <pre>    $mb-&gt;rewind;  # equivalent to
    $mb-&gt;set_pos(0);
    </pre> <p>&quot;current_pos&quot; reveals the current position in the mailbox and can be used to later return to this position if you want to do tricky things. Mark that &quot;current_pos&quot; does *not* return the current line but rather the current character as returned by Perl's <b>tell()</b> function.</p>  <pre>    my $last_pos;
    while (my $msg = $mb-&gt;next_message) {
        # ...
        if ($msg-&gt;header-&gt;{subject} eq 'I was looking for this') {
            $last_pos = $mb-&gt;current_pos;
            last; # bail out here and do something else
        }
    }
    
    # ...
    # ...
    
    # now continue where we stopped:
    $mb-&gt;set_pos($last_pos)
    while (my $msg = $mb-&gt;next_message) {
        # ...
    }
    </pre> <p><b>WARNING: </b> Be very careful with these methods when using the parser of &quot;Mail::Mbox::MessageParser&quot;. This parser maintains its own state and you shouldn't expect it to always be in sync with the state of &quot;Mail::MboxParser&quot;. If you need some finer control over the parsing, better consider to use the public interface as described in the manpage of Mail::Mbox::MessageParser. Use &quot;parser()&quot; to get the underlying parser object.</p> <p>This however may expose you to the same problems turned around: &quot;Mail::MboxParser&quot; may loose its sync with its parser when you do that.</p> <p>Therefore: Just avoid any of the above for now and wait till &quot;Mail::Mbox::MessageParser&quot; has a stable interface.</p> </dd> 
<dt><b>make_index</b></dt> 
<dd>You can force the creation of a message-index with this method. The message-index is a mapping between the index-number of a message (0 .. $mb-&gt;nmsgs - 1) and the byte-position of the filehandle. This is usually done automatically for you once you call &quot;get_message&quot; hence the first call for a particular message will be a little slower since the message-index first has to be built. This is, however, done rather quickly. <p>You can have a peek at the index if you are interested. The following produces a nicely padded table (suitable for mailboxes up to 9.9999...GB ;-).</p>  <pre>    $mb-&gt;make_index;
    for (0 .. $mb-&gt;nmsgs - 1) {
        printf &quot;%5.5d =&gt; %10.10d\n&quot;, 
                $_, $mb-&gt;get_pos($_);
    }
    </pre> </dd> 
<dt><b>get_pos(n)</b></dt> 
<dd>This method takes the index-number of a certain message within the mailbox and returns the corresponding position of the filehandle that represents that start of the file. <p>It is mainly used by &quot;get_message()&quot; and you wouldn't really have to bother using it yourself except for statistical purpose as demonstrated above along with <b>make_index</b>.</p> </dd> 
<dt><b>nmsgs</b></dt> 
<dd>Returns the number of messages in a mailbox. You could naturally also call get_messages in scalar-context, but this one wont create new objects. It just counts them and thus it is much quicker and wont eat a lot of memory.</dd> 
<dt><b>parser</b></dt> 
<dd>Returns the bare &quot;Mail::Mbox::MessageParser&quot; object. If no such object exists returns &quot;undef&quot;. <p>You can use this method to check whether the module actually uses the old or new parser. If &quot;parser&quot; returns a false value, it is using the old parsing routines.</p> </dd>
</dl> <h3>METHODS SHARED BY ALL OBJECTS</h3>
<dl> 
<dt><b>error</b></dt> 
<dd>Call this immediately after one of the methods above that mention a possible error-message.</dd> 
<dt><b>log</b></dt> 
<dd>Sort of internal weirdnesses are recorded here. Again only the last event is saved.</dd>
</dl> <h2>ERROR-HANDLING</h2>
<p>Mail::MboxParser provides a mechanism for you to figure out why some methods did not function as you expected. There are four classes of unexpected behavior:</p>
<dl> 
<dt><b>(1) bad arguments </b></dt> 
<dd>In this case you called a method with arguments that did not make sense, hence you confused Mail::MboxParser. Example:  <pre>  $mail-&gt;store_entity_body;           # wrong, needs two arguments
  $mail-&gt;store_entity_body(0);        # wrong, still needs one more
    </pre> <p>In any of the above two cases, you'll get an error message and your script will exit. The message will, however, tell you in which line of your script this error occured.</p> </dd> 
<dt><b>(2) correct arguments but...</b></dt> 
<dd>Consider this line:  <pre>  $mail-&gt;store_entity_body(50, \*FH); # could be wrong
    </pre> <p>Obviously you did call store_entity_body with the correct number of arguments. That's good because now your script wont just exit. Unfortunately, your program can't know in advance whether the particular mail ($mail) has a 51st entity.</p> <p>So, what to do?</p> <p>Just be brave: Write the above line and do the error-checking afterwards by calling $mail-&gt;error immediately after store_entity_body:</p>  <pre>        $mail-&gt;store_entity_body(50, *\FH);
        if ($mail-&gt;error) {
                print &quot;Oups, something wrong:&quot;, $mail-&gt;error;
        }
    </pre> <p>In the description of the available methods above, you always find a remark when you could use $mail-&gt;error. It always returns a string that you can print out and investigate any further.</p> </dd> 
<dt><b>(3) errors, that never get visible</b></dt> 
<dd>Well, they exist. When you handle MIME-stuff a lot such as attachments etc., Mail::MboxParser internally calls a lot of methods provided by the MIME::Tools package. These work splendidly in most cases, but the MIME::Tools may fail to produce something sensible if you have a very queer or even screwed up mailbox. <p>If this happens you might find information on that when calling $mail-&gt;log. This will give you the more or less unfiltered error-messages produced by MIME::Tools.</p> <p>My advice: Ignore them! If there really is something in $mail-&gt;log it is either because you're mails are totally weird (there is nothing you can do about that then) or these errors are smoothly catched inside Mail::MboxParser in which case all should be fine for you.</p> </dd> 
<dt><b>(4) the apocalyps</b></dt> 
<dd>If nothing seems to work the way it should and $mail-&gt;error is empty, then the worst case has set in: Mail::MboxParser has a bug. <p>Needless to say that there is any way to get around of this. In this case you should contact and I'll examine that.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>I have been working hard on making Mail::MboxParser eat less memory and as quick as possible. Due to that, two time and memory consuming matters are now called on demand. That is, parsing out the MIME-parts and turning the raw header into a hash have become closures.</p>
<p>The drawback of that is that it may get inefficient if you often call</p>

<pre> $mail-&gt;header-&gt;{field}
</pre>
<p>In this case you should probably save the return value of $mail-&gt;header (a hashref) into a variable since each time you call it the raw header is parsed.</p>
<p>On the other hand, if you have a mailbox of, say, 25MB, and hold each header of each message in memory, you'll quickly run out of that. So, you can now choose between more performance and more memory.</p>
<p>This all does not happen if you just parse a mailbox to extract one header-field (eg. subject), work with that and exit. In this case it will need both less memory and is still considerably quicker. :-)</p> <h2>BUGS</h2>
<p>Some mailers have a fancy idea of how a &quot;To: &quot;- or &quot;Cc: &quot;-line should look. I have seen things like:</p>

<pre>        To: &quot;\&quot;John Doe&quot;\&quot; &lt;john.doe@example.com&gt;
</pre>
<p>The splitting into name and email, however, does still work here, but you have to remove these silly double-quotes and backslashes yourself.</p>
<p>The way of counting the messages and detecting them now complies to RFC 822. This is, however, no guarentee that it all works seamlessly. There are just so many mailboxes that get screwed up by mal-formated mails.</p> <h2>TODO</h2>
<p>Apart from new bugs that almost certainly have been introduced with this release, following things still need to be done:</p>
<dl> 
<dt>Transfer-Encoding</dt> 
<dd>Still, only quoted-printable encoding is correctly handled.</dd> 
<dt>Tests</dt> 
<dd>Clean-up of the test-scripts is desperately needed. Now they represent rather an arbitrary selection of tested functions. Some are tested several times while others don't show up at all in the suits.</dd>
</dl> <h2>THANKS</h2>
<p>Thanks to a number of people who gave me invaluable hints that helped me with Mail::Box, notably Mark Overmeer for his hints on more object-orientedness.</p>
<p>Kenn Frankel (kenn AT kenn DOT cc) kindly patched the broken split-header routine and added <b>get_field()</b>.</p>
<p>David Coppit for making me aware of &quot;Mail::Mbox::MessageParser&quot; and designing it the way I needed to make it work for my module.</p> <h2>VERSION</h2>
<p>This is version 0.55.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p>
<p>Copyright (c) 2001-2005 Tassilo von Parseval. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MIME::Entity</p>
<p>Mail::MboxParser::Mail, Mail::MboxParser::Mail::Body, Mail::MboxParser::Mail::Convertable</p>
<p>Mail::Mbox::MessageParser</p>
