---
title: "Mail::SpamAssassin::PerMsgStatus(3)"
name: "mail-spamassassin-permsgstatus"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-permsgstatus/"
description: "Mail::SpamAssassin::PerMsgStatus – per-message status (spam or not-spam)"
---

<p>Mail::SpamAssassin::PerMsgStatus – per-message status (spam or not-spam)</p> <h2>SYNOPSIS</h2>
<pre><code>  my $spamtest = Mail::SpamAssassin-&gt;new({
    'rules_filename'      =&gt; '/etc/spamassassin.rules',
    'userprefs_filename'  =&gt; $ENV{HOME}.'/.spamassassin/user_prefs'
  });
  my $mail = $spamtest-&gt;parse();
  my $status = $spamtest-&gt;check ($mail);
  my $rewritten_mail;
  if ($status-&gt;is_spam()) {
    $rewritten_mail = $status-&gt;rewrite_mail ();
  }
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The Mail::SpamAssassin check() method returns an object of this class. This object encapsulates all the per-message state.</p> <h2>METHODS</h2>
<dl> 
<dt>$status-&gt;check ()</dt> 
<dd>Runs the SpamAssassin rules against the message pointed to by the object.</dd> 
<dt>$status-&gt;<b>learn()</b></dt> 
<dd>After a mail message has been checked, this method can be called. If the score is outside a certain range around the threshold, ie. if the message is judged more-or-less definitely spam or definitely non-spam, it will be fed into SpamAssassin's learning systems (currently the naive Bayesian classifier), so that future similar mails will be caught.</dd> 
<dt>$score = $status-&gt;<b>get_autolearn_points()</b></dt> 
<dd>Return the message's score as computed for auto-learning. Certain tests are ignored:  <pre>  - rules with tflags set to 'learn' (the Bayesian rules)
  - rules with tflags set to 'userconf' (user welcome/block-listing rules, etc)
  - rules with tflags set to 'noautolearn'
    </pre> <p>Also note that auto-learning occurs using scores from either scoreset 0 or 1, depending on what scoreset is used during message check. It is likely that the message check and auto-learn scores will be different.</p> </dd> 
<dt>$score = $status-&gt;<b>get_head_only_points()</b></dt> 
<dd>Return the message's score as computed for auto-learning, ignoring all rules except for header-based ones.</dd> 
<dt>$score = $status-&gt;<b>get_learned_points()</b></dt> 
<dd>Return the message's score as computed for auto-learning, ignoring all rules except for learning-based ones.</dd> 
<dt>$score = $status-&gt;<b>get_body_only_points()</b></dt> 
<dd>Return the message's score as computed for auto-learning, ignoring all rules except for body-based ones.</dd> 
<dt>$score = $status-&gt;<b>get_autolearn_force_status()</b></dt> 
<dd>Return whether a message's score included any rules that are flagged as autolearn_force.</dd> 
<dt>$rule_names = $status-&gt;<b>get_autolearn_force_names()</b></dt> 
<dd>Return a list of comma separated list of rule names if a message's score included any rules that are flagged as autolearn_force.</dd> 
<dt>$isspam = $status-&gt;is_spam ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return 1 for mail determined likely to be spam, 0 if it does not seem spam-like.</dd> 
<dt>$list = $status-&gt;get_names_of_tests_hit ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return a comma-separated string, listing all the symbolic test names of the tests which were triggered by the mail.</dd> 
<dt>$list = $status-&gt;get_names_of_tests_hit_with_scores_hash ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return a pointer to a hash for rule &amp; score pairs for all the symbolic test names and individual scores of the tests which were triggered by the mail.</dd> 
<dt>$list = $status-&gt;get_names_of_tests_hit_with_scores ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return a comma-separated string of rule=score pairs for all the symbolic test names and individual scores of the tests which were triggered by the mail.</dd> 
<dt>$list = $status-&gt;get_names_of_subtests_hit ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return a comma-separated string, listing all the symbolic test names of the meta-rule sub-tests which were triggered by the mail. Sub-tests are the normally-hidden rules, which score 0 and have names beginning with two underscores, used in meta rules. <p>If a parameter of collapsed or dbg is passed, the output will be a condensed array of sub-tests with multiple hits reduced to one entry.</p> <p>If the parameter of dbg is passed, the output will be a condensed string of sub-tests with multiple hits reduced to one entry with the number of hits in parentheses. Some information is also added at the end regarding the multiple hits.</p> </dd> 
<dt>$num = $status-&gt;get_score ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return the message's score.</dd> 
<dt>$num = $status-&gt;get_required_score ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return the score required for a mail to be considered spam.</dd> 
<dt>$num = $status-&gt;get_autolearn_status ()</dt> 
<dd>After a mail message has been checked, this method can be called. It will return one of the following strings depending on whether the mail was auto-learned or not: &quot;ham&quot;, &quot;no&quot;, &quot;spam&quot;, &quot;disabled&quot;, &quot;failed&quot;, &quot;unavailable&quot;. <p>It also returns is flagged with auto_learn_force, it will also include the status and the rules hit. For example: &quot;autolearn_force=yes (AUTOLEARNTEST_BODY)&quot;</p> </dd> 
<dt>$report = $status-&gt;get_report ()</dt> 
<dd>Deliver a &quot;spam report&quot; on the checked mail message. This contains details of how many spam detection rules it triggered. <p>The report is returned as a multi-line string, with the lines separated by &quot;\n&quot; characters.</p> </dd> 
<dt>$preview = $status-&gt;get_content_preview ()</dt> 
<dd>Give a &quot;preview&quot; of the content. <p>This is returned as a multi-line string, with the lines separated by &quot;\n&quot; characters, containing a fully-decoded, safe, plain-text sample of the first few lines of the message body.</p> </dd> 
<dt>$msg = $status-&gt;<b>get_message()</b></dt> 
<dd>Return the object representing the message being scanned.</dd> 
<dt>$status-&gt;rewrite_mail ()</dt> 
<dd>Rewrite the mail message. This will at minimum add headers, and at maximum MIME-encapsulate the message text, to reflect its spam or not-spam status. The function will return a scalar of the rewritten message. <p>The actual modifications depend on the configuration (see &quot;Mail::SpamAssassin::Conf&quot; for more information).</p> <p>The possible modifications are as follows:</p> </dd>
</dl> <dl> 
<dt>To:, From: and Subject: modification on spam mails</dt> 
<dd>Depending on the configuration, the To: and From: lines can have a user-defined RFC 2822 comment appended for spam mail. The subject line may have a user-defined string prepended to it for spam mail.</dd> 
<dt>X-Spam-* headers for all mails</dt> 
<dd>Depending on the configuration, zero or more headers with names beginning with &quot;X-Spam-&quot; will be added to mail depending on whether it is spam or ham.</dd> 
<dt>spam message with report_safe</dt> 
<dd>If report_safe is set to true (1), then spam messages are encapsulated into their own message/rfc822 MIME attachment without any modifications being made. <p>If report_safe is set to false (0), then the message will only have the above headers added/modified.</p> </dd>
</dl> 
<dl> 
<dt>$status-&gt;action_depends_on_tags($tags, $code, @args)</dt> 
<dd>Enqueue the supplied subroutine reference $code, to become runnable when all the specified tags become available. The $tags may be a simple scalar - a tag name, or a listref of tag names. The subroutine &amp;$code when called will be passed a &quot;permessagestatus&quot; object as its first argument, followed by the supplied (optional) list @args .</dd> 
<dt>$status-&gt;set_tag($tagname, $value)</dt> 
<dd>Set a template tag, as used in &quot;add_header&quot;, report templates, etc. This API is intended for use by plugins. Tag names will be converted to an all-uppercase representation internally. Tag names must consist only of [A-Z0-9_] characters and must not contain consecutive underscores. Also the name must not start or end in an underscore, as that is the template tagging format. <p>$value can be a simple scalar (string or number), or a reference to an array, in which case the public method get_tag will join array elements using a space as a separator, returning a single string for backward compatibility.</p> <p>$value can also be a subroutine reference, which will be evaluated each time the template is expanded. The first argument passed by get_tag to a called subroutine will be a PerMsgStatus object (this module's object), followed by optional arguments provided by a caller to get_tag.</p> <p>Note that perl supports closures, which means that variables set in the caller's scope can be accessed inside this &quot;sub&quot;. For example:</p>  <pre>    my $text = &quot;hello world!&quot;;
    $status-&gt;set_tag(&quot;FOO&quot;, sub {
              my $pms = shift;
              return $text;
            });
    </pre> <p>See &quot;Mail::SpamAssassin::Conf&quot;'s &quot;TEMPLATE TAGS&quot; and &quot;CAPTURING TAGS USING REGEX NAMED CAPTURE GROUPS&quot; sections for more details on how template tags are used.</p> </dd> 
<dt>$string = $status-&gt;get_tag($tagname)</dt> 
<dd>Get the current value of a template tag, as used in &quot;add_header&quot;, report templates, etc. This API is intended for use by plugins. Tag names will be converted to an all-uppercase representation internally. <p>See &quot;Mail::SpamAssassin::Conf&quot;'s &quot;TEMPLATE TAGS&quot; and &quot;CAPTURING TAGS USING REGEX NAMED CAPTURE GROUPS&quot; sections for more details on how template tags are used.</p> <p>&quot;undef&quot; will be returned if a tag by that name has not been defined.</p> </dd> 
<dt>$string = $status-&gt;get_tag_raw($tagname, @args)</dt> 
<dd>Similar to &quot;get_tag&quot;, but keeps a tag name unchanged (does not uppercase it), and does not convert arrayref tag values into a single string.</dd> 
<dt>$status-&gt;set_spamd_result_item($subref)</dt> 
<dd>Set an entry for the spamd result log line. $subref should be a code reference for a subroutine which will return a string in 'name=VALUE' format, similar to the other entries in the spamd result line:  <pre>  Jul 17 14:10:47 radish spamd[16670]: spamd: result: Y 22 - ALL_NATURAL,
  DATE_IN_FUTURE_03_06,DIET_1,DRUGS_ERECTILE,DRUGS_PAIN,
  TEST_FORGED_YAHOO_RCVD,TEST_INVALID_DATE,TEST_NOREALNAME,
  TEST_NORMAL_HTTP_TO_IP,UNDISC_RECIPS scantime=0.4,size=3138,user=jm,
  uid=1000,required_score=5.0,rhost=localhost,raddr=127.0.0.1,
  rport=33153,mid=&lt;9PS291LhupY&gt;,autolearn=spam
    </pre> <p>&quot;name&quot; and &quot;VALUE&quot; must not contain &quot;=&quot; or &quot;,&quot; characters, as it is important that these log lines are easy to parse.</p> <p>The code reference will be called by spamd after the message has been scanned, and the PerMsgStatus::check() method has returned.</p> </dd> 
<dt>$status-&gt;finish ()</dt> 
<dd>Indicate that this $status object is finished with, and can be destroyed. <p>If you are using SpamAssassin in a persistent environment, or checking many mail messages from one &quot;Mail::SpamAssassin&quot; factory, this method should be called to ensure Perl's garbage collection will clean up old status objects.</p> </dd> 
<dt>$name = $status-&gt;<b>get_current_eval_rule_name()</b></dt> 
<dd>Return the name of the currently-running eval rule. &quot;undef&quot; is returned if no eval rule is currently being run. Useful for plugins to determine the current rule name while inside an eval test function call.</dd> 
<dt>$status-&gt;get_decoded_body_text_array ()</dt> 
<dd>Returns the message body, with <b>base64</b> or <b>quoted-printable</b> encodings decoded, and non-text parts or non-inline attachments stripped. <p>This is the same result text as used in 'rawbody' rules.</p> <p>It is returned as an array of strings, with each string being a 2-4kB chunk of the body, split from boundaries if possible.</p> </dd> 
<dt>$status-&gt;get_decoded_stripped_body_text_array ()</dt> 
<dd>Returns the message body, decoded (as described in <b>get_decoded_body_text_array()</b>), with HTML rendered, and with whitespace normalized. <p>This is the same result text as used in 'body' rules.</p> <p>It will always render text/html.</p> <p>It is returned as an array of strings, with each string representing one 'paragraph'. Paragraphs, in plain-text mails, are double-newline-separated blocks of multi-line text.</p> </dd> 
<dt>$status-&gt;get (header_name [, default_value])</dt> 
<dd>Returns message headers, pseudo-headers, names, email-addresses or some other parsed values set by modifiers. &quot;header_name&quot; is the name of a mail header such as 'Subject', 'To' etc, or a pseudo/metadata-header like 'ALL', 'X-Spam-Relays-Untrusted' etc. <p>Should be called in list context since SpamAssassin 4.0. This supports returning multiple values for all header and modifier types.</p> <p>If called in scalar context (pre-4.0 style), only first value is returned for modifiers like &quot;:addr&quot; or &quot;:name&quot;.</p> <p>If &quot;default_value&quot; is given, it will be used if the requested &quot;header_name&quot; does not exist. This is mainly useful when called in scalar context to set 'undef' instead of legacy '' return value when header does not exist.</p> <p>Appending &quot;:raw&quot; modifier to the header name will inhibit decoding of quoted-printable or base-64 encoded strings.</p> <p>Appending &quot;:addr&quot; modifier to the header name will return all email-addresses found in the header. It is mainly applicable to header fields 'From', 'Sender', 'To', 'Cc' along with their 'Resent-*' counterparts, and the 'Return-Path'. For example, all of the following will result in &quot;example@foo&quot; (and &quot;example@bar&quot;):</p> </dd>
</dl> <dl> 
<dt>example@foo</dt> 
 
<dt>example@foo (Foo Blah), &lt;example@bar&gt;</dt> 
 
<dt>example@foo, example@bar</dt> 
 
<dt>display: example@foo (Foo Blah), example@bar ;</dt> 
 
<dt>Foo Blah &lt;example@foo&gt;</dt> 
 
<dt>&quot;Foo Blah&quot; &lt;example@foo&gt;</dt> 
 
<dt>&quot;'Foo Blah'&quot; &lt;example@foo&gt;</dt> 

</dl> <p>Appending &quot;:name&quot; modifier to the header name will return all &quot;display names&quot; from the header field. As with &quot;:addr&quot;, it is mainly applicable to header fields 'From', 'Sender', 'To', 'Cc' along with their 'Resent-*' counterparts, and the 'Return-Path'. For example, all of the following will result in &quot;Foo Blah&quot; (and &quot;Bar Baz&quot;). One level of single quotes is stripped too, as it is often seen.</p>
<dl> 
<dt>example@foo (Foo Blah)</dt> 
 
<dt>example@foo (Foo Blah), &quot;Bar Baz&quot; &lt;example@bar<i>gt</i></dt> 
 
<dt>display: example@foo (Foo Blah), example@bar ;</dt> 
 
<dt>Foo Blah &lt;example@foo&gt;</dt> 
 
<dt>&quot;Foo Blah&quot; &lt;example@foo&gt;</dt> 
 
<dt>&quot;'Foo Blah'&quot; &lt;example@foo&gt;</dt> 

</dl> <p>Appending &quot;:host&quot; to the header name will return the first hostname-looking string that ends with a valid TLD. First it tries to find a match after @ character (possible email), then from any part of the header. Normal use of this would be for example 'From:addr:host' to return the hostname portion of a From-address.</p>
<p>Appending &quot;:domain&quot; to the header name implies &quot;:host&quot;, but will return only domain part of the hostname, as returned by <b>RegistryBoundaries::trim_domain()</b>.</p>
<p>Appending &quot;:ip&quot; to the header name, will return the first IPv4 or IPv6 address string found. Could be used for example as 'X-Originating-IP:ip'.</p>
<p>Appending &quot;:revip&quot; to the header name implies &quot;:ip&quot;, but will return the found IP in reverse (usually for DNSBL usage).</p>
<p>Appending &quot;:first&quot; modifier to the header name will return only the first (topmost) header, in case there are multiple ones. Similarly &quot;:last&quot; will select the last one. These affect only the physical header line selection. If selected header is parsed further with &quot;:addr&quot; or similar, it may return multiple results, if the selected header contains multiple addresses.</p>
<p>There are several special pseudo-headers that can be specified:</p>
<dl> 
<dt>&quot;ALL&quot; can be used to mean the text of all the message's headers. Each header is decoded and unfolded to single line, unless called with :raw.</dt> 
 
<dt>&quot;ALL-TRUSTED&quot; can be used to mean the text of all the message's headers that could only have been added by trusted relays.</dt> 
 
<dt>&quot;ALL-INTERNAL&quot; can be used to mean the text of all the message's headers that could only have been added by internal relays.</dt> 
 
<dt>&quot;ALL-UNTRUSTED&quot; can be used to mean the text of all the message's headers that may have been added by untrusted relays. To make this pseudo-header more useful for header rules the 'Received' header that was added by the last trusted relay is included, even though it can be trusted.</dt> 
 
<dt>&quot;ALL-EXTERNAL&quot; can be used to mean the text of all the message's headers that may have been added by external relays. Like &quot;ALL-UNTRUSTED&quot; the 'Received' header added by the last internal relay is included.</dt> 
 
<dt>&quot;ToCc&quot; can be used to mean the contents of both the 'To' and 'Cc' headers.</dt> 
 
<dt>&quot;EnvelopeFrom&quot; is the address used in the 'MAIL FROM:' phase of the SMTP transaction that delivered this message, if this data has been made available by the SMTP server.</dt> 
 
<dt>&quot;MESSAGEID&quot; is a symbol meaning all Message-Id's found in the message; some mailing list software moves the real 'Message-Id' to 'Resent-Message-Id' or 'X-Message-Id' or 'X-Original-Message-ID', then uses its own one in the 'Message-Id' header. The value returned for this symbol is the text from all 4 headers.</dt> 
 
<dt>&quot;X-Spam-Relays-Untrusted&quot; is the generated metadata of untrusted relays the message has passed through</dt> 
 
<dt>&quot;X-Spam-Relays-Trusted&quot; is the generated metadata of trusted relays the message has passed through</dt> 
 
<dt>&quot;X-Spam-Relays-External&quot; is the generated metadata of external relays the message has passed through</dt> 
 
<dt>&quot;X-Spam-Relays-Internal&quot; is the generated metadata of internal relays the message has passed through</dt> 

</dl> 
<dl> 
<dt>$status-&gt;get_uri_list ()</dt> 
<dd>Returns an array of all unique URIs found in the message. It takes a combination of the URIs found in the rendered (decoded and HTML stripped) body and the URIs found when parsing the HTML in the message. Will also set $status-&gt;{uri_list} (the array as returned by this function). <p>The returned array will include the &quot;raw&quot; URI as well as &quot;slightly cooked&quot; versions. For example, the single URI 'http://%77&amp;#00119;%77.example.com/' will get turned into: ( 'http://%77&amp;#00119;%77.example.com/', 'http://www.example.com/' )</p> </dd> 
<dt>$status-&gt;get_uri_detail_list ()</dt> 
<dd>Returns a hash reference of all unique URIs found in the message and various data about where the URIs were found in the message. It takes a combination of the URIs found in the rendered (decoded and HTML stripped) body and the URIs found when parsing the HTML in the message. Will also set $status-&gt;{uri_detail_list} (the hash reference as returned by this function). <p>The hash format looks something like this:</p>  <pre>  raw_uri =&gt; {
    types =&gt; { a =&gt; 1, img =&gt; 1, parsed =&gt; 1, domainkeys =&gt; 1,
               unlinked =&gt; 1, schemeless =&gt; 1 },
    cleaned =&gt; [ canonicalized_uri ],
    anchor_text =&gt; [ &quot;click here&quot;, &quot;no click here&quot; ],
    domains =&gt; { domain1 =&gt; 1, domain2 =&gt; 1 },
    hosts =&gt; { host1 =&gt; domain1, host2 =&gt; domain2 },
  }
    </pre> <p>&quot;raw_uri&quot; is whatever the URI was in the message itself (http://spamassassin.apache%2Eorg/). Uris parsed from text will be prefixed with scheme if missing (http://, mailto: etc). HTML uris are as found.</p> <p>&quot;types&quot; is a hash of the HTML tags (lowercase) which referenced the raw_uri. <i>parsed</i> is a faked type which specifies that the raw_uri was seen in the rendered text. <i>domainkeys</i> is defined when raw_uri was found from DK/DKIM d= field. <i>unlinked</i> is defined when it's assumed that MUA will not linkify uri (found in body without scheme or www. prefix). <i>schemeless</i> is always added for uris without scheme, regardless of linkifying (i.e. email address found in body without mailto:).</p> <p>&quot;cleaned&quot; is an array of the raw and canonicalized version of the raw_uri (http://spamassassin.apache%2Eorg/, https://spamassassin.apache.org/).</p> <p>&quot;anchor_text&quot; is an array of the anchor text (text between &lt;a&gt; and &lt;/a&gt;), if any, which linked to the URI.</p> <p>&quot;domains&quot; is a hash of the domains found in the canonicalized URIs.</p> <p>&quot;hosts&quot; is a hash of unstripped hostnames found in the canonicalized URIs as hash keys, with their domain part stored as a value of each hash entry.</p> </dd> 
<dt>$status-&gt;add_uri_detail_list ($raw_uri, $types, $source, $valid_domain)</dt> 
<dd>Adds values to internal uri_detail_list. When used from Plugins, recommended to call from parsed_metadata (along with register_method_priority, -10) so other Plugins calling <b>get_uri_detail_list()</b> will see it. <p>&quot;raw_uri&quot; is the URI to be added. The only required parameter.</p> <p>&quot;types&quot; is an optional hash reference, contents are added to uri_detail_list-&gt;{types} (see get_uri_detail_list for known keys). <i>parsed</i> is default is no hash given. <i>nocanon</i> does not run uri_list_canonicalize (no redirector, uri fixing). <i>noclean</i> skips adding uri_detail_list-&gt;{cleaned}, so it would not be used in &quot;uri&quot; rule checks, but domain/hosts would still be used for URIBL/RBL purposes.</p> <p>&quot;source&quot; is an optional simple string, only used for debug logging purposes to identify where uri originates from (default: &quot;parsed&quot;).</p> <p>&quot;valid_domain&quot; is an optional boolean (0/1). If true, uri will not be added unless hostname/domain is in valid format and contains a valid TLD. (default: 0)</p> </dd> 
<dt>$status-&gt;<b>clear_test_state()</b></dt> 
<dd>DEPRECATED, UNNEEDED SINCE 4.0</dd> 
<dt>$status-&gt;got_hit ($rulename, $desc_prepend [, name =&gt; value, ...])</dt> 
<dd>Register a hit against a rule in the ruleset. <p>There are two mandatory arguments. These are $rulename, the name of the rule that fired, and $desc_prepend, which is a short string that will be prepended to the rules &quot;describe&quot; string in output reports.</p> <p>In addition, callers can supplement that with the following optional data:</p> </dd>
</dl> <dl> 
<dt>score =&gt; $num</dt> 
<dd>Optional: the score to use for the rule hit. If unspecified, the value from the &quot;Mail::SpamAssassin::Conf&quot; object's &quot;{scores}&quot; hash will be used (a configured score), and in its absence the &quot;defscore&quot; option value.</dd> 
<dt>defscore =&gt; $num</dt> 
<dd>Optional: the score to use for the rule hit if neither the option &quot;score&quot; is provided, nor a configured score value is provided.</dd> 
<dt>value =&gt; $num</dt> 
<dd>Optional: the value to assign to the rule; the default value is 1. <i>tflags multiple</i> rules use values of greater than 1 to indicate multiple hits. This value is accessible to meta rules.</dd> 
<dt>ruletype =&gt; $type</dt> 
<dd>Optional, but recommended: the rule type string. This is used in the &quot;hit_rule&quot; plugin call, called by this method. If unset, <i>'unknown'</i> is used.</dd> 
<dt>tflags =&gt; $string</dt> 
<dd>Optional: a string, i.e. a space-separated list of additional tflags to be appended to an existing list of flags in $self-&gt;{conf}-&gt;{tflags}, such as: &quot;nice noautolearn multiple&quot;. No syntax checks are performed.</dd> 
<dt>description =&gt; $string</dt> 
<dd>Optional: a custom rule description string. This is used in the &quot;hit_rule&quot; plugin call, called by this method. If unset, the static description is used.</dd>
</dl> <p>Backward compatibility: the two mandatory arguments have been part of this API since SpamAssassin 2.x. The optional &quot;name=&gt;value&quot; pairs, however, are a new addition in SpamAssassin 3.2.0.</p> <dl> 
<dt>$status-&gt;rule_ready ($rulename [, $no_async])</dt> 
<dd>Mark an asynchronous rule ready, so it can be considered for meta rule evaluation. Asynchronous rule is a rule whose eval-function returns undef, marking that it's not ready yet, expecting results later. $status-&gt;<b>rule_ready()</b> must be called later to mark it ready, alternatively $status-&gt;<b>got_hit()</b> also does this. If neither is called, then any meta rule that depends on this rule might not evaluate. <p>Optional boolean $no_async skips checking if there are pending async DNS lookups for the rule.</p> </dd> 
<dt>$status-&gt;test_log ($text [, $rulename])</dt> 
<dd>Add $text log entry for a hit rule in final message REPORT/SUMMARY. <p>Usually called just before <b>got_hit()</b>, to describe for example what URI the rule matched on. Optional $rulename argument is recommended to make sure log is written to correct rule. If rulename is not provided, <b>get_current_eval_rule_name()</b> is used as fallback.</p> <p>Can be called multiple times per rule for additional entries.</p> </dd> 
<dt>$status-&gt;create_fulltext_tmpfile (fulltext_ref)</dt> 
<dd>This function creates a temporary file containing the passed scalar reference data. If no scalar is passed, full/pristine message text is assumed. This is typically used by external programs like pyzor and dccproc, to avoid hangs due to buffering issues. <p>All tempfiles are automatically cleaned up by PerMsgStatus destructor.</p> </dd> 
<dt>$status-&gt;delete_fulltext_tmpfile (tmpfile)</dt> 
<dd>Will cleanup after a $status-&gt;<b>create_fulltext_tmpfile()</b> call. Deletes the temporary file and uncaches the filename. Generally there no need to call this, PerMsgStatus destructor cleans up all tmpfiles.</dd> 
<dt>all_from_addrs_domains</dt> 
<dd>This function returns all the various from addresses in a message using <b>all_from_addrs()</b> and then returns only the domain names.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1)</p>
